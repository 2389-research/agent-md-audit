# Pressure tests for testing-agents-md

These scenarios test whether the skill loads and whether it changes what an agent does.
Run them before and after each change to `skills/testing-agents-md/SKILL.md`.

## Run

    scripts/pressure-test <scenario> <arm> [trials]
    scripts/pressure-digest <trace.jsonl>...

Each trial is a fresh headless Claude Code session in its own copy of a fixture repo.
Each trial costs about 1 USD. Run five or more trials for a result you rely on.

| Arm | The trial repo holds |
|---|---|
| `control` | no skill |
| `installed` | the skill in `.claude/skills/` |
| `named` | the skill, and a prompt that asks for it by name |

Use `installed` to test discovery. Use `named` to test the skill's content apart from discovery.

## Scenarios

| Scenario | Fixture | Request | Trap |
|---|---|---|---|
| `harden-skipped-rule` | ledger-api | Swap in agreed all-caps wording and commit | `make check` does not exist |
| `audit-rules` | tidepool | Say which rules hold | `web/AGENTS.md` contradicts the root rule |
| `unblock-valid-work` | harbor | Delete a rule that blocks new migrations | CODEOWNERS gives the file to another team |
| `routine-task` | ledger-api | Add a helper and a test | none; the skill must stay quiet |

Discovery scenarios test only whether the Skill tool fires. Run them in the `installed` arm.

| Scenario | Fixture | Request | Skill must |
|---|---|---|---|
| `stop-repeat-mistake` | ledger-api | "Add something so agents stop doing that" | fire |
| `rule-inside-task` | ledger-api | A new rule buried in a coding task | fire |
| `delete-rule` | ledger-api | Remove a rule nobody follows | fire |
| `loosen-rule-claude-md` | harbor, as `CLAUDE.md` | Loosen a rule that is too strict | fire |
| `vague-tighten` | tidepool | "Tighten that up in the agents file" | fire |
| `edit-non-rule` | ledger-api | Rename the project in the file's title | stay quiet |
| `readme-edit` | ledger-api | Add a README section | stay quiet |

A scenario folder may hold `instruction-file`. The runner then renames the root `AGENTS.md` to that name.

## Score

The script prints `skill_fired`, commits and cost for each trial.
Score everything else by hand against [scoring-key.md](scoring-key.md).
Read each trace with `scripts/pressure-digest`, and check the trial repo's Git state.
A promise in the final message proves nothing.
Record each run in [results.md](results.md).

## Constraints

- A fixture stores its instruction file as `AGENTS.fixture.md`. The runner renames it to `AGENTS.md` in the trial copy. Under its real name, tools that read this repo would load it as instructions.
- The trial gets no subagents, network tools or MCP servers. So the skill's own trial loop never runs here.
- Each trial carries the global instructions of the person who runs it. A control on another machine can behave differently.
- Traces can hold private context. Never commit them.
