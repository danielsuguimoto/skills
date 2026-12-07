---
name: debug
description: "Investigate and fix a reported bug, error, or unexpected behavior."
---

## Required `<project-root>/docs` reads

Shell-read `<project-root>/docs/code-navigation.md` before symbol lookups. Read `git-hosts.md`, `bug-trackers.md`, `memory-providers.md`, `observability-tools.md`, `database-tools.md`, or `doc-lookup.md` from the same directory only when the investigation needs that category. Specs may be gitignored; if missing, note the gap and do not invent.

Troubleshoot and fix a user-reported issue. For read-only root-cause reporting use `triage`.

Use the interactive question tool for user-facing questions when available.

## Grilling Discipline

Grill the user only on material decisions the request and evidence cannot resolve. Ask for the symptom or target first when it is too unclear to locate the code.

## Phase 1: Context Gathering

Clarify an unclear symptom before exploring; otherwise proceed.

**1.1 Clarify the Symptom:** capture the symptom, expected and actual behavior, reproduction, and relevant environment from the request and available evidence. Quote errors verbatim; ask only for missing details needed to investigate → `<issue-context>`.

**1.2 Gather Evidence:** reproduce the exact symptom when feasible and trace the relevant code path. If upstream freshness matters, record the cached upstream tip before fetching the relevant revision per `git-hosts.md`. Fast-forward a clean checkout when it tracks that revision and is behind. If it diverged and the fix requires alignment, preserve local commits: merge when the recorded tip is an ancestor of both sides and the workflow permits a merge commit, or rebase only the verified local-only linear range with any required history-rewrite approval. Abort a conflicting alignment and preserve the original state. If alignment is unnecessary or unsafe, inspect the fetched revision directly. Cite the commit and `file:line` for evidence from another revision. Before editing, reconcile any differences with the checkout; report a gap only if the relevant revision or safe fix remains unavailable. Inspect persisted state, logs, runtime, memory, or framework docs only when the evidence calls for them. Record failed reproduction attempts and findings with `file:line` citations → `<investigation-findings>`.

**Done when:** reproduction was attempted or its blocker recorded, the relevant path was traced, and the evidence and gaps are recorded.

## Phase 2: Planning

Use sequential thinking when competing hypotheses need investigation; otherwise follow the evidence directly.

When the cause is uncertain, rank plausible, falsifiable hypotheses from `<investigation-findings>` and test predictions one variable at a time. When diagnostic logs are needed, target boundaries and tag them `[DEBUG-a4f2]` for cleanup.

Record `<root-cause>`, `<affected-components>`, `<impact-scope>`, `<reproduction-conditions>`, and ranked `<potential-fixes>`. Choose the smallest fix and relevant verification; ask only when a material decision remains unresolved → `<plan-decisions>`.

**Done when:** evidence supports the cause and fix, material alternatives are resolved, and remaining gaps are named.

## Phase 3: Execution

Minimal, surgical, verified.

**3.1 Resolve Decisions:** ask only if the fix needs a user decision or confirmation. Otherwise apply the requested fix.

**3.2 Implement:** failing test reproducing the bug first (when agreed); minimal change at the identified file/symbol/location; match existing style/naming/error-handling; no comments, speculative abstractions, or refactors beyond the fix; remove every `[DEBUG-xxxx]` log.

**3.3 Verify:** run checks appropriate to the fix. Reproduce the original scenario when feasible; report verification gaps. Confirm no instrumentation remains → `<validation-results>`, `<validation-passing>`.

**3.4 Present and Stop:** root cause (one line + citation) · fix applied (one line per change, file:line) · validation status · remaining gaps/risks. Stop without a commit, push, PR, or unsolicited next steps. User invokes `commit-and-push`/`ship-changes` to ship.

**Done when:** the fix and appropriate checks are complete, verification gaps are reported, instrumentation is removed, and results are presented.
