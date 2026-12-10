---
name: adjust
description: "Apply requested fixes, improvements, or refactors to existing code."
---

# Adjust

Work on the code as it exists, regardless of VCS state.

Use the interactive question tool for user-facing questions when available.

## Required `<project-root>/docs` reads

Shell-read before adjusting (reuse session reads): `<project-root>/docs/code-navigation.md`; when tracker artifacts participate, `<project-root>/docs/issue-trackers.md`; when testing artifacts require project setup or constraints, `<project-root>/docs/testing.md`. If a spec is missing, report the gap and use a documented fallback.

## Scope Boundary

Act on the request only. Propagating applied adjustments to detected affected artifacts is part of the workflow. Do not perform VCS operations, reply to review threads, suggest follow-ups, or widen scope unless asked. Do not send customer-facing replies. The user ships separately.

## Quick Reference

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

- Input: `<adjustment-input>` = user adjustment request (free-form prose, possibly multi-point); session context, open files, and pending todos never supply it.

## Grilling Discipline

Use `grill-with-codebase` only for unresolved decisions that code and the request cannot answer. Proceed directly when scope and intent are clear.

### 1. Capture the Request

Read `<adjustment-input>` → `<adjust-raw>`. Empty, missing, or only a question → STOP, ask for concrete adjustments. Reference expansions supply only their visible content; missing material details → ask.

### 2. Grill: Clarify the Request

Resolve these from the request and code. Ask only about material unknowns:

- **Intent:** desired outcome.
- **Target:** confirm named files or symbols against code; locate candidates otherwise.
- **Scope:** explicitly out of scope; existing behavior that must not change.
- **Priority:** multi-point → which matters most; recommend ordering.
- **Conflict check:** compare the requested outcome with current behavior and relevant invariants, patterns, or decisions. Existing code describes current behavior, not a reason to discard the requested change. Surface material conflicts and resolve trade-offs the request does not settle.
- **Spec check:** a spec card reachable (ticket ref in `<adjustment-input>`/conversation, or linked from the loaded ticket) → load it unless the session already holds its body, full current comment thread, checklists, and patch attachments, including confirmation when optional artifacts are absent. After reuse or loading, exclude patches superseded by a later revision, including notices without replacements. A request point contradicting a spec item or a locked `Solution` decision → **divergence**: show the spec line vs. the request, ask whether the spec should change. Record each as `<spec-divergence>` (`confirmed`/`declined`); additions the spec simply doesn't cover aren't divergences.

Store as `<request-context>`. Intent still undefined after one round → stop and list unknowns; do not act speculatively.

### 3. Parse Into Actionable Items

Split `<adjust-raw>` + `<request-context>` into `<adjust-item>`s: `id` (`A1`, `A2`, …), `file`, `lines`, `category` (`critical`|`important`|`style`), `suggestion` (one-line imperative), and any material design conflict. Implement requested behavior changes even when current behavior differs; resolve unclear conflicts without silently rejecting the request. An item tracing to a `declined` `<spec-divergence>` → `<not-applying>`; a `confirmed` one → flag `diverges-spec`. `noise`/`question` → `<not-applying>` with reasons.

### 4. Detect Propagation Targets

Using `<adjust-item>`s, inventory artifacts named, visible, or already loaded in the current context, plus artifacts directly linked from loaded tickets and specs: spec cards, triage findings, customer or source tickets and issues, implementation plans or todos, test plans or scenarios, and testing or validation reports → `<artifact-context>`. Load or refresh only artifacts needed to decide applicability: tracker artifacts through `issue-trackers.md`; local artifacts through their identified paths. Do not scan broadly or create artifacts.

For each artifact and adjustment, test material impact: a changed outcome, requirement, constraint, owner, target, root cause, fix boundary, scenario expectation, validation verdict, or completion state. Record each impact as `<propagation-target>` (`artifact`, `kind`, `adjustment-ids`, `affected-items`, `update-mode` (`revise`|`supersede`|`flag-stale`), `reason`). Record each artifact with no material impact as `<propagation-unaffected>`.

An artifact that cannot be loaded or refreshed → `<propagation-blocked>` with target, reason, and intended update when known. Pause implementation only when the missing artifact is needed to resolve the code change itself; otherwise continue and carry the blocked status into Step 9.

Done when every `<artifact-context>` artifact is classified as a `<propagation-target>`, `<propagation-unaffected>`, or `<propagation-blocked>`.

### 5. Plan Implementation

Fast path: every actionable item is a specific suggestion with no conflicts → `<implementation-plan>` = `trivial`, skip to Step 6. Otherwise order `critical` → `important` → `style`, then file, then line; validate each against requested behavior and preserved contracts; map cross-item dependencies → `<dependencies>`.

Before changing each file, plan its complete set of edits and apply them together.

### 6. Resolve Plan Decisions

Ask only when the implementation or propagation plan requires a user decision or confirmation. Otherwise implement the requested changes without presenting a plan.

### 7. Implement

Critical first, existing patterns, minimal edits, no comments unless asked → `<changes-count>`.

### 8. Validate Changes

Run checks appropriate to the changes → `<validation-results>`, `<validation-passing>` (`yes`/`no`). Confirm changes address the request points; correct concrete defects or missed requirements, invalidate affected checks, and rerun them before reporting. Report failures or unavailable checks; do not repeat unchanged failed checks or refine subjectively.

### 9. Propagate Adjustments

Propagate only applied adjustments, after validation so artifact status reflects `<validation-results>`. If implementation or validation changed an adjustment's behavior or brought another artifact into the current context, classify or reclassify it under Step 4 before writing. Make the smallest truthful update. Preserve unrelated content, IDs, requester wording, evidence, and history. Preserve completion states only when their outcome and acceptance condition remain satisfied; reset them when the adjustment materially changes the outcome or validation shows it unmet.

Explicit invocation authorizes the propagation writes defined here; do not ask again solely to post or edit. Honor tool-enforced permissions, privacy boundaries, and destructive-action gates.

- **Specs, implementation plans, triage findings, and internal issues:** revise workflow-owned body sections, checklist items, patches, root-cause or fix lines, `Solution`/`Notes`, and scenario references so they match the applied behavior. Edit in place when supported; otherwise post one superseding correction note.
- **Customer-visible tickets and issues:** propagate only through writes verified to stay internal. Update workflow-owned sections or checklists only after verifying their internal visibility; otherwise use a verified internal note with applied adjustment IDs, validation status, and affected requirements. No verified internal write path → record the target blocked instead of writing.
- **Test plans and scenarios:** revise affected unrun scenarios, expected results, and supporting checks. Flag affected executed scenarios as stale or needing rerun; never edit their recorded actions, observations, evidence, or original outcomes.
- **Testing or validation reports:** update living summary, coverage, or status fields only when the format separates them from evidence. Otherwise append an addendum or post a correction note marking affected conclusions superseded or needing rerun. Never rewrite evidence, observations, or verdict history.

When a write fails or the artifact cannot be updated safely, record `<propagation-blocked>` with target, reason, and intended update. Done when every `<propagation-target>` is updated or blocked, and every `<artifact-context>` artifact has terminal accounting (`updated`, `flagged-stale`, `unaffected`, or `blocked`).

### 10. Present Results

Concise summary, then stop: one line per applied change · propagation status per detected artifact (`updated`, `flagged-stale`, `unaffected`, or `blocked` with reason) · validation status · `<not-applying>` with one-line reasons · `<changes-count>` if tracked.
