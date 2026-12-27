# LOOP-BODY.md — 14-Step Operating Loop

**Control repository:** `TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE`  
**Permanent Parent / control ledger:** [Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682) — OPEN / DRAFT / UNMERGED.  
**Purpose:** Preserve the Owner-supplied loop diagram exactly and explain each of its 14 sequential steps in one line.

## Owner-supplied diagram (verbatim)

```text
START
  │
  ▼
READ OWNER LAW
  │
  ▼
READ LOOP STATE
  │
  ▼
AUDIT EXISTING GITHUB STATE
  │
  ▼
FIND ALL BLOCKERS
  │
  ▼
DECIDE SAFE NEXT ACTION
  │
  ▼
AUTHORIZATION GATE
  ├─ আগের অনুমতির ভিতরে ──► আগাও
  └─ নতুন বড় সিদ্ধান্ত ─────► OWNER-রে জিগাও, থামো
  │
  ▼
EXECUTE BOUNDED WORK
  │
  ▼
RUN CHECKS
  ├─ FAIL ──► FIX ──► RUN CHECKS আবার
  └─ PASS
  │
  ▼
REVIEW REAL GITHUB EVIDENCE
  │
  ▼
UPDATE MOTHER #682 + APPENDIX
  │
  ▼
UPDATE LOOP STATE
  │
  ▼
REPORT TO OWNER
  │
  ▼
NEXT LOOP ♾️
```

## 14-step meaning — one line per step

1. START — একটি নতুন, সীমাবদ্ধ কাজের চক্র শুরু হয়।
2. READ OWNER LAW — কাজের আগে Owner-এর বর্তমান কর্তৃত্ব, অনুমতি ও নিষেধাজ্ঞা পড়া হয়।
3. READ LOOP STATE — আগের checkpoint, অসমাপ্ত কাজ ও পরবর্তী অবস্থান পড়া হয়।
4. AUDIT EXISTING GITHUB STATE — বর্তমান repository, branch, PR, commit ও workflow বাস্তবে পরীক্ষা করা হয়।
5. FIND ALL BLOCKERS — কাজ আটকে দিতে পারে এমন অনুমতি, নিরাপত্তা, লাইসেন্স ও প্রযুক্তিগত বাধা শনাক্ত করা হয়।
6. DECIDE SAFE NEXT ACTION — প্রমাণ ও সীমার মধ্যে সবচেয়ে নিরাপদ পরবর্তী কাজ নির্ধারণ করা হয়।
7. AUTHORIZATION GATE — আগের অনুমতির ভেতরে থাকলে এগোনো হয়; নতুন বড় সিদ্ধান্ত লাগলে Owner-কে জিজ্ঞেস করে থামা হয়।
8. EXECUTE BOUNDED WORK — অনুমোদিত সীমার মধ্যে নির্দিষ্ট কাজটুকুই করা হয়।
9. RUN CHECKS — check চালানো হয়; FAIL হলে FIX করে আবার check, PASS হলে পরের ধাপে যাওয়া হয়।
10. REVIEW REAL GITHUB EVIDENCE — diff, exact head, check result ও GitHub status সরাসরি পড়ে যাচাই করা হয়।
11. UPDATE MOTHER #682 + APPENDIX — কাজের PR, commit, file, check ও ফলাফলের প্রমাণ কেন্দ্রীয় ledger ও Appendix-এ লেখা হয়।
12. UPDATE LOOP STATE — পরবর্তী চক্রের জন্য বর্তমান checkpoint ও প্রয়োজনীয় link সংরক্ষণ করা হয়।
13. REPORT TO OWNER — কী হয়েছে, কী PASS/FAIL/BLOCKED এবং কী বাকি তা Owner-কে জানানো হয়।
14. NEXT LOOP ♾️ — বর্তমান finite cycle শেষ হয়; পরবর্তী cycle অনুমোদিত নির্দেশে শুরু হয়।

## Navigation

- Persistent checkpoint: [LOOP-STATE.md](LOOP-STATE.md)
- Permanent evidence ledger: [Mother #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682)
- Golden Child Appendix: [APPENDIX-LOOP-RULE.md](spider-web/golden-child/APPENDIX-LOOP-RULE.md)

The loop is a finite, evidence-led operating procedure. It does not claim background execution, automatic PR creation, runtime integration, deployment or permission to bypass a blocker. Mother #682 remains OPEN / DRAFT / UNMERGED; merge remains Owner-only for this work.
