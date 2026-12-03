---
name: session-to-memory
description: "Save durable lessons after a non-trivial session or on request."
---

## Required `<project-root>/docs` reads

Shell-read before extracting or persisting session knowledge (reuse session reads): `<project-root>/docs/memory-providers.md`. If a spec is missing, report the gap and use a documented fallback.

This skill owns bulk extraction at session end. `memory-usage` owns catalog discovery, write triggers, naming, entry format, and in-session maintenance. The memory-provider spec supplies driver mechanics (tool names, args).

Explicit invocation authorizes this skill's reversible memory writes without a separate confirmation per entry; deletions still require explicit user approval. Honor tool-enforced permissions.

## When to Run

- End of a non-trivial session that produced reusable knowledge.
- User asks to save/remember/persist the session's learnings.
- Before handing off a session that uncovered invariants, pitfalls, or decisions worth keeping.

Not for trivial sessions (single command, one-line answer, no investigation).

## Inputs

Scan: conversation history (requests, decisions, corrections, surprises) · tool output (errors, root causes, schema facts, command results) · files touched (paths, patterns, conventions) · active artifacts (plans, ADRs, commits; reference, don't duplicate).

## Extraction Targets

Pull only what clears the `memory-usage` write bar: non-obvious invariants, mandated conventions, user corrections and preferences, investigated pitfalls, decisions and rationale, module facts, or external API quirks and limits.

Drop what fails the bar: restated code/comments, greppable style, mistake narratives, one-off phrasing/typos, reversible preferences, trivial structure, public doc defaults.

## Procedure

1. **Survey + Filter:** scan conversation history, tool outputs, touched paths, including unwritten lessons → distilled candidate list of `(topic-path, one-line substance, source citation)` clearing the write bar. Discard the rest.
2. **Dedupe:** reuse a fresh `<memory-catalog>` from `memory-usage`; otherwise rediscover it through `memory-providers.md`. Compare candidates against every cataloged name and description; overlapping candidate → edit existing; new topic path → new entry.
3. **Consolidate + Prune:** per `memory-usage` maintenance (merge overlaps, delete stale, repair `mem:` refs, update `project_overview` when project shape or preferences change, preserve provenance + user preferences).
4. **Persist:** each write goes through the memory-provider spec's driver.
5. **Report:** one line per entry written/edited/consolidated/deleted: `topic-path: verb; source citation`; never paste memory bodies. Nothing cleared the bar → say so.

## Hard Rules

Per `memory-usage` (no conversation state, no greppable truth, no secrets, cite don't paste). Memory provider unavailable → report `BLOCKED` and stop; don't invent a fallback store.
