---
name: using-code-navigation
description: "Navigate symbols, references, and implementations; use for refactors or onboarding."
---

## Required `<project-root>/docs` reads

Shell-read before any code navigation lookup (reuse session reads): `<project-root>/docs/code-navigation.md`. If a spec is missing, report the gap and use a documented fallback.

LSP-backed semantic ops (`code-navigation.md`) — prefer over `grep`/`read` for symbol-level work.

## Project Activation (MANDATORY first step)

Every code navigation tool requires an active project — no exceptions.

1. List tools on the server once per session (`code-navigation.md`).
2. Activate project by name (folder name; full path accepted).

Re-activate: every new session, after `cwd` changes repos, or on any `No active project` error (pick the matching name from the error) — it's a missing-activation error, not an outage; activate and retry.

## When to Use Which Tool

| Situation | Operation | Notes |
|-----------|-----------|-------|
| First look at unfamiliar file | Symbol overview | Compact tree; `depth=1` for method list |
| Know class/method, want body | Find symbol `include_body=true` | `name_path` like `Class/method` |
| Children of class, no bodies | Find symbol `depth=1` | Cheaper than `include_body` |
| "Where is this used?" | Find referencing symbols | Needs `name_path` + `relative_path` |
| "What implements this interface?" | Find implementations | Same args as references |
| "Where is this declared?" | Find declaration | For imports/re-exports |
| Plain-text / regex search | Search for pattern | Only when symbol name unknown |
| Rename across codebase | Rename symbol | LSP-aware, updates references |
| Delete a symbol safely | Safe delete symbol | Returns refs if unsafe |
| Lint/type errors for a file | Get diagnostics | Before/after edits |

Exact tool names and arguments: `code-navigation.md`.

## Name Paths

`find_symbol` matches the in-file symbol tree, not the filesystem (`code-navigation.md` for details).

- `"method"` → any symbol named `method` · `"Class/method"` → suffix match · `"/Class/method"` → exact
- Overloads: `[i]` (`"Class/method[0]"`) · `substring_matching=true`: `"Foo/get"` matches `getValue`, `getData`

## Workflow Patterns

- **New file:** overview (depth 0) → find symbol `depth=1` on main class → `include_body=true` on needed methods.
- **Trace call chain:** find symbol for entry → find referencing symbols for callers → repeat until boundary (controller, route, queue).
- **Verify refactor:** find referencing symbols (empty → safe delete) → get diagnostics on touched files after edit → use rename symbol over manual edits.
- **Cross-module wiring (e.g. Laravel bindings):** find symbol on contract → find implementations → search for pattern in `ServiceProvider.php` for binding calls.

## Project Setup

- Activate project — switch by name or path · get current config — active project, available projects, modes · onboarding — once per project, generates initial memory · initial instructions — read once per session if unsure how to drive the tool.

## Limits and Fallbacks

- LSP must support the language — dynamic/eval'd symbols, Blade templates, config arrays → `grep`/`read`.
- Find referencing symbols needs `relative_path` (a file, not a directory) from a prior find symbol; external deps use `<ext...>` identifiers — never guess.
- Line numbers are 0-based — adjust against `read` output (1-based).
- `depth` before `include_body=true`; bodies only for needed methods.
- Batch independent queries — find symbol, references, implementations in parallel.
