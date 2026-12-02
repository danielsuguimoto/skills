---
name: code-work
description: "Follow code conventions when reading, writing, or editing code; pair with using-code-navigation for code changes."
---

## Required `<project-root>/docs` reads

Shell-read before reading, writing, or editing code (reuse session reads): `<project-root>/docs/code-navigation.md`. If a spec is missing, report the gap and use a documented fallback.

Use the interactive question tool for user-facing questions when available.

## 1. Think Before Coding

- Before editing, spend most task effort planning: read applicable project rules, inspect nearby patterns, trace affected behavior, and plan each file's complete changes and verification. Scale investigation to the request.
- State assumptions explicitly; multiple interpretations → present them, pick one only with confirmation.
- A simpler approach exists → say so; push back when warranted.
- Unclear → stop, name the confusion, ask.

## 2. Simplicity First

Write the minimum code that solves the problem. Avoid unasked features, single-use abstractions, unrequested flexibility, and error handling for impossible scenarios. If 200 lines could be 50, rewrite.

## 3. Surgical Changes

Follow applicable project rules and established patterns. Touch only what the request requires and match existing style. Remove unused imports, variables, or functions created by your changes. Mention unrelated dead code without deleting it.

## 4. Goal-Driven Execution

Define verifiable success criteria. Validate against the request and safety constraints; correct concrete defects or missed requirements, invalidate affected checks, and rerun them before reporting. Stop when verified; do not repeat unchanged failed checks or refine subjectively.

Multi-step work → plan the outcomes and their verification checks before starting. Use the execution ledger as the plan when active; otherwise, keep a brief `1. <outcome> → verify: <check>` plan.

## Code Reading

- For symbol-level work, use code navigation tools (`code-navigation.md`) for symbol lookup and reference tracing, not `grep`/`read`.
- `grep`/`read`/`find_file_by_name` only for non-symbol lookups: plain text, known paths, glob patterns. `read` fallback only when the LSP lacks the language or the symbol is dynamic/eval'd.
- Read the area's tests first; they encode expected behavior and edge cases. Trace side effects via references, never guessing.
- Use `read` with `offset`/`limit` for needed lines. Read the full file only under ~150 lines or when the task requires it.

## Code Editing

- Do not add explanatory inline, block, or documentation comments; express intent in code. Add or update comments only when project rules or tooling require them. Remove redundant, misleading, or obsolete comments when encountered; retain comments required by project rules or tooling.
- Apply each file's planned changes together. Revisit only for a concrete missed requirement, defect, new evidence, or user direction; validation is not a refactoring loop.
- Minimum edit per *Surgical Changes*; undo unrelated edits immediately.
- File can't be edited → output the intended edit. Create/remove debug files; keep only relevant code.

## Citation Over Paste

- Reference code by `path:lineRange`; quote only when proposing changes to those lines or the user cannot see the file.
- Prefer `edit` over `write`; `edit` emits only the delta. Use `write` only for new files or files under ~50 lines.

## Output Discipline

- Do not narrate steps, restate rules, or echo tool output; calls and diffs show the work.
- Speak mid-task only for: blockers, questions, decisions the user must make, >60s operations (status every ~60s).
- Final report: what changed (cite `path:line`), verification result, and open items in a few lines.
- Deliverables: code per this file · agent-facing docs/specs/ticket notes per `writing-for-agents` · human prose per `writing-for-humans`.
