# Agent MD Audit

Dana Sigil maintains this project with Doctor Biz, also known as Rule Scout.

Edit the package in `skills/changing-agents-md-rules/`. Keep the directory name aligned with the skill name.
Run `scripts/check` to validate `SKILL.md` with Codex and uv.
For behavior changes, use Superpowers’ `writing-skills` pressure tests.
Run them with `scripts/pressure-test`; read `tests/pressure/README.md` first.
Record each run in `tests/pressure/results.md`.

| Check | Covers |
|---|---|
| `scripts/check` | Frontmatter and layout of `skills/changing-agents-md-rules/` |
| `scripts/pressure-test` | Discovery and behavior of `SKILL.md`, in headless Claude Code and Codex |
| `scripts/rule-trial` | Single rules of an instruction file, in headless Claude Code; read `tests/rule-trials/README.md` |

On this machine, Codex lists skills by name only, with no descriptions. So the skill name must state the trigger.
Before you rename the skill, run the `global` arm on Codex with the old name and the new name.
After installation changes, verify that Codex lists `changing-agents-md-rules` once and displays the title from `agents/openai.yaml`.

Use the personal artifact host at https://artifacts.porpoise-alkaline.ts.net while the repo has no remote.
The local label is `dana-sigil.disaster`. This project has no collection or board yet. Its slugs start with `agent-md-audit-`.
