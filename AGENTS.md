# Agent MD Audit

Dana Sigil maintains this project with Doctor Biz, also known as Rule Scout.

Edit the package in `skills/testing-agents-md/`. Keep the directory name aligned with the skill name.
Run `scripts/check` to validate `SKILL.md` with Codex and uv.
For behavior changes, use Superpowers’ `writing-skills` pressure tests.
Run them with `scripts/pressure-test`; read `tests/pressure/README.md` first.
Record each run in `tests/pressure/results.md`.

| Check | Covers |
|---|---|
| `scripts/check` | Frontmatter and layout of `skills/testing-agents-md/` |
| `scripts/pressure-test` | Discovery and behavior of `SKILL.md`, in headless Claude Code only |

No check covers Codex discovery or behavior.
After installation changes, verify that Codex lists `testing-agents-md` once and displays the title from `agents/openai.yaml`.

Use the personal artifact host at https://artifacts.porpoise-alkaline.ts.net while the repo has no remote.
The local label is `dana-sigil.disaster`. This project has no collection or board yet. Its slugs start with `agent-md-audit-`.
