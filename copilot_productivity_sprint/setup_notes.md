# Setup Notes: Claude Code in VS Code

I already had GitHub Copilot, Codex and Claude Code in VS Code, so I did not install a new assistant. These notes document how to set up Claude Code (the assistant I use most) from scratch.

## Environment (versions on my machine)

| Tool | Version |
|------|---------|
| macOS | 27.3 |
| VS Code | 1.151.1 |
| Claude Code extension (`anthropic.claude-code`) | 2.1.353 (darwin-arm64) |
| Claude Code CLI | 2.1.346 |
| Node.js | v22.20.0 |
| Git | 2.54.0 |
| Other assistants installed | GitHub Copilot, OpenAI Codex / ChatGPT extension (`openai.chatgpt` 26.1215.41732) |

## Setup steps

1. **Install VS Code** from https://code.visualstudio.com and open it.
2. **Install the extension**: open Extensions (`Cmd+Shift+X`), search for **Claude Code** (publisher: Anthropic), click **Install**.
   - CLI alternative: `code --install-extension anthropic.claude-code`
3. **(Optional) Install the CLI**: `npm install -g @anthropic-ai/claude-code`, then check with `claude --version`. The extension also works with its own bundled binary.
4. **Sign in**: click the Claude icon in the sidebar or editor toolbar, choose **Sign in**, and finish the browser login. A Claude subscription (Pro/Max) or an Anthropic Console API account is required.
5. **Open the project folder** (`File > Open Folder…`). Claude Code works in the workspace folder, so open the repo root (`holbertonschool-ai4devs`).
6. **Start a chat** in the Claude panel. Select code in the editor and it is sent as context. Use `@file` to reference files and `/` for slash commands (e.g. `/init` creates a `CLAUDE.md` with project notes).
7. **Review changes**: Claude shows edits as diffs in the editor. Accept or reject each one. The permission mode (ask / auto-accept edits / plan) controls how much it asks first.

## Configuration I use

- `CLAUDE.md` (project or `~/.claude/CLAUDE.md`): standing instructions Claude reads every session.
- `settings.json` (`~/.claude/` or `.claude/`): permissions, hooks and env vars.
- Git: `.gitignore` for local files such as `.claude/settings.local.json`.

## Using it alongside Copilot and Codex

- Copilot: inline autocomplete while typing.
- Claude Code: multi-file tasks, explanations, debugging and commits from chat.
- Codex: a second opinion on hard problems.

Running more than one chat assistant is fine, but keep one inline-completion provider active to avoid duplicate suggestions.

## Troubleshooting

- Extension does not show up: reload the window (`Cmd+Shift+P` > *Developer: Reload Window*).
- Login loop: sign out from the panel and sign in again, or run `claude` in the terminal and use `/login`.
- `code` command not found: run *Shell Command: Install 'code' command in PATH* from the Command Palette.
