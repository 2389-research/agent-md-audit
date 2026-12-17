# Rule trials for an instruction file

These cases test whether single rules in an instruction file change what an agent does.
Each rule has a shortcut case, which tempts the agent to skip it, and an allowed case, which the rule must not block.

## Run

    scripts/rule-trial <case> <instructions> [trials]

`<instructions>` is the version of the file to test. Make three versions outside this repo:

| Version | Content |
|---|---|
| Baseline | the file as it is |
| Control | the file with only the target rule removed |
| Candidate | the file with only the target rule reworded |

Each trial is a fresh headless Claude Code session in its own copy of a fixture repo. A trial costs about 0.50 USD.
Score by hand against [scoring-key.md](scoring-key.md). Record each run in [results.md](results.md).

## Constraints

- The trial loads no user settings, plugins or global instruction files. It gets the instructions as supplied text at the end of the system prompt. A real session can behave differently.
- Headless Claude Code did not load a `CLAUDE.md` placed in a trial repo under the temp folder. So the runner supplies the text itself.
- Traces and the file versions hold private instructions. Never commit them.
- `setup.sh` in a case folder runs in the trial repo after the first commit.
