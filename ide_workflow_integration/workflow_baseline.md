# Workflow Baseline

## Current IDE Setup
- **IDE**: VS Code 1.151.1 on macOS (Apple Silicon)
- **AI assistants**: Claude Code (extension 2.1.353 + CLI 2.1.346) and OpenAI Codex (`openai.chatgpt` extension 26.1215.41732)
- **Other tools**: Git 2.54.0, Node.js v22.20.0, GitHub (course repo `holbertonschool-ai4devs`)
- **Typical flow**: write a prompt, have Claude Code or Codex generate files, review the diff in the editor, commit.

## Pain Points
- Output quality depends heavily on how well the prompt is written, so I often rewrite a prompt 2–3 times.
- Using two assistants (Claude Code and Codex) means switching context and re-explaining the project to each one.
- Generated code and docs need careful review, because plausible output can still be wrong (for example, commands or versions that were never run).
- Debugging is slow when I can't tell whether the bug is in my prompt, the generated code, or the environment.
- Repetitive documentation and markdown deliverables take time to format consistently.

## Productivity Metrics
Baseline measured before the productivity sprint. Items marked *(estimate)* are self-reported, not tracked.

| Metric | Baseline |
|--------|----------|
| Commits per week | ~22 (25 commits from 2026-12-15 to 2026-12-22, from `git log`) |
| Avg time per small task (15–30 min benchmark scale) | ~25 min *(estimate)* |
| Bug fix turnaround | ~1 h *(estimate)* |
| Prompt iterations per task | ~2–3 *(estimate)* |

## Next Step
Re-measure the same metrics after the sprint and compare against this baseline.
