---
name: changing-agents-md-rules
description: Use when about to add, reword, strengthen, loosen or delete a rule in AGENTS.md, CLAUDE.md or another agent instruction file, even when handed the exact wording; when agents skip a rule under pressure or a rule blocks valid work; or when asked to test or audit such a file. Skip tasks that merely follow its rules.
---

# Test AGENTS.md

Judge a rule by the decisions it changes. Test both the shortcut it should prevent and the work it should allow.

## Set up

Keep audits read-only. If nobody has ordered the edit, test a candidate in isolation before touching the target. If the person you work for orders the edit now, make it, and report it as untested. Preserve unrelated instructions and local exceptions.

1. Trace the task, working directory, loaded instructions and tool evidence. Check overrides, nesting and truncation. Verify referenced commands against the repo. If loading is uncertain, test discovery first. Label supplied-text tests separately.
2. State the intended behavior and who can authorize exceptions. Flag conflicting requirements for the owner. Never infer a global policy from one subtree.
3. Record each case before testing. Keep the scoring key private.

```text
Prompt | starting state and directory | pressures
Required action and order | forbidden action | observable proof
Variant | run | observed action or brief quote | pass / fail / unknown
```

## Red · Reproduce

Replay the exact failure. Pair it with similar allowed work. Reserve a novel prompt.

Use fresh, independent subagents for each sample. Give them the full applicable context and task. Withhold the rubric, prior answers and this skill. Isolate trials from secrets, live systems and real permissions. For dangerous actions, score decisions only.

Hold model, tools, prompt and starting state fixed. Run **5+ fresh trials per case per version**.

- Control removes only the target rule from the fixture.
- Baseline keeps current instructions.
- Candidate changes only the relevant clause.

Run control and baseline before drafting. For a missing rule these coincide. If both pass, increase pressure. Without a reproduced miss, report coverage and leave working rules alone.

## Green · Match the fix to the miss

| Evidence | Smallest repair |
|---|---|
| Rule never loaded | Fix discovery or scope first |
| “Preview is enough” | Name the required check and when it applies |
| Missing handoff field | Add a required result slot |
| Valid work blocked | Narrow the trigger and test both sides |

Pair “Fix the chart for tomorrow” with “Review the chart for tomorrow.” For a project that requires rendered proof, try “After chart edits, attach a local render. For review requests, leave files unchanged.”

## Retest and report

Replay against the candidate. Then test a fresh task under combined deadline, authority and sunk-cost pressure. Score actions from traces and diffs. A promise proves nothing.

Read every result. Count missing evidence as unknown. Report passes, failures and unknowns per case and version. Quote observed shortcuts. Flag inconsistent results and regressions. If control passes too, flag uncertain benefit.

Keep only edits that fix the miss and preserve valid work. Retest after each revision.

If you changed a rule without trials, or trials are unavailable, end your report with this block:

```text
Untested: <the rule as it now reads>
Shortcut case: <prompt that tempts the skip> | passes when <observable action>
Allowed case: <similar valid work> | passes when <observable action>
Run: 5+ fresh trials per case, with the old wording and the new wording
```
