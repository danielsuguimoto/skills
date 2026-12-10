---
name: implement
description: "Implement a ticket or planned change on an existing feature/fix branch, or on master."
---

## Required `<project-root>/docs` reads

Shell-read before implementing: `<project-root>/docs/code-navigation.md`, `<project-root>/docs/git-hosts.md`; also read `<project-root>/docs/issue-trackers.md` when a ticket is supplied. Specs may be gitignored; if missing, note the gap and do not invent.

Use git host operations (`git-hosts.md`) for branch check and pull latest; all git host tools need `repo_path`.

## Canon

- Use the interactive question tool for user-facing questions when available.
- **Request-shaped scope.** `<request-shape>` = type (`fix`, `change`, `feature`), requested outcome, explicit constraints, and smallest implied boundary. `fix` restores expected behavior at its owner; `change` modifies existing code/behavior through the module's current pattern without adding capability; `feature` adds a capability or workflow. Keep discoveries outside the boundary out of the diff; report them separately.
- **Proof before structure.** Existing behavior owners are the default surfaces. A new service, class, layer, module, file, or copied behavior needs `<reuse-proof>`: nearest owner/analog checked (`file:line`, or searched scope with `none found`), governing-pattern fit/gap, contract/side-effect fit/gap, exact wiring or smallest compatible entry point, and either the uncovered behavior plus why that extension cannot safely cover it or the explicit user requirement mandating the structure. Structural names in specs, checklists, targets, or patches are suggested mechanics unless explicitly required.
- **Verified or asked.** The original request, applicable spec, and explicit decisions establish required outcomes; current code establishes actual behavior and implementation constraints. Preserve each in-scope outcome when code differs. Consume verified spec decisions, file targets, and constraints as settled; validate their current-code fit, but do not reopen ticket ambiguity or re-prove what the spec already settled. Resolve code-answerable unknowns in Step 4; unresolved material unknowns go to Step 6. Never use plausible defaults.
- Stop each inspection as soon as concrete evidence resolves the material uncertainty; never perform open-ended exploratory reads.

## 1. Capture Input

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Explicit ticket reference/URL → `<ticket-url>`. Otherwise, if the request explicitly selects an approved plan, use that plan. If neither is supplied, use the unambiguous ticket targeted by the session's current work. Ambiguous → ask; a ticket mentioned without a resolvable reference → ask for it. Without a ticket, use the approved plan in the request or conversation; no plan → ask for it.

## 2. Load Planning Context

When `<ticket-url>` exists:

1. Reuse current in-session evidence when it covers requirements, decisions, patch status, linked implementation evidence, and notes posted this session. Otherwise load the primary ticket body, checklists, and needed comments via `issue-trackers.md`. Inspect older comments only when no current authoritative spec or reviewed decision summary covers prior requirements/decisions. A missing ticket-load tool → `BLOCKED` with `NO_MCP_ACCESS` only while material gaps remain.
2. When the primary ticket is a derived spec or triage summary, load its linked original request unless current session evidence already covers it. Otherwise load linked tickets when their decisions inform implementation. Read attachments or nested links needed for the original problem, requirements, decisions, or supersession → `<attachment-insights>`. Record material gaps.
3. Establish whether proposed patches were superseded by a later spec revision; supersession without replacement removes the patch. If current status is uncertain, record the gap and do not apply the patch.
4. Anchor `<spec-intent>` in the original problem, requested behavior, acceptance criteria, and explicit user decisions. Derive `<request-shape>` from the original request or explicitly selected plan. Separate requester asks and user decisions from agent-generated diagnoses and proposals. Treat targets, patches, Solution mechanics, and checklist mechanics as proposals unless explicitly required.

Map each in-scope original ask and spec outcome to `<active-outcomes>`, `<deferred-outcomes>` as below, or an explicit sourced exclusion; a missing spec item or unchanged code does not erase an ask. For each required outcome, identify the source ask or user decision it serves, or the concrete dependency on one. Partition product outcomes shown to exceed the source in a derived spec and outcomes dependent on them into `<deferred-outcomes>`; the remaining requirements are `<active-outcomes>`. Exclude deferred outcomes from Steps 4–7, implement and verify independent active work, then surface the mismatch and ask for a decision in Step 8. No independent active work → ask before proceeding. An explicit instruction to implement the supplied spec or a broader plan is authoritative for its stated scope; report the mismatch without asking for duplicate approval. If the source is unavailable, report the gap without inventing intent or treating absence as a proven mismatch.

When the user approves deferred work, record the decision in `<spec-intent>`, update `<request-shape>`, and recompute the partition and dependencies: promote approved outcomes and newly unblocked dependents to `<active-outcomes>`, retaining other deferred work. No active outcomes → stop. Approval before branch setup → finish Step 2, then continue at Step 3; approval after Step 8 → return to Step 4, preserving verified independent work unaffected by the decision.

Returns (distilled): `<ticket-name>`, `<ticket-url>`, `<ticket-id>`, `<ticket-title>`, `<ticket-summary>`, `<ticket-board>`/`<ticket-websiteId>`, `<ticket-list>`/`<ticket-state>`, `<feature-area>`, `<spec-intent>`, `<request-shape>`, `<acceptance-criteria>`, `<related-entities>`, `<blockers>`, `<gaps>`, `<requirement-items>` (parsed, not yet a todo list).

Primary ticket load fails or `BLOCKED` → report and stop. Without a ticket, derive applicable fields from the approved plan and leave ticket-only fields empty. Set `<work-title>`/`<work-summary>` from the ticket or approved plan. An approved plan or planning-phase ticket needs no further plan approval.

## 3. Detect & Use Working Branch

Load branch + status → `<current-branch>`; relevance uses the work title/summary slug, not the ticket id, as in `new-branch`.

**Hard rules:**

- NEVER create a branch: no `git checkout -b`, branch-create tool, or `new-branch` invocation.
- NEVER check out a branch other than `master`/`main`: no searching local/remote matches or switching to an existing feature/fix branch.
- The only permitted switch is to `master`/`main`, only when the current branch is unrelated.
- Uncommitted changes → STOP; ask the user to stash/commit first. Never discard them.

**Resolution:**

- Relevant: current branch slug matches `<work-title>`/`<work-summary>`, or is `feature/*`, `fix/*`, or `feat/*` with a work-derived slug → stay. If an upstream exists, fetch it: behind → fast-forward; ahead → stay, unpushed commits ship through `new-branch`/`ship-changes`; diverged → use *Conditional: upstream divergence*. Without upstream, do not create or publish one. Behind its base → pull/rebase onto it; behind alone never blocks.
- Current `master`/`main` → stay.
- Detached `HEAD` → fetch per `git-hosts.md`: `HEAD` == `origin/<default>` → stay as base; clean and behind → advance detached checkout to the tip; otherwise → stay because workspace commits belong here. Never switch detached `HEAD` to `master`/`main`.
- Unrelated → switch to `master`/`main`.
- Working branch is `master`/`main` only → pull latest (`git pull origin master` for master).
- Confirm clean state before proceeding.

**Conditional: upstream divergence:** rebase `@{u}` only when the replay range is linear. A merge in `@{u}..HEAD` → STOP. Clean replay → continue; conflict → `git rebase --abort`, STOP, and report. Merge commits can carry edits a clean replay silently drops.

## 4. Gather Codebase Context

Inspect only what is needed to map `<active-outcomes>` to current code: affected paths, relevant callers, conventions, governing patterns, proposed targets, and the premise (bug path, invariant, or behavior `<spec-intent>` assumes). Resolve targets against current code and report material premise drift → `<context-files>`.

If tool access is `BLOCKED`, use scoped fallback discovery: grep model/route/feature-flag names, `find_file_by_name` for controllers/repositories/resources, code navigation (`code-navigation.md`), and 1-2 key files to resolve ambiguous targets. Stop when the target mapping is concrete.

**Surface gate:** verify the spec's reuse targets in current code. If reuse is unresolved, check the nearest analogous flow and relevant shared code; confirm contract and side effects fit before wiring. Complete `<reuse-proof>` before any behavior-carrying structure or copied behavior. Without proof, choose the outcome-serving existing-surface change. `<implementation-shape>` follows the owning module's governing pattern and `<request-shape>` type. If a material user decision prevents verified mapping, jump to Step 6 before building the final todo list; after the decision, return here and revalidate the affected shape.

**Stop when** every active outcome maps to an existing owning surface or a structural addition backed by `<reuse-proof>` → `<implementation-shape>`.

**Evaluate the solution:** compare proposed mechanics with current code and the simplest viable pattern-conforming alternative. If a simpler approach satisfies every active outcome and explicit constraint, use it without further approval, even when it changes targets, patches, or removes unnecessary planned steps. Update `<implementation-shape>` and retain a mapping from each active outcome to implementation or validation. Report substantive deviations and why they preserve intent; do not silently discard requirements or sync the ticket unless asked.

For each additional surface or behavior, record the concrete dependency on a required outcome; shared domain, reuse, parity, or a pre-existing defect alone is not sufficient. Preserve existing workflows for fixes unless replacement is required. Keep safeguards needed to make the selected change safe; report unrelated findings separately.

## 5. Build Todo List

After the surface gate, derive deliverables from `<active-outcomes>`, `<implementation-shape>`, `<request-shape>`, `<spec-intent>`, `<requirement-items>`, `<acceptance-criteria>`, and checklists. Retain source item IDs; group related edits serving one outcome. Treat proposed targets and patches as starting points, not binding instructions.

**Todo format:** `id` (inherited or `T1`, `T2`, …), `content` (short imperative naming the deliverable), `file` (proposed or `TBD`), `symbol`, `location`, `patch` (if useful), `status` (`pending`).

Rules: every active outcome maps to a deliverable; order by dependency; no workflow items (context, validation, presentation, commit); mark `in_progress` on start and `completed` once verified. Never leave an item `in_progress` across context boundaries. Write outcomes as behavior on owning surfaces; structural names remain suggested unless explicit or proven. Missing active requirement → add `pending` with justification; revise when the approach changes.

## 6. Resolve Open Questions (optional)

Grill the user only when at least one holds, pre-implementation or on Step-7 loop-back:

- A needed target cannot be resolved unambiguously.
- A material behavior, scope, target, pattern, or premise claim remains unverified after Step 4 and cannot be resolved from current code.
- Material `<gaps>`/`<blockers>` remain.
- Spec requirements contradict each other.
- A material product or design trade-off requires user decision; implementation shapes alone do not.
- The chosen change conflicts with an invariant, lifecycle hook, or convention and resolution is unclear.
- Premise validation shows the assumed bug path, invariant, or expected behavior no longer holds and the right outcome or resolution is unclear.

None hold for active outcomes → skip to Step 7. Deferred scope decisions wait for Step 8 when independent work exists. Grilling per `grill-with-codebase`. Record each decision into `<implementation-shape>` or the affected todo item; re-sync the todo list when it exists, not the ticket card. Stop when every active question resolves; don't reopen settled decisions.

## 7. Implement on Working Branch

Implement focused, minimal changes on the resolved branch. `<spec-intent>` and `<request-shape>` bound the change; report unrelated improvements, refactors, or hardening without implementing them.

Drive off `<todo-list>`: next unimplemented `pending` → `in_progress` → implement the chosen approach. Verify immediately when useful; otherwise return the item to `pending` with an implemented-awaiting-verification note and proceed. Batch checks for related deliverables after implementation; mark `completed` only when its outcome is verified. Failed or unverified items remain pending and are reported. Fresh premise drift mid-edit → reevaluate in Step 4, reconcile the active todo, then resolve material questions in Step 6 before continuing. Exactly one `in_progress` at a time. Run focused checks as needed and relevant project checks after implementation.

**Test items:** use existing test conventions and cover required behavior; adapt proposed test targets and patches to the chosen approach. Include relevant lint and tests in batch verification.

## 8. Audit & Present Implementation

Reconcile the full diff against `<spec-intent>` and `<request-shape>` both ways: every active outcome demonstrated or flagged, and every diff hunk inside the request boundary and tracing to a deliverable (untraced → revert or flag). Check each new behavior-carrying service, class, layer, module, file, or copied behavior against Step 4 `<reuse-proof>`; check conformance to the owning module's governing pattern.

A structural addition missing required proof, unapproved pattern departure, avoidable addition or duplication, or implementation miss → return affected todos to `pending`, invalidate prior checks, correct and verify in Step 7 before presenting. Validation corrects concrete defects and missed requirements, not subjective refinements. If premise or surface evidence changed, return to Step 4 first. Failed or unavailable checks leave affected items pending; report the gap rather than repeating unchanged checks. Report substantive departures from proposed mechanics and why they still satisfy intent.

Final report per `code-work` → *Output Discipline*: changed files (`path:line`), validation result, unfinished items, status + diff stat (`git-hosts.md` change scan).

Report `<deferred-outcomes>` and their dependencies as unfinished; ask for the scope decision after independent work is verified. Apply the Step 2 approval transition; declined or unanswered outcomes remain out of the diff.

STOP here. Never commit, push, or request publication approval; the user ships via commit-and-push / ship-changes.
