#!/usr/bin/env python3
"""Validate the permanent Mother Task Pool using only the Python standard library."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit
from typing import Any


ROOT = Path(__file__).resolve().parent
POOL_PATH = ROOT / "task-pool.json"
EVENTS_PATH = ROOT / "events.jsonl"
OVERLAY_PATH = ROOT / "event-integrity-overlay.json"
SCHEMA_PATH = ROOT / "task-pool.schema.json"
TASK_STATUSES = {
    "QUEUED", "ACTIVE", "BLOCKED", "WAITING_FOR_OWNER",
    "WAITING_FOR_MERGE", "DONE", "CANCELLED",
}
GATE_STATUSES = {"NOT_RUN", "PASS", "FAIL", "BLOCKED", "NOT_VERIFIED"}


def canonical_hash(event: dict[str, Any]) -> str:
    payload = {key: value for key, value in event.items() if key != "event_hash"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()



def validate_schema(instance: Any, schema: dict[str, Any], path: str = "$") -> list[str]:
    """Validate the checked-in task-pool schema using its supported JSON Schema keywords."""
    errors: list[str] = []
    expected = schema.get("type")
    expected_types = expected if isinstance(expected, list) else [expected]

    def matches(value: Any, kind: str) -> bool:
        if kind == "object":
            return isinstance(value, dict)
        if kind == "array":
            return isinstance(value, list)
        if kind == "string":
            return isinstance(value, str)
        if kind == "integer":
            return isinstance(value, int) and not isinstance(value, bool)
        if kind == "number":
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if kind == "boolean":
            return isinstance(value, bool)
        if kind == "null":
            return value is None
        return True

    if expected is not None and not any(matches(instance, kind) for kind in expected_types):
        errors.append(f"{path}: expected type {expected}")
        return errors

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: value must equal const {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value is not in enum {schema['enum']!r}")

    if isinstance(instance, dict):
        for required in schema.get("required", []):
            if required not in instance:
                errors.append(f"{path}: missing required property {required}")
        properties = schema.get("properties", {})
        additional = schema.get("additionalProperties", True)
        for key, value in instance.items():
            child_path = f"{path}.{key}"
            if key in properties:
                errors.extend(validate_schema(value, properties[key], child_path))
            elif additional is False:
                errors.append(f"{child_path}: additional property is not allowed")
            elif isinstance(additional, dict):
                errors.extend(validate_schema(value, additional, child_path))

    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{path}: fewer than minItems={schema['minItems']}")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: more than maxItems={schema['maxItems']}")
        if schema.get("uniqueItems"):
            serialized = [json.dumps(item, sort_keys=True, separators=(",", ":"), ensure_ascii=False) for item in instance]
            if len(serialized) != len(set(serialized)):
                errors.append(f"{path}: items must satisfy uniqueItems")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, value in enumerate(instance):
                errors.extend(validate_schema(value, item_schema, f"{path}[{index}]"))

    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{path}: shorter than minLength={schema['minLength']}")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{path}: longer than maxLength={schema['maxLength']}")
        pattern = schema.get("pattern")
        if pattern and re.search(pattern, instance) is None:
            errors.append(f"{path}: does not match pattern {pattern!r}")
        fmt = schema.get("format")
        if fmt == "uri":
            parsed = urlsplit(instance)
            if not parsed.scheme or (parsed.scheme in {"http", "https"} and not parsed.netloc):
                errors.append(f"{path}: is not a valid absolute URI")
        elif fmt == "date":
            try:
                date.fromisoformat(instance)
            except ValueError:
                errors.append(f"{path}: is not a valid ISO date")
        elif fmt == "date-time":
            try:
                datetime.fromisoformat(instance.replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"{path}: is not a valid ISO date-time")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: below minimum={schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: above maximum={schema['maximum']}")

    return errors


def validate(
    pool_path: Path = POOL_PATH,
    events_path: Path = EVENTS_PATH,
    overlay_path: Path | None = None,
) -> list[str]:
    errors: list[str] = []
    try:
        pool = json.loads(pool_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read task pool: {exc}"]

    if pool.get("schema_version") != "1.0.0":
        errors.append("unsupported schema_version")
    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read task-pool schema: {exc}"]
    errors.extend(validate_schema(pool, schema))

    policy = pool.get("mother_pr_policy", {})
    if policy.get("never_merge") is not True:
        errors.append("Mother PR must be marked never_merge=true")
    if policy.get("never_close") is not True:
        errors.append("Mother PR must be marked never_close=true")
    if policy.get("children_branch_from_default") is not True:
        errors.append("Child PRs must branch from the target default branch")

    tasks = pool.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        errors.append("tasks must be a non-empty array")
        tasks = []

    by_id: dict[str, dict[str, Any]] = {}
    for index, task in enumerate(tasks):
        if not isinstance(task, dict):
            errors.append(f"task[{index}] must be an object")
            continue
        task_id = task.get("task_id")
        if not isinstance(task_id, str) or not task_id:
            errors.append(f"task[{index}] has no task_id")
            continue
        if task_id in by_id:
            errors.append(f"duplicate task_id: {task_id}")
        by_id[task_id] = task
        if task.get("status") not in TASK_STATUSES:
            errors.append(f"{task_id}: invalid status")
        if task.get("gate_status") not in GATE_STATUSES:
            errors.append(f"{task_id}: invalid gate_status")
        if not isinstance(task.get("acceptance_criteria"), list) or not task["acceptance_criteria"]:
            errors.append(f"{task_id}: acceptance_criteria must be non-empty")
        if not isinstance(task.get("depends_on"), list):
            errors.append(f"{task_id}: depends_on must be an array")

    for task_id, task in by_id.items():
        dependencies = task.get("depends_on", [])
        if isinstance(dependencies, list):
            for dependency in dependencies:
                if not isinstance(dependency, str):
                    errors.append(f"{task_id}: dependency IDs must be strings")
                    continue
                if dependency not in by_id:
                    errors.append(f"{task_id}: missing dependency {dependency}")
                if dependency == task_id:
                    errors.append(f"{task_id}: task cannot depend on itself")
        parent = task.get("parent_task_id")
        if parent is not None and not isinstance(parent, str):
            errors.append(f"{task_id}: parent_task_id must be a string or null")
        elif parent is not None and parent not in by_id:
            errors.append(f"{task_id}: missing parent_task_id {parent}")
        if task.get("status") == "DONE":
            if not task.get("evidence_refs"):
                errors.append(f"{task_id}: DONE requires evidence_refs")
            if not task.get("pr_url"):
                errors.append(f"{task_id}: DONE requires pr_url")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(task_id: str) -> None:
        if task_id in visiting:
            errors.append(f"dependency cycle detected at {task_id}")
            return
        if task_id in visited or task_id not in by_id:
            return
        visiting.add(task_id)
        dependencies = by_id[task_id].get("depends_on", [])
        if isinstance(dependencies, list):
            for dependency in dependencies:
                if isinstance(dependency, str):
                    visit(dependency)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in by_id:
        visit(task_id)

    try:
        lines = [line for line in events_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    except OSError as exc:
        return errors + [f"cannot read event log: {exc}"]


    snapshot = pool.get("execution_control", {}).get("current_snapshot", {})
    if isinstance(snapshot, dict):
        task_records = pool.get("tasks", [])
        if isinstance(task_records, list):
            if snapshot.get("task_records") != len(task_records):
                errors.append("current_snapshot.task_records does not match tasks length")
            actual_status_counts: dict[str, int] = {}
            for task in task_records:
                if isinstance(task, dict) and isinstance(task.get("status"), str):
                    status = task["status"]
                    actual_status_counts[status] = actual_status_counts.get(status, 0) + 1
            recorded_counts = snapshot.get("task_status_counts", {})
            if isinstance(recorded_counts, dict):
                normalized_counts = {key: value for key, value in recorded_counts.items() if value != 0}
                if normalized_counts != actual_status_counts:
                    errors.append("current_snapshot.task_status_counts does not match task statuses")
        targets = pool.get("target_repositories", [])
        if isinstance(targets, list) and snapshot.get("canonical_public_target_repositories") != len(targets):
            errors.append("current_snapshot.canonical_public_target_repositories does not match target_repositories length")
        private_repositories = pool.get("private_repositories", [])
        if isinstance(private_repositories, list) and snapshot.get("private_lane_records") != len(private_repositories):
            errors.append("current_snapshot.private_lane_records does not match private_repositories length")
        if snapshot.get("event_records") != len(lines):
            errors.append("current_snapshot.event_records does not match events.jsonl length")
        inventory = snapshot.get("last_recorded_public_inventory", {})
        if isinstance(inventory, dict):
            total = inventory.get("total")
            non_fork = inventory.get("non_fork")
            fork_candidates = inventory.get("fork_candidates")
            if all(isinstance(value, int) and not isinstance(value, bool) for value in (total, non_fork, fork_candidates)):
                if total != non_fork + fork_candidates:
                    errors.append("current_snapshot public inventory total does not reconcile")
                if snapshot.get("canonical_public_target_repositories") != non_fork:
                    errors.append("current_snapshot canonical public target count does not match non-fork inventory")

    overlay_path = overlay_path or OVERLAY_PATH
    try:
        overlay = json.loads(overlay_path.read_text(encoding="utf-8"))
        overlay_records = overlay.get("records", {})
        privacy_redactions = overlay.get("privacy_redactions", {})
    except (OSError, json.JSONDecodeError) as exc:
        return errors + [f"cannot read event integrity overlay: {exc}"]

    previous_source_hash = None
    previous_effective_hash = None
    overlay_sequences = set(overlay_records) | set(privacy_redactions)
    overlay_boundary = max((int(sequence) for sequence in overlay_sequences), default=0)
    for expected_sequence, line in enumerate(lines, start=1):
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"event line {expected_sequence}: invalid JSON ({exc})")
            continue
        if event.get("sequence") != expected_sequence:
            errors.append(f"event line {expected_sequence}: non-contiguous sequence")
        if expected_sequence <= overlay_boundary:
            if event.get("previous_event_hash") != previous_source_hash:
                errors.append(f"event line {expected_sequence}: source previous hash mismatch")
        elif event.get("previous_event_hash") != previous_effective_hash:
            errors.append(f"event line {expected_sequence}: effective previous hash mismatch")

        privacy_redaction = privacy_redactions.get(str(expected_sequence))
        overlay_record = overlay_records.get(str(expected_sequence))
        if privacy_redaction is not None:
            if event.get("event_id") != privacy_redaction.get("event_id"):
                errors.append(f"event line {expected_sequence}: privacy redaction event_id mismatch")
            if event.get("event_hash") != privacy_redaction.get("original_event_hash"):
                errors.append(f"event line {expected_sequence}: privacy redaction source hash changed")
            source_payload = {key: value for key, value in event.items() if key != "event_hash"}
            if source_payload != privacy_redaction.get("redacted_payload"):
                errors.append(f"event line {expected_sequence}: privacy redaction payload mismatch")
            if event.get("event_type") != "PRIVATE_REPOSITORY_EVENT_REDACTED":
                errors.append(f"event line {expected_sequence}: privacy redaction event type mismatch")
            if event.get("private_repositories") != ["PRIVATE_REPOSITORY_REDACTED_01", "PRIVATE_REPOSITORY_REDACTED_02"]:
                errors.append(f"event line {expected_sequence}: private repository fields are not redacted")
            if event.get("private_task_ids") != ["PRIVATE_TASK_ID_REDACTED_01", "PRIVATE_TASK_ID_REDACTED_02"]:
                errors.append(f"event line {expected_sequence}: private task fields are not redacted")
            if event.get("note") != "Sensitive private repository and task identifiers redacted from public event projection.":
                errors.append(f"event line {expected_sequence}: privacy redaction note mismatch")
            effective_hash = event.get("event_hash")
        elif overlay_record is not None:
            source_payload = {key: value for key, value in event.items() if key != "event_hash"}
            if event.get("event_id") != overlay_record.get("event_id"):
                errors.append(f"event line {expected_sequence}: overlay event_id mismatch")
            if event.get("event_hash") != overlay_record.get("original_event_hash"):
                errors.append(f"event line {expected_sequence}: original embedded hash changed")
            if source_payload != overlay_record.get("source_payload"):
                errors.append(f"event line {expected_sequence}: immutable source payload differs from approved overlay")
            effective_event = dict(event)
            effective_event["previous_event_hash"] = previous_effective_hash
            effective_hash = canonical_hash(effective_event)
        else:
            effective_hash = canonical_hash(event)
            if event.get("event_hash") != effective_hash:
                errors.append(f"event line {expected_sequence}: event hash mismatch")

        # Historical source records retain their original source-chain links through
        # the overlay boundary. New append-only records chain from the effective head.
        previous_source_hash = event.get("event_hash") if expected_sequence <= overlay_boundary else effective_hash
        previous_effective_hash = effective_hash

    unknown_overlay_sequences = (set(overlay_records) | set(privacy_redactions)) - {str(i) for i in range(1, len(lines) + 1)}
    if unknown_overlay_sequences:
        errors.append("event integrity overlay contains unknown sequence entries")
    if not lines:
        errors.append("event log must contain at least one event")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        raise SystemExit(1)
    print("PASS: Mother Task Pool structure, dependency graph and event hash chain are valid.")
