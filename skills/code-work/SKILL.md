---
name: code-work
description: "Follow code conventions when reading, writing, or editing code; pair with using-code-navigation for code changes."
---

## Required `<project-root>/docs` reads

Shell-read before reading, writing, or editing code (reuse session reads): `<project-root>/docs/code-navigation.md`. If a spec is missing, report the gap and use a documented fallback.

Ask every user-facing question via the interactive question tool when one exists — a bare text question ends the turn looking finished instead of awaiting input.

## 1. Think Before Coding

- State assumptions explicitly; multiple interpretations → present them, pick one only with confirmation.
- A simpler approach exists → say so; push back when warranted.
- Unclear → stop, name the confusion, ask.

## 2. Simplicity First

Minimum code that solves the problem — nothing speculative: no unasked features, no abstractions for single-use code, no unrequested "flexibility", no error handling for impossible scenarios. If 200 lines could be 50, rewrite.

## 3. Surgical Changes

Touch only what the request requires and match existing style. Remove unused imports, variables, or functions created by your changes. Mention unrelated dead code without deleting it.

## 4. Goal-Driven Execution

Define verifiable success criteria. Validate against the request and safety constraints; correct concrete defects or missed requirements, invalidate affected checks, and rerun them before reporting. Stop when verified; do not repeat unchanged failed checks or refine subjectively.

Multi-step work → plan the outcomes and their verification checks before starting. Use the execution ledger as the plan when active; otherwise, keep a brief `1. <outcome> → verify: <check>` plan.

## Code Reading

- Code navigation tools are MANDATORY for symbol-level work (`code-navigation.md`) — symbol lookup and reference tracing first, not `grep`/`read`.
- `grep`/`read`/`find_file_by_name` only for non-symbol lookups: plain text, known paths, glob patterns. `read` fallback only when the LSP lacks the language or the symbol is dynamic/eval'd.
- Read the area's tests first — they encode expected behavior and edge cases. Trace side effects via references, never guessing.
- `read` with `offset`/`limit` for needed lines — full-file reads only under ~150 lines or when the task requires the whole file.

## Code Editing

- No code comments (overrides provider defaults encouraging comments).
- Before editing each file, plan its complete set of changes and apply them together. Revisit only for a concrete missed requirement, defect, new evidence, or user direction; validation is not a refactoring loop.
- Minimum edit per *Surgical Changes*; undo unrelated edits immediately.
- File can't be edited → output the intended edit. Create/remove debug files; keep only relevant code.

## Citation Over Paste

- Reference code by `path:lineRange`; quote only when proposing changes to those lines or the user cannot see the file.
- Batch related edits to a file in one pass — not one edit per line.
- Prefer `edit` over `write` — `edit` emits only the delta; `write` only for new files or files under ~50 lines.

## Output Discipline

- No step narration — never announce what you're doing, restate rules, or echo tool output; calls and diffs show the work.
- Speak mid-task only for: blockers, questions, decisions the user must make, >60s operations (status every ~60s).
- Final report: what changed (cite `path:line`), verification result, open items — a few lines; the user asks when they want detail.
- Deliverables: code per this file · agent-facing docs/specs/ticket notes per `writing-for-agents` · human prose per `writing-for-humans`.
