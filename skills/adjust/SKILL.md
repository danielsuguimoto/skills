---
name: adjust
description: "Apply requested fixes, improvements, or refactors to existing code."
---

# Adjust

Work on the code as it exists, regardless of VCS state.

Use the interactive question tool for user-facing questions when available.

## Scope Boundary

Act on the request only. Do not perform VCS operations, reply to review threads, suggest follow-ups, or widen scope unless asked. The user ships separately.

## Quick Reference

- Input: `$ARGUMENTS` = user adjustment request (free-form prose, possibly multi-point), parsed directly.

## Grilling Discipline

Use `grill-with-codebase` only for unresolved decisions that code and the request cannot answer. Proceed directly when scope and intent are clear.

### 1. Capture the Request

Read `$ARGUMENTS` → `<adjust-raw>`. Empty or only a question → STOP, ask for concrete adjustments.

### 2. Grill: Clarify the Request

Resolve these from the request and code. Ask only about material unknowns:

- **Intent:** desired outcome.
- **Target:** confirm named files or symbols against code; locate candidates otherwise.
- **Scope:** explicitly out of scope; existing behavior that must not change.
- **Priority:** multi-point → which matters most; recommend ordering.
- **Conflict check:** compare the requested outcome with current behavior and relevant invariants, patterns, or decisions. Existing code describes current behavior, not a reason to discard the requested change. Surface material conflicts and resolve trade-offs the request does not settle.
- **Spec check:** a spec card reachable (ticket ref in `$ARGUMENTS`/conversation, or linked from the loaded ticket) → load it unless the session already holds its body, full current comment thread, checklists, and patch attachments, including confirmation when optional artifacts are absent (shell-read `<project-root>/docs/issue-trackers.md` for the load). After reuse or loading, exclude patches superseded by a later revision, including notices without replacements. A request point contradicting a spec item or a locked `Solution` decision → **divergence**: show the spec line vs. the request, ask whether the spec should change. Record each as `<spec-divergence>` (`confirmed`/`declined`); additions the spec simply doesn't cover aren't divergences.

Store as `<request-context>`. Intent still undefined after one round → stop and list unknowns; do not act speculatively.

### 3. Parse Into Actionable Items

Split `<adjust-raw>` + `<request-context>` into `<adjust-item>`s: `id` (`A1`, `A2`, …), `file`, `lines`, `category` (`critical`|`important`|`style`), `suggestion` (one-line imperative), and any material design conflict. Implement requested behavior changes even when current behavior differs; resolve unclear conflicts without silently rejecting the request. An item tracing to a `declined` `<spec-divergence>` → `<not-applying>`; a `confirmed` one → flag `diverges-spec`. `noise`/`question` → `<not-applying>` with reasons.

### 4. Plan Implementation

Fast path: every actionable item is a specific suggestion with no conflicts → `<implementation-plan>` = `trivial`, skip to Step 5. Otherwise order `critical` → `important` → `style`, then file, then line; validate each against requested behavior and preserved contracts; map cross-item dependencies → `<dependencies>`.

Before changing each file, plan its complete set of edits and apply them together.

### 5. Resolve Plan Decisions

Ask only when the plan requires a user decision or confirmation. Otherwise implement the requested changes without presenting a plan.

### 6. Implement

Critical first, existing patterns, minimal edits, no comments unless asked → `<changes-count>`. Each `diverges-spec` item also updates the spec card (sync per `issue-trackers.md`): rewrite the matching checklist items, patch blocks, and `Solution`/`Notes` lines so the spec reflects the applied change.

### 7. Validate Changes

Run checks appropriate to the changes → `<validation-results>`, `<validation-passing>` (`yes`/`no`). Confirm changes address the request points; correct concrete defects or missed requirements, invalidate affected checks, and rerun them before reporting. Report failures or unavailable checks; do not repeat unchanged failed checks or refine subjectively.

### 8. Present Results

Concise summary, then stop: one line per applied change · spec-card updates when applied · validation status · `<not-applying>` with one-line reasons · `<changes-count>` if tracked.
