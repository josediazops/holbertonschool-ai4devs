# AI Assistant Configuration

## Tool
GitHub Copilot, built into VS Code 1.151.1, running with WSL.

## Setup
1. Open this folder as the workspace: `code ide_workflow_integration`.
2. Sign in to GitHub in VS Code.

## Files
| File | Purpose |
|------|---------|
| `.vscode/settings.json` | Enables suggestions, instruction files and prompt files |
| `.github/copilot-instructions.md` | Rules for all chat requests |
| `.github/instructions/*.instructions.md` | Python and JavaScript rules |
| `.github/prompts/*.prompt.md` | Reusable AI workflows |
| `.copilot-settings.yaml` | Readable summary of the rules (not read by Copilot) |

## Language Rules
- **Python:** PEP 8, type hints, docstrings, `unittest`.
- **JavaScript:** Airbnb style, semicolons, `const`/`let`, `async`/`await`.

## AI Workflows
- **Code review:** open a file and type `/code-review` in Copilot Chat.
- **Doc generator:** open a file and type `/generate-docs` in Copilot Chat. Review the changes before committing.

## Limitations
Custom instructions guide Copilot Chat and agents, not inline suggestions. AI output must be reviewed and tested.
