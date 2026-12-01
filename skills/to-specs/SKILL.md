---
name: to-specs
description: "Turn a request or ticket into an implementation spec, standalone or after triage, and sync it to the ticket system; leave application code unchanged."
---

## Required `<project-root>/docs` reads

Shell-read before turning the request into a spec (reuse session reads): `<project-root>/docs/code-navigation.md`, `<project-root>/docs/issue-trackers.md`; only when the spec touches them — `<project-root>/docs/database-tools.md` (persisted state/schema), `<project-root>/docs/doc-lookup.md` (library/API uncertainty). If a spec is missing, report the gap and use a documented fallback.

Treat ticket systems generically.

**Effort scales with the task.** Gather only evidence needed to define the requested outcome and a viable approach. A localized fix usually needs one implementation item.

**Request-shaped scope.** Derive `<request-shape>`: type (`fix`, `change`, or `feature`), requested outcome, explicit constraints, and smallest implied boundary. Each item traces inside that boundary; adjacent improvements, hardening, refactors, and discoveries belong outside implementation items (Notes only when material). `fix` restores existing behavior at its owner; `change` modifies existing code or behavior through the module's current pattern without adding a capability; `feature` adds a new capability or workflow. Fixes and changes stay local to existing owners and patterns; feature-scale file creation requires `<reuse-proof>`. Even features use existing owners and patterns until `<reuse-proof>` supports new structure.

**Proof before structure.** The nearest existing behavior owner is the default implementation surface. Behavior that fits an existing class or module lands there. A new service, class, layer, module, or file that carries behavior — or copied behavior — requires `<reuse-proof>`: nearest existing behavior owner or analog checked (`file:line`, or the searched scope with `none found`), governing-pattern fit or gap, contract/side-effect fit or gap, exact wiring or smallest compatible entry point, and either the uncovered behavior plus why that extension cannot safely cover it or the explicit user requirement mandating the structure. With no existing owner or analog, record the searched scope, `none found`, and the planned entry point. Without that proof, write the change on the existing surface or leave the target unconfirmed.

**Verified or asked.** Ground material behavior, scope, target, and pattern claims in the authoritative request, current code, or an explicit user decision. Resolve code-answerable unknowns in step 4; unresolved material unknowns go to step 5 instead of plausible defaults.

**Spec boundary: implementation.** List the changes needed to deliver the requested behavior. Include unit test changes in the Implementation checklist when they cover a meaningful regression risk or the request calls for them. Leave manual and visual checks, operational checks, and post-deploy verification (including database queries or scripts) to separate workflows.

**Loop with the user, never with yourself.** All iteration lives in the grilling phase (step 5) and the user-review gate (step 9): no internal review/refactor/self-critique cycles, no drafts or partial specs to the user. Ask every user-facing question via the interactive question tool when one exists — a bare text question ends the turn looking finished instead of awaiting input.

<spec-template>

## Destination — the outcome this effort delivers.
## Problem Statement — the user-facing problem or opportunity.
## Solution — the simplest viable approach and explicit constraints; distinguish required decisions from suggested mechanics.
## Notes — include only material context or dependencies. Implementation items sync as a checklist (step 10).

</spec-template>

1. **Interpret Arguments**: Explicit ticket reference/URL → `<ticket-url>`; any other input → `<request>`; extra focus areas or constraints → `<additional-context>`. A written `<request>` is authoritative — skip session inference. Without a ticket or `<request>`, use the unambiguous ticket targeted by the session's current work; ambiguous → ask. Without a ticket or arguments → use the ticket list tool to discover unresolved assigned tickets first, then fall back to `<request>` from the conversation.

2. **Load Planning Context**: `<ticket-url>` exists → reuse a complete, current in-session copy — full comment thread, this session's synced notes appended — or load it via the issue tracker tool (`issue-trackers.md`), store as `<planning-context>`; attachments per spec → `<attachment-insights>`. No `<ticket-url>` → the request/conversation is `<planning-context>`. Empty or missing → stop.

3. **Interpret Planning Context**: Derive from the full ticket (raw text + comments): `<planning-objective>`, `<request-shape>`, `<operative-constraints>`, `<proposed-technical-direction>`, `<open-questions>` (unresolved only), `<spec-ticket-url>` (a linked spec-destination ticket URL in the source ticket's body/comments/links; empty when none). Keep earlier comments defining constraints, business rules, implementation decisions, migration rules, naming, sequencing, scoping. Anchor `<source-request>` — the requester's own statement (ticket body + requester comments), distinct from internal discussion and triage findings: those inform the spec as evidence but never replace what the requester asked. Multiple independent subsystems → flag immediately; help the user identify pieces, relationships, build order; plan the first subsystem through the normal flow. Big problems: name the destination first, keep output on one ticket; split only when the user asks.

4. **Gather Context** (standards, repo, docs, skills) — runs before any user question, so the interview never asks what the codebase already answers:
- **Sync**: fetch per `git-hosts.md`; the checked-out branch behind → fast-forward a clean tree, dirty/diverged → flag staleness — spec items embed `file`/`location` targets that drift on stale code.
- **Project standards**: relevant `<project-root>/docs/` specs and active memory only when needed to decide the change → `<project-standards>`.
- **Repo**: inspect the affected path and relevant callers; confirm current behavior and validate `<proposed-technical-direction>` → `<repo-context>`. Verify reuse leads from triage against current code. If reuse is unresolved, check the nearest analogous flow and relevant shared code for the same behavior. Identify the owning module's governing pattern from the nearest analogous implementation. Produce `<reuse-proof>` for the chosen implementation surface and any proposed structure. Use database tools when schema or live data matters. Stop when the outcome and viable approach are grounded.
- **Docs**: resolve material library/API uncertainty per `<project-root>/docs/doc-lookup.md` → `<doc-context>`.
- **Skills**: invoke domain skills needed to plan the implementation (e.g., frontend, Livewire) → `<skill-context>`.

5. **Clarify Requirements with User**: Ask only when a material product, scope, behavior, or design unknown or decision remains unresolved after step 4. Otherwise proceed directly; no skip justification in the spec. Ask the next question; never restate previous answers.

**Grilling scope — code-answerable questions are out of bounds; step 4 already answered them.** Resolve candidate questions against the gathered context first. Ask only about material scope, behavior, trade-offs, or conflicts the codebase and request cannot settle. Each question names what was checked, explains each option in one line, and flags the recommendation (`(recommended)` on its label), grounded in `<repo-context>`.

When a decision needs the user, use the grilling/interview skill if available, passing the relevant planning and repo context. Store resolved decisions as `<clarified-requirements>`; reflect them in the spec. After clarification and each revision, recompute `<request-shape>` from `<source-request>`, `<operative-constraints>`, and locked scope decisions, with locked decisions superseding conflicting earlier constraints; use it for the inventory, spec, and coverage check. Do not proceed until material decisions are resolved.

6. **Choose Technical Approach**: choose the nearest existing behavior owner when its contract and side effects fit; otherwise choose the smallest compatible extension to that owner. Follow the owning module's governing pattern; depart only for an explicit requirement or user decision. Treat service, class, layer, module, and file names in proposed mechanics as suggestions unless the requester or user explicitly required the structure. A new structure or copied behavior enters the approach only with `<reuse-proof>`. Compare alternatives only when a material trade-off affects the outcome or an explicit constraint. Ask the user to choose only when that trade-off requires their decision → `<technical-approach-decision>`.

7. **Build Action Inventory**: identify the fewest changes inside `<request-shape>` needed to deliver the destination, using affected targets from `<repo-context>`. Group closely related edits by deliverable; omit unchanged surfaces and speculative hardening.

8. **Shape the Spec**: turn `<planning-objective>`, `<operative-constraints>`, `<proposed-technical-direction>`, `<clarified-requirements>`, `<technical-approach-decision>`, repo findings, `<project-standards>`, `<doc-context>`, `<skill-context>` into the spec below. Write per `writing-for-agents`: bullets over paragraphs, one fact or decision per line, `file:line` citations where useful, no motivational prose.
- `<spec-title>`: short, useful title.
- `<spec-description>`: concise template; restate `<source-request>` in the requester's terms and name the request type, intended outcome, approach, material constraints, and smallest implied boundary. In Solution, cite the existing implementation and wiring point (`file:line`) when proposing reuse through new wiring. For an in-place edit, cite the affected code when useful. For new structure or copied behavior, include its `<reuse-proof>`; for explicitly required structure, cite that requirement and integration point as the structural rationale. Omit empty Notes. Suggested mechanics guide implementation; explicit requirements and user decisions bind it.
- `<requirement-items>`: short, outcome-oriented items for the smallest set of deliverables. Use stable IDs (`S1`, `S2`, ...); group related edits that serve one outcome instead of one item per patch or surface. Write outcomes as behavior on owning surfaces; structural names appear only for explicit user requirements or proven necessary structure. Name verified files/symbols when useful, not guessed locations. Include a minimal patch only when it clarifies a non-obvious decision.

Trace each item to `<request-shape>` or an explicit decision; cut unneeded items. Flag an unconfirmed target or material uncertainty for review. Code changes only — runtime operations belong to deploy. The spec lists only what is included.

9. **User Review** (the only spec presentation): present the full, concise spec exactly once — `<spec-title>`, `<spec-description>`, `<requirement-items>` — and flag any material uncertainty. Check coverage, traceability, and evidence internally; remove unneeded items and resolve unverified material claims through steps 4-5 before presenting. Ask via the interactive question tool — header `Spec Ready`, options `Sync to Ticket` / `Revise Spec`:
> Spec ready: `<spec-title>`. Sync the spec, any patches, and any required source-ticket link, or revise the spec?

Only two outcomes: sync or revise — never offer to apply/implement/execute; user asks to implement → decline, point to the implementation workflow. `Revise Spec` → resolve the revision points (step 5), reshape, re-enter this gate; `Sync to Ticket` → step 10. Sync only on that answer. That answer authorizes this spec's Step 10 batch: create or update the resolved spec ticket, add or supersede any patches comment or attachment, and link it from the source ticket when applicable. Do not ask again for those writes. A material change to the spec or destination beyond the disclosed sync scope requires renewed approval. Honor tool-enforced permissions.

10. **Sync Ticket**: sync via the issue tracker sync tool (`issue-trackers.md`); the synced spec joins the in-session ticket context for downstream reuse. Final output: the ticket URL.
- `title`: `<spec-title>`; `description`: `<spec-description>` (Destination/Problem/Solution and optional Notes — no items, no patch code).
- `checklists`: JSON array matching `{name, items: [{name, completed}]}`; the sync replaces the ticket's checklists — submit only the Implementation checklist, superseding any legacy Validation checklist:
  - `{"name": "Implementation", "items": [{"name": "<requirement-item-encoded>", "completed": false}, ...]}`
  - `<requirement-item-encoded>`: `S1: <outcome> - <verified targets when useful>` (no `patch` code — checklists are short tracking items).
  - Verify the `checklists` schema against the sync tool's source before calling.
- `patches comment`: only when a patch clarifies a non-obvious decision, post it with its item ID as a ticket comment; if comments are unavailable, attach it as a file. When updating a ticket with older patches, identify them as superseded in the new comment or attachment, including when the revision has no patches.
- `refUrl` — resolve deterministically, never by asking; load the resolved ticket's state first; replace/delete an existing ticket only when the user asks:
  - `<spec-ticket-url>` set and open → update it.
  - `<ticket-url>` points at a ticket on the spec tracker itself and open → update it.
  - Resolved ticket flagged completed/done → never reopen/reuse — create instead.
  - No open spec ticket → omit `refUrl`, create the ticket (asking whether to create is a process violation), post its URL back to the source ticket when it lives on a different tracker and supports comments/links, output the new URL.
