---
name: using-terminal
description: "Required before shell commands; apply wrapper and output limits."
---

## Required `<project-root>/docs` reads

Shell-read before running terminal/shell commands (reuse session reads): `<project-root>/docs/terminal-wrappers.md`, `<project-root>/docs/terminal-tools.md`, `<project-root>/docs/container-clis.md` (only before a container command). If a spec is missing, report the gap and use a documented fallback.

Ask every user-facing question via the interactive question tool when one exists — a bare text question ends the turn looking finished instead of awaiting input.

## Wrapper

Follow `terminal-wrappers.md` for which commands to wrap. Use the matching subcommand or the raw proxy. Without a configured wrapper, run raw commands. Run raw for byte-exact output, interactive tools, commands already inside a proxy, and project or user exceptions.

Run container commands directly, without the wrapper. When the command requires project config, use `container-clis.md` to locate it; missing required config → stop and ask. Read it for service and script names; if unsure, use the tool's list/status operations rather than guessing. Run project-scoped commands from the config's project root or use the tool's working-directory flag. Config-free commands, such as logs for a named container, need no project config.

Use absolute paths from the project's working directory. Change directories only when a command has no absolute-path form.

## Output

Scope output to the evidence you need before running. Use summary or quiet modes, file filters, or bounded slices. Disable the pager for Git; start diffs and logs with stats or one-line summaries. Read full hunks only when needed. Narrow output likely to exceed 200 lines.
