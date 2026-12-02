---
name: memory-usage
description: "Discover the project memory catalog at task start; read, write, or maintain persistent project memory when needed."
---

## Required `<project-root>/docs` reads

Shell-read before memory operations (reuse session reads): `<project-root>/docs/memory-providers.md`. If a spec is missing, report the gap and use a documented fallback.

Persistent memory holds facts that are expensive to re-derive and survive across sessions: lessons learned working with the user, written as short notes, not session summaries.

This skill owns discovery, reads, writes, and in-session maintenance. `session-to-memory` owns bulk extraction at session end; invoke it after a session produced several lessons or the user asks to remember the session.

## Memory Catalog Gate

Apply the catalog gate to non-trivial tasks and tasks that depend on stored knowledge. Skip it for trivial tasks that do not.

Before the first project exploration, answer, plan, or mutation, build `<memory-catalog>` for the active project:

1. Use the provider's most complete catalog surface: native index when exposed, current, and complete; otherwise list all memories, following pagination until the catalog is complete.
2. Record each memory's name and description, plus keywords when exposed. An empty catalog is a valid result.
3. Refresh the catalog after a project change or memory mutation; otherwise reuse it within the session.

Memory names come from the catalog. Match relevance from metadata first; use search only after initial discovery.

**Done when:** `<memory-catalog>` holds every memory's metadata, an explicit empty result, or the exact discovery gap. Provider unavailable → report the exact tool/error once and proceed without memory; use only a fallback documented in `memory-providers.md`.

## Load and Search

- Treat the catalog as awareness, not content. Match task wording, module/file names, errors, patterns, and conventions against memory names, descriptions, and keywords.
- Read every plausible memory before answering, planning, or acting. When relevance is uncertain, read the broader or nearest topic.
- Unfamiliar error, pattern, or convention → rescan the current catalog, then read the matching memory before answering.
- User asks "how do we do X here?" → read the related memory first.
- When the provider exposes search, search memory bodies if catalog metadata leaves relevance unresolved or task wording does not map to memory names or descriptions.

## Write Triggers

- Non-obvious invariant or convention learned → write under a topic-specific name.
- Tricky pitfall requiring real investigation → `pitfalls/` path; architectural decision with lasting rationale → `decisions/` path.
- User corrects you or states a preference → write the correction plus the rule to follow next time.
- User asks to remember something → write it with the requested name.

Write at the moment of learning; defer only bulk review to `session-to-memory`. Before writing, compare the candidate against the full `<memory-catalog>`; overlapping candidates edit the existing entry.

### Do NOT write

- Conversation state, task progress, session summaries, scratchpads.
- Transient data (current branch, in-flight PR numbers, today's ticket ID).
- Secrets, credentials, or PII.

## Entry Format

- Short one-line bullets under topic headings, provenance per entry: `[source: <session or task ref>; added: YYYY-MM-DD]`.
- `project_overview` records project shape and general preferences. It is not a discovery inventory; provider index/list remains authoritative.

## Maintain As You Go

Maintain memory only when requested or needed to use or update a relevant entry:

- Consolidate overlapping entries into the better-named one.
- Delete stale entries (transient details, reversed decisions, notes no session would use).
- Repair broken or stale `mem:` references.
- Prefer edit over delete-and-recreate to keep `mem:` references stable.
- Preserve provenance and explicit user preferences when consolidating or pruning.
- A lesson that is a repeatable procedure belongs in a skill, not memory.

## Core Rules

- Leave codebase-readable truth in code; a quick `grep`/`read` recovers it.
- Structure with headings, bullets, tables; split entries past ~100 lines.
- Cross-reference with `mem:<name>`; cite rather than paste bodies.
- Act on memories written this session; they also apply to future sessions.

## Naming Conventions

Slash-separated topic paths; specific, not generic.

- `project_overview`: project shape and constraints.
- `modules/<name>[/<subtopic>]`: module facts, architecture, relationships, narrow subtopics.
- `pitfalls/<topic>`: non-obvious traps and avoidance.
- `decisions/<topic>`: architectural decisions and rationale.
- `global/<topic>`: cross-project knowledge only.

## Operations

Exact tool names and args live in `memory-providers.md`; use only operations the spec exposes. Read memories by cataloged names; when search returns a new relevant name, add it to `<memory-catalog>` before reading it. Many drivers require an active project; verify before memory operations and activate the correct one if none.
