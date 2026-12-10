---
name: to-specs
description: "Turn a request or ticket into an implementation spec, standalone or after triage, and sync it to the ticket system; leave application code unchanged."
---

## Required `<project-root>/docs` reads

Shell-read before turning the request into a spec (reuse session reads): `<project-root>/docs/code-navigation.md`, `<project-root>/docs/issue-trackers.md`; when relevant, also read `<project-root>/docs/git-hosts.md` (revision), `<project-root>/docs/database-tools.md` (persisted state/schema), or `<project-root>/docs/doc-lookup.md` (library/API uncertainty). If a spec is missing, report the gap and use a documented fallback.

## Canon

- Treat ticket systems generically. Leave application code unchanged.
- **Effort scales with the task.** Gather only evidence needed to define the requested outcome and a viable approach. A localized fix usually needs one implementation item. Stop each inspection as soon as concrete evidence resolves the material uncertainty; never perform open-ended exploratory reads.
- **Request-shaped scope.** `<request-shape>` = type (`fix`, `change`, `feature`), requested outcome, explicit constraints, and smallest implied boundary. `fix` restores expected behavior at its owner; `change` modifies existing code or behavior through the module's current pattern without adding capability; `feature` adds a capability or workflow. Every item traces inside the boundary; adjacent improvements, hardening, refactors, and discoveries stay out (Notes only when material).
- **Proof before structure.** The nearest existing behavior owner is the default surface. Behavior fitting an existing class/module lands there. A new service, class, layer, module, file, or copied behavior requires `<reuse-proof>`: nearest owner/analog checked (`file:line`, or searched scope with `none found`), governing-pattern fit/gap, contract/side-effect fit/gap, exact wiring or smallest compatible entry point, and either the uncovered behavior plus why that extension cannot safely cover it or the explicit user requirement mandating the structure. Features also use existing owners/patterns until proof supports new structure.
- **Verified or asked.** Ground material behavior, scope, target, and pattern claims in the authoritative request, current code, or explicit user decision. Resolve code-answerable unknowns in Step 4; unresolved material unknowns go to Step 5. Never use plausible defaults.
- **Spec boundary: implementation.** Include code needed to deliver the behavior, including shipped scripts and queries; include unit tests when they cover meaningful regression risk or the request calls for them. Manual/visual checks, operational checks, and post-deploy verification, including queries or scripts used only for verification, belong to separate workflows.
- **Loop with the user, never with yourself.** Iteration lives in Step 5 and user-requested revision loops: no internal review/refactor/self-critique cycles, drafts, or partial specs. Use the interactive question tool for user-facing questions when available.

<spec-template>

## Destination: the outcome this effort delivers.
## Problem Statement: the user-facing problem or opportunity.
## Solution: the simplest viable approach and explicit constraints; distinguish required decisions from suggested mechanics.
## Notes: include only material context or dependencies. Implementation items sync as a checklist (Step 10).

</spec-template>

## 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Explicit ticket reference/URL → `<ticket-url>`; any other input → `<request>`; extra focus/constraints → `<additional-context>`. A written `<request>` is authoritative; skip session inference. Without a ticket or `<request>`, use the unambiguous ticket targeted by the session's current work; ambiguous → ask. Without a ticket or arguments → use the ticket list tool to discover unresolved assigned tickets first, then fall back to `<request>` from the conversation.

## 2. Load Planning Context

`<ticket-url>` exists → reuse a complete, current in-session copy (full comment thread plus this session's synced notes) or load it via `issue-trackers.md` → `<planning-context>`; attachments per spec → `<attachment-insights>`. No `<ticket-url>` → the request/conversation is `<planning-context>`. Empty or missing → stop.

On a triage handoff, select the asks routed to `to-specs` by ask ID and identifying text from the in-session handoff or latest applicable synced triage findings; use source-message references as context, not as the sole selector for multiple asks in one message. For older handoffs without IDs, use unambiguous identifying text; if the selection remains ambiguous, ask rather than widen it. Use other ticket material only as evidence or constraints for those asks. An explicit user selection supersedes the handoff. Without a handoff or selection, retain the standalone ticket scope.

## 3. Interpret Planning Context

Derive for the selected asks, using the full ticket (raw text + comments): `<planning-objective>`, `<request-shape>`, `<operative-constraints>`, `<proposed-technical-direction>`, unresolved `<open-questions>`, and `<spec-ticket-url>` (linked spec-destination ticket URL, or the verified destination already synced this session for the same request; empty when none). Keep earlier comments defining constraints, business rules, implementation decisions, migration rules, naming, sequencing, and scope.

Anchor `<source-request>` per distinct ask in the requester's own statement, following linked source conversations when the ticket is a derived spec or triage summary. Record source and any explicit user direction or decision. Separate questions from requested fixes/changes/features; internal findings and proposed solutions are evidence, not authorization to change the outcome. An explicitly selected plan or user direction can set a broader outcome. If a needed source is unavailable, report the gap rather than presenting inferred intent as fact. Multiple independent subsystems → flag immediately; help the user identify pieces, relationships, and build order; plan the first subsystem through the normal flow. Big problems: name the destination first, keep output on one ticket; split only when the user asks.

## 4. Gather Context

Run before any user question so the interview never asks what the codebase answers:

- **Revision:** when code freshness matters, fetch the relevant revision per `git-hosts.md` and use it for freshness-sensitive repo context and reuse proof. If the checkout is behind or diverged, inspect the fetched revision directly; cite its commit and `file:line` without changing the checkout. Report a freshness gap only if the relevant revision or targets remain unavailable.
- **Project standards:** relevant `<project-root>/docs/` specs and active memory only when needed to decide the change → `<project-standards>`.
- **Repo:** inspect the affected path and relevant callers; confirm current behavior and validate `<proposed-technical-direction>` → `<repo-context>`. Verify triage reuse leads against current code. If reuse is unresolved, check the nearest analogous flow and relevant shared code. Identify the owning module's governing pattern from the nearest analogous implementation. Produce `<reuse-proof>` for the chosen surface and any proposed structure. Use database tools when schema or live data matters.
- **Docs:** resolve material library/API uncertainty per `doc-lookup.md` → `<doc-context>`.
- **Skills:** invoke domain skills needed to plan the implementation → `<skill-context>`.

**Stop when** the outcome, viable approach, implementation surface, and material targets are grounded in concrete evidence. Resolve remaining material product/scope/design uncertainty in Step 5; do not continue exploratory reads.

## 5. Clarify Requirements with User

Ask only when a material product, scope, behavior, or design unknown or decision remains after Step 4. Otherwise proceed directly; no skip justification in the spec.

Code-answerable questions are out of bounds. Ask only about material scope, behavior, trade-offs, or conflicts the codebase and request cannot settle. Each question names what was checked, explains each option in one line, and flags the recommendation (`(recommended)` on its label), grounded in `<repo-context>`. Never restate previous answers.

When a decision needs the user, use the grilling/interview skill if available, passing relevant planning and repo context. Store resolved decisions as `<clarified-requirements>`. After clarification and each revision, recompute `<request-shape>` from `<source-request>`, `<operative-constraints>`, and locked scope decisions; locked decisions supersede conflicting earlier constraints. Do not proceed until material decisions are resolved.

## 6. Choose Technical Approach

Choose the nearest existing behavior owner when its contract and side effects fit; otherwise choose the smallest compatible extension to that owner. Follow the owning module's governing pattern; depart only for an explicit requirement or user decision. Treat service, class, layer, module, and file names in proposed mechanics as suggestions unless explicitly required. A new structure or copied behavior enters only with `<reuse-proof>`. Compare alternatives only when a material trade-off affects the outcome or an explicit constraint. Ask the user to choose only when that trade-off requires their decision → `<technical-approach-decision>`.

## 7. Build Action Inventory

Identify the fewest changes inside `<request-shape>` needed to deliver the destination, using affected targets from `<repo-context>`. Group closely related edits by deliverable; omit unchanged surfaces and speculative hardening.

For each deliverable, record its source ask or explicit user decision, or the concrete dependency that makes it necessary for a sourced deliverable. Prefer preserving the existing behavior and surface for a fix; a replacement workflow, additional audience, platform, or product capability needs its own source, decision, or demonstrated dependency. Shared domain, parity, reuse potential, and a discovered defect alone do not establish that dependency. Keep necessary security and regression safeguards for the chosen change. An unanswered question is not a change requirement; route it for an answer unless the user also directs a change.

## 8. Shape the Spec

Resolve the destination per Step 10 and load its current state before assigning item IDs; defer ticket creation until sync. Compare its description, requirements, completion states, and patches with the selected asks. If existing content cannot be partitioned or round-tripped safely, leave the destination unchanged and report the sync blocker.

Turn `<planning-objective>`, `<operative-constraints>`, `<proposed-technical-direction>`, `<clarified-requirements>`, `<technical-approach-decision>`, repo findings, `<project-standards>`, `<doc-context>`, and `<skill-context>` into the spec. Write per `writing-for-agents`: bullets over paragraphs, one fact or decision per line, `file:line` citations where useful, no motivational prose.

- `<spec-title>`: short, useful title.
- `<spec-description>`: concise template; restate `<source-request>` in the requester's terms with its source reference and name request type, intended outcome, approach, material constraints, and smallest implied boundary. Cite any user decision that changes the source scope; label triage proposals as such. In Solution, cite the existing implementation and wiring point (`file:line`) when proposing reuse through new wiring. For an in-place edit, cite affected code when useful. For new structure or copied behavior, include `<reuse-proof>`; for explicitly required structure, cite that requirement and integration point as the structural rationale. Omit empty Notes. Suggested mechanics guide implementation; explicit requirements and user decisions bind it.
- `<requirement-items>`: short, outcome-oriented items for the smallest set of deliverables. Use stable IDs (`S1`, `S2`, ...); group related edits serving one outcome instead of one item per patch or surface. Write outcomes as behavior on owning surfaces; structural names appear only for explicit user requirements or proven necessary structure. Name verified files/symbols when useful, not guessed locations. Include a minimal patch only when it clarifies a non-obvious decision.

Check coverage, traceability, and evidence in both directions: map every selected source ask and constraint to a spec outcome or explicit sourced exclusion, and trace each new or revised item to its source ask, decision, or concrete dependency from Step 7. Current code does not narrow a requested outcome. Cut unneeded items and resolve unverified material claims through Steps 4-5. Flag an unconfirmed target or material uncertainty for review. Include code changes only; runtime operations belong to deploy. New and revised items cover only the selected scope.

After that check, finalize `<requirement-items>` and allocate unique IDs against the full destination. For a partial update, set `<spec-title>` to its existing title, merge the finalized revision into `<spec-description>`, and build the checklist payload from existing state plus those finalized items. Preserve all out-of-slice text, items, IDs, completion states, and patches, including legacy checklists. Use the same finalized items and IDs in the presentation, checklist payload, and patch references; if the revision changes, rebuild the payload and present the revision before syncing.

## 9. Present Spec

Present the full, concise spec exactly once in chat: `<spec-title>`, `<spec-description>`, `<requirement-items>`. Flag material uncertainty.

**Content approval gate:** ask the user to approve the spec content through the interactive question tool when available, or in chat otherwise; do not proceed to Step 10 until approved. This one approval authorizes this spec's entire Step 10 batch: create or update the resolved spec ticket, add or supersede any patches comment or attachment, and link it from the source ticket when applicable. Execute those writes without further prompts; honor tool-enforced permissions. A revision request returns to Step 5, reshapes the spec, and presents the revision once through the same gate. Never offer to apply/implement/execute; user asks to implement → decline, point to the implementation workflow.

## 10. Sync Ticket

Sync via the issue tracker sync tool (`issue-trackers.md`); the synced spec joins in-session ticket context for downstream reuse. After the sync response or reload confirms the destination, record its URL as `<spec-ticket-url>` for subsequent revisions and keep `<ticket-url>` reserved for the source ticket. Final output: the ticket URL.

Before updating an existing destination, verify its loaded state is current. If it changed, rebuild the merge and IDs in Step 8 and present the revised spec in Step 9 before syncing.

- `title`: `<spec-title>`; `description`: `<spec-description>` (for full specs, Destination/Problem/Solution and optional Notes, without items or patch code).
- `checklists`: JSON array matching `{name, items: [{name, completed}]}`; reconcile only workflow-owned checklists. For full-scope updates, the desired owned state is one Implementation checklist superseding any legacy Validation checklist:
  - `{"name": "Implementation", "items": [{"name": "<requirement-item-encoded>", "completed": <completion>}, ...]}`
  - `<requirement-item-encoded>`: `S1: <outcome> - <verified targets when useful>` (no patch code; checklists are short tracking items).
  - On creation, `<completion>` is `false`.
  - On an update, derive `<completion>` from the destination's current spec and Implementation checklist loaded during `refUrl` resolution:
    - Match retained requirements by unchanged outcome text, using stable IDs to disambiguate duplicates or reordering.
    - Preserve completion only when the outcome and its binding constraints or acceptance conditions are unchanged; reset new or materially changed outcomes and items affected by revised constraints to `false`.
    - Omit the checklist write only when the owned checklists already exactly match the desired state, including item text and completion states, and the sync tool supports partial writes; unrelated checklists do not affect this decision. Otherwise send the desired Implementation state, removing any legacy Validation checklist on full-scope updates while preserving valid completion states.
    - When replacement is required, include unrelated checklists verbatim with their completion states. If the tracker cannot round-trip them safely, leave them unchanged and report the checklist sync blocker instead of overwriting them.
  - Verify the `checklists` schema against the sync tool's source before calling.
- `patches comment`: only when a patch clarifies a non-obvious decision, post it with its item ID as a ticket comment; if comments are unavailable, attach it as a file. When updating a ticket with older patches in the selected scope, identify them as superseded in the new comment or attachment, including when the revision has no patches.

**`refUrl` resolution:** perform in Step 8; deterministic, never by asking. Load the resolved ticket's state first; replace/delete an existing ticket only when the user asks:

- `<spec-ticket-url>` set and open → update it.
- `<ticket-url>` points at an open ticket on the spec tracker itself → update it.
- Resolved ticket flagged completed/done → create instead; never reopen or reuse it.
- No open spec ticket → omit `refUrl`, create the ticket (asking whether to create is a process violation), post its URL back to the source ticket when it lives on a different tracker and supports comments/links, output the new URL.
