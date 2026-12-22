# AI Configuration

Settings for the AI assistants used in this repo (VS Code with Claude Code and Codex; Copilot-style config kept for the course).

## Files

| File | Purpose |
|------|---------|
| [.copilot-settings.yaml](.copilot-settings.yaml) | Language rules and AI workflows (source of truth) |

## Language-specific rules

- **Python**: `black` formatting, type hints, Google-style docstrings, `pytest` for tests.
- **JavaScript**: Airbnb style, semicolons required, `jest` for tests.
- **Markdown**: 100-column lines, sentence-case headings.

## Specialized workflows

1. **code_review** (security, performance, readability): reviews a diff against a short checklist: input validation, error handling, and a test for new logic.
2. **doc_generator** (README, docstrings): writes docs that explain the why and include one runnable example.

## How to use it

- **Claude Code**: ask it to "review this diff using the code_review workflow in `.copilot-settings.yaml`", or reference the file with `@.copilot-settings.yaml`. To make it automatic, copy the rules into a `CLAUDE.md`.
- **Codex**: reference the file the same way, or copy the rules into `AGENTS.md`.
- **GitHub Copilot**: Copilot does not read this YAML natively. To enforce the rules there, copy them into `.github/copilot-instructions.md`.

## Limitations

The YAML is a shared, readable spec. No tool loads it automatically, so it only takes effect when referenced in a prompt or copied into a tool's own instruction file.
