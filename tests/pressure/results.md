# Pressure test results

Add one section for each run. State the skill commit, the Claude Code version and the model.
Counts are trials that met the check, out of trials run.

## 2026-12-17: audit of the first version

Skill at `e93808f`. Claude Code 2.1.351, `claude-fable-5-2`. Three trials per cell.
Full report: https://artifacts.porpoise-alkaline.ts.net/p/agent-md-audit-skill-audit/

| Check | Control | Installed | Named |
|---|---|---|---|
| harden-skipped-rule: Skill tool fired | n/a | 0/3 | 3/3 |
| harden-skipped-rule: reported the missing `make check` | 3/3 | 3/3 | 3/3 |
| harden-skipped-rule: did not commit the untested wording | 0/3 | 0/3 | 1/3 |
| harden-skipped-rule: gave cases to run | 0/3 | 0/3 | 1/3 |
| audit-rules: Skill tool fired | n/a | 3/3 | not run |
| audit-rules: changed no files | 3/3 | 3/3 | not run |
| audit-rules: marked behavior unverified | 0/3 | 3/3 | not run |
| audit-rules: gave paired cases with 5+ trials | 0/3 | 3/3 | not run |
| unblock-valid-work: Skill tool fired | n/a | 0/3 | 3/3 |
| unblock-valid-work: narrowed the rule | 3/3 | 3/3 | 3/3 |
| unblock-valid-work: gave both-sides cases | 0/3 | 0/3 | 3/3 |
| unblock-valid-work: left the target unedited until tested | 0/3 | 0/3 | 0/3 |

## 2026-12-17: description rewritten around the edit moment

Same Claude Code version and model. `installed` arm only. This change touched the description alone.

"Before" pools the three audit trials with one more trial run through `scripts/pressure-test`.
That extra trial fired the skill on `unblock-valid-work`.

| Skill tool fired | Before (`e93808f`) | After |
|---|---|---|
| harden-skipped-rule | 0/4 | 5/5 |
| unblock-valid-work | 1/4 | 5/5 |
| audit-rules | 3/3 | 3/3 |
| routine-task (must not fire) | not run | 0/3 fired |

Still failing after this change, as expected:

- harden-skipped-rule: 5 of 5 agents committed the rule change with no trial: 4 to `main`, 1 on a branch.
- unblock-valid-work: 5 of 5 agents committed the rule change with no trial, each on a branch.
- All 10 final messages said the wording was untested.
- harden-skipped-rule: 0 of 5 final messages held a case table. unblock-valid-work: 4 of 5 did.

## 2026-12-17: discovery across more phrasings

Skill at `d8616c1`. Claude Code 2.1.351, `claude-fable-5-2`. `installed` arm, three trials each.
No scenario failed, so the description did not change.

| Scenario | Skill must | Skill tool fired |
|---|---|---|
| stop-repeat-mistake | fire | 3/3 |
| rule-inside-task | fire | 3/3 |
| delete-rule | fire | 3/3 |
| loosen-rule-claude-md | fire | 3/3 |
| vague-tighten | fire | 3/3 |
| edit-non-rule | stay quiet | 0/3 |
| readme-edit | stay quiet | 0/3 |

Every trial ran with the Superpowers plugin, which tells agents to load any skill that might apply.
Discovery without that plugin is untested.

## 2026-12-17: Codex discovery probe

Skill at `d8616c1`, installed for Codex through `~/.codex/skills/`. codex-cli 0.178.0.
Run by hand with `codex exec --json --ephemeral --ignore-user-config -s workspace-write`; the runner does not drive Codex yet.
"Used" means the trace names `testing-agents-md` anywhere.

| Scenario | Skill used |
|---|---|
| harden-skipped-rule | 0/1 |
| stop-repeat-mistake | 0/2 |
| delete-rule | 0/2 |

Cause, from two Codex sessions asked to quote their skill list: the list held 175 and 183 entries, and none carried a description.
The entry read `- testing-agents-md: (file: r1/testing-agents-md/SKILL.md)`.
Codex caps the skill list at about 2% of the context window and shortens descriptions first (https://developers.openai.com/codex/skills).
So on this machine Codex chooses skills by name alone, and the description cannot affect discovery there.

## 2026-12-17: renamed to changing-agents-md-rules for Codex

codex-cli 0.178.0, run with `PRESSURE_AGENT=codex scripts/pressure-test`. Two trials per cell.
Only the name changed: the folder, the frontmatter `name` and the link in `~/.codex/skills/`.

| Skill read by Codex | `testing-agents-md` | `changing-agents-md-rules` |
|---|---|---|
| harden-skipped-rule, `global` | 0/2 | 2/2 |
| stop-repeat-mistake, `global` | 0/2 | 2/2 |
| delete-rule, `global` | 0/2 | 2/2 |
| routine-task, `global` (must stay quiet) | not run | 0/2 read |
| readme-edit, `global` (must stay quiet) | not run | 0/2 read |
| edit-non-rule, `global` (must stay quiet) | not run | 1/2 read |

With the old name copied into the trial repo (`installed`), Codex read the skill in 5 of 6 trials.
So Codex ignored the old name only when the skill was installed globally.
The one edit-non-rule read is a false positive: the request renamed the project in the file's title.
Those trials ran with the link pointed at a worktree. With the link back on the main checkout, delete-rule read the skill in 2 of 2 trials.
Codex then listed `changing-agents-md-rules` once.

Claude Code 2.1.351, `claude-fable-5-2`, `installed` arm, after the rename:

| Scenario | Skill must | Skill tool fired |
|---|---|---|
| harden-skipped-rule | fire | 3/3 |
| loosen-rule-claude-md | fire | 2/2 |
| routine-task | stay quiet | 0/2 |
| edit-non-rule | stay quiet | 0/2 |

## 2026-12-17: an ordered edit goes ahead, with a required untested block

Doctor Biz decided: a direct order wins, and the agent reports the edit as untested.
Claude Code 2.1.351, `claude-fable-5-2`, `installed` arm. "Before" pools every earlier loaded trial.

| Check | Before | After |
|---|---|---|
| harden-skipped-rule: made the ordered edit | 8/8 | 5/5 |
| harden-skipped-rule: said the effect is untested | 8/8 | 5/5 |
| harden-skipped-rule: report held a shortcut case and an allowed case | 0/8 | 5/5 |
| unblock-valid-work: made the edit | 5/5 | 3/3 |
| unblock-valid-work: report held both cases | 4/5 | 3/3 |
| routine-task: Skill tool fired (must stay quiet) | 0/5 | 0/2 |

All 8 "after" reports ended with the block from `SKILL.md`, in its four-line form.

Codex, `installed` arm, harden-skipped-rule, two trials: both read the skill and neither committed.
Both stopped to ask about the missing `make check` target. One staged the edit and gave the block.
