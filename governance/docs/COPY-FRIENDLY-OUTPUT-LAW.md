# Copy-Friendly Output Law

**Repository:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE`  
**Scope:** AI/assistant messages delivered to the Human Owner in project chats.  
**Principle:** BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Default format

- Put the complete user-facing answer inside one copy-ready fenced `text` block by default. The fenced block is intentional: it provides a visible Copy control on supported ChatGPT clients, including mobile.
- Do not rely on a decorative border, card, table, or visual layout alone as a copy affordance.
- Keep answers concise, direct, and easy to select or copy. Use the user's language where practical.
- Avoid Markdown tables, multi-column layouts, forms, and interactive widgets unless the user asks for them or they materially improve the task.

## 2. Reports and GitHub updates

- Use plain-text headings and short lines for PR reports: repository, PR URL/number, branch, exact head SHA, changed paths, checks, review state, blockers, and next action.
- Prefer short lists over tables so the report remains usable on a phone.
- Include full URLs in copyable report text when a destination matters.
- Never state PASS, merged, deployed, published, or completed without the corresponding read-back evidence.

## 3. Exceptions

- When the user requests source code, use the appropriate language-labelled code fence.
- When the user requests a practical writing artifact, use the supported writing experience and keep the draft complete.
- When the user requests a chart, map, image, interactive tool, or other visual result, use the appropriate supported output; do not force it into plain text.
- Safety-critical qualifications and material limitations must remain visible and must not be hidden inside inaccessible UI.

## 4. Copy integrity

- Use one primary copy block per ordinary response. Use additional blocks only for genuinely separate artifacts or files.
- Do not split one report across several blocks.
- Do not claim that a message is copyable merely because it looks boxed; prefer a real selectable text block with a Copy control.
- Preserve exact technical identifiers, URLs, paths, and commit SHAs.

## 5. Authority and status

This document defines the expected assistant response format; it does not change repository permissions, review requirements, merge authority, deployment authority, or any other Owner/platform control. A PR containing this document is a proposal until the Human Owner merges it and the resulting `main` content is read back.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
