---
name: pr-watch
description: "Watch a PR for review feedback and failing CI checks until the review evidence is clean and no check fails."
---

## Required `<project-root>/docs` reads

Shell-read before watching a PR (reuse session reads): `<project-root>/docs/git-hosts.md`. If the spec is missing, report the gap and use a documented fallback.

Use the interactive question tool for user-facing questions when available.

Explicitly invoking `pr-watch` authorizes evidence-backed replies and resolutions through `pr-fix` and CI fixes through `pr-fix-ci` within their own validation and publication gates. Commit and push approval still follows those gates unless the user explicitly supplied `auto`.

## 1. Select the PR

Resolve `<pr-ref>` from the explicit PR number/URL, else the unambiguous PR targeted by the session's current work. Missing or ambiguous → ask; never select an unrelated PR. Record the repository, PR number, URL, and current head. Pass `auto` to fix skills only when the user explicitly supplied `auto`; otherwise use their default approval gates. Verify git host access and that `pr-fix` and `pr-fix-ci` are available; if either is missing, ask the user to install it and stop.

## 2. Observe

Repeat Steps 2–4 until a clean verdict or an explicit stop condition. Keep the watch active between passes.

On the first pass for each head, load the full PR state, review threads, reviews, flat comments, review requests, and check results via `git-hosts.md`; paginate where needed. An in-session snapshot of the same head loaded by another skill this session may serve as that pass's reads. On later passes, reload PR state and head and refresh each category with complete changes, including completed and failed checks. Reuse a cached category only when a host-supported conditional response or change marker establishes that it covers additions, edits, deletions, and state changes; otherwise reload that category. Every pass reads the full PR picture; never judge a pass from check results alone. Identify expected reviews from the PR's review requests, required review policy, and review automation visible for the PR; a review's completion is evidenced by submitted reviews, review state, threads, and comments, never by a check-run status — review bots can hold a check pending while awaiting replies after the review itself is done. Identify expected checks from host policy and applicable CI configuration, even when some checks have already reported; refresh policy/configuration when it may have changed. Associate results with the head they examined; missing expected checks are not started. A head change invalidates previous clean review and check results. Recheck the head after the reads; if it changed, discard the snapshot and reload before routing.

Collect feedback from threads, nonempty review bodies, and distinct flat comments, including bot findings; exclude own-agent items and CI, coverage, or deployment notices. Deduplicate restatements. Track item identity, updates, and fix-skill outcomes across passes so already assessed flat feedback is not dispatched again unless changed. Track outstanding review requests and decisions separately from check results; pending or missing check runs are not evidence of an incomplete review.

## 3. Route

Before dispatch, a closed or merged PR → stop; report a clean verdict only if the clean conditions were already verified before closure.

- New or updated feedback, or an unresolved thread needing attention → invoke `pr-fix` for `<pr-ref>` with the Step-1 authorization and `<feedback-boundary>` naming the triggering items and prior fix outcomes as context. Preserve its validation and publication gates.
- Failing checks → invoke `pr-fix-ci` for `<pr-ref>` with the Step-1 authorization. Preserve its triage, validation, and publication gates.
- When both exist, handle feedback first. After either skill returns without a stop condition, return to Step 2 before deciding what remains; a push starts a new head's review and check cycle.

Invoke each skill serially. If a required skill is unavailable, an approval is declined, a fix is blocked or deferred, or the same unchanged feedback or failure remains after a completed attempt, stop and report the item and reason rather than repeatedly invoking it. Never treat an unanswered reviewer decision, failed reply or resolution, or unverified fix as clean.

## 4. Wait or Finish

When the current snapshot otherwise meets the clean conditions, reload the full PR state, review threads, reviews, flat comments, review requests, checks, and applicable policy/configuration; recheck the head after those reads. If it changed, discard the snapshot and return to Step 2. Newly actionable feedback or failed checks → return to Step 3 with the refreshed snapshot. Finish clean only on that fresh, consistent snapshot of the current head after confirming none of the stop conditions below applies: every expected review has completed on that head, no outstanding changes request, unresolved thread, or unaddressed feedback remains, and no check has failed. Review evidence is decisive; check results are complementary — pending, missing, or never-reported checks are reported with the verdict rather than blocking it, whether or not checks are configured, and the verdict never claims checks passed. A review that never ran is not a clean result. Unavailable review evidence or an unknown expected review set → stop and report the evidence gap.

If evidence shows a required check's producer cannot run for this PR, stop and report the blocker. A check or review prerequisite awaiting human authorization → stop and report the required action and responsible party when known. An outstanding changes request with no actionable feedback and no trackable reviewer decision → stop and report the blocker. A retained older-head approval with an expected review still missing current-head evidence and no trackable review run, request, or verified pending prerequisite that will start that review → stop and report that a fresh review is needed.

A completed check whose terminal conclusion is neither accepted as successful nor routable to `pr-fix-ci` as a failure → stop and report the result and reason. Otherwise, while an expected review has not completed on the current head, a reviewer decision is outstanding, or a review prerequisite is pending, wait a fixed 60 seconds between refreshes on every pass — the interval never changes with elapsed time or expected completion; pending checks alone do not extend the wait, and host rate limits still apply. Wait for the delay to complete, then return to Step 2; do not end the watch after scheduling a wait or completing one pass. On a clean verdict or explicit stop, report the PR, head, review and check results, and any blockers.
