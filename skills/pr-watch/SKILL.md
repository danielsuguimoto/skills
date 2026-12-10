---
name: pr-watch
description: "Watch a PR for review feedback and CI checks until reviews are complete and checks have finished without failure."
---

## Required `<project-root>/docs` reads

Shell-read before watching a PR (reuse session reads): `<project-root>/docs/git-hosts.md`. If the spec is missing, report the gap and use a documented fallback.

Use the interactive question tool for user-facing questions when available.

Explicitly invoking `pr-watch` authorizes dispatching `pr-fix` for evidence-backed replies and resolutions and `pr-fix-ci` for CI fixes. Commit and push still require each fix skill's own approval gate; only the literal `auto` argument explicitly supplied by the user skips it.

## 1. Select the PR

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Resolve `<pr-ref>` from the explicit PR number/URL, else the unambiguous PR targeted by the session's current work. Missing or ambiguous → ask; never select an unrelated PR. Record the repository, PR number, URL, and current head. Define the Step-1 authorization forwarded to fix skills: evidence-backed replies and resolutions on the bounded feedback, never commit or push; include `auto` only when the user explicitly supplied the literal `auto` argument, otherwise fix skills run their default approval gates. Verify git host access and that `pr-fix` and `pr-fix-ci` are available; record a missing skill and its installation as a blocker and required action.

## 2. Observe

Repeat Steps 2–4 until a clean verdict or an explicit stop condition. Keep the watch active between passes.

The first pass never waits. After a pass that finds nothing actionable and keeps watching, wait 60 seconds before the next pass; complete the wait with a standalone sleep or timed wait — do not estimate elapsed time or use `while` or `for` loops, and restart an interrupted or unconfirmed wait. Skip the wait when a fix skill returns, the head or PR state changed, or the interval already elapsed during intervening work — verify elapsed time with `date +%s` timestamps, never assume. Consistency re-reads within a pass are exempt. Host rate limits still apply.

Each pass reads the watch state via `git-hosts.md`: head, PR state, review threads, reviews, flat comments, review requests, and check results — in the fewest calls the host supports, paginating until every category is complete. On the first pass for each head, and again after a head change, also load the description, commits, changed files, and diff once and reuse them until the head changes. An in-session snapshot of the same head loaded by another skill this session may serve as a pass's reads if it covers these categories, but watch state must be collected after the last PR mutation it reflects — read it fresh after a fix skill returns. Every pass reads every watch category, including completed and failed checks; never judge a pass from check results alone. Identify expected reviews from the PR's review requests, required review policy, and review automation visible for the PR. Review completion can be evidenced by submitted reviews, review state, threads, or comments, never by a check-run status. An expected reviewer or review bot's unambiguous approval or no-findings comment tied to the current head completes that review even without a submitted review status; treat it as a review event, not actionable feedback. Require positive evidence tying the comment to the current head, such as an explicit revision or a host-linked review run that examined it; timing alone does not establish the reviewed revision. Do not claim it satisfies a host's formal approval requirement unless the host recognizes it. Review bots can hold a check pending while awaiting replies after the review itself is done. Identify expected checks from host policy and applicable CI configuration, even when some checks have already reported; refresh policy/configuration when it may have changed. Associate results with the head they examined; missing expected checks are not started. A head change invalidates previous clean review and check results. Recheck the head after the reads; if it changed, discard the snapshot and reload before routing.

Collect actionable feedback from threads, nonempty review bodies, and distinct flat comments, including bot findings; exclude own-agent items and CI, coverage, or deployment notices. Deduplicate restatements. Track item identity, updates, and fix-skill outcomes across passes so already assessed flat feedback is not dispatched again unless changed. Clear recorded blockers when fresh evidence shows they no longer apply. Track outstanding review requests and decisions separately from check results; a completed review comment can resolve the review wait even if the host has not updated the request or review status. Pending or missing check runs are not evidence of an incomplete review.

## 3. Route

Before dispatch, a closed or merged PR → stop; report a clean verdict only if the clean conditions were already verified before closure.

- New or updated feedback, or an unresolved thread needing attention → invoke `pr-fix` for `<pr-ref>` with the Step-1 authorization and `<feedback-boundary>` naming the triggering items and prior fix outcomes as context. Preserve its validation and publication gates.
- Failing checks → invoke `pr-fix-ci` for `<pr-ref>` with the Step-1 authorization. Preserve its triage, validation, and publication gates.
- When both exist, handle feedback first. After either skill returns without a stop condition, return to Step 2 before deciding what remains; a push starts a new head's review and check cycle.

Invoke each skill serially, forwarding `<pr-ref>` and listed inputs verbatim as explicit input; never rely on harness invocation syntax to carry them. If a required skill is unavailable, an approval is declined, or a fix is blocked or deferred, record the item and reason. Before routing each later pass, record any unchanged feedback or failure that remains after a completed attempt. Skip dispatch for a recorded item until its evidence or blocker changes; route other actionable items normally. If any check is pending, continue observing in Step 4; otherwise stop and report the item and reason. Never treat an unanswered reviewer decision, failed reply or resolution, or unverified fix as clean.

## 4. Wait or Finish

When the current snapshot otherwise meets the clean conditions, re-read the watch state and applicable policy/configuration once as this pass's confirmation; recheck the head after those reads. If it changed, discard the snapshot and return to Step 2. Newly actionable feedback or failed checks → return to Step 3 with the refreshed snapshot. Finish clean only on that fresh, consistent snapshot of the current head after confirming none of the stop conditions below applies: every expected review has completed on that head, no outstanding changes request, unresolved thread, or unaddressed feedback remains, and no check is pending or has failed. Report missing or never-reported checks with the verdict; do not claim they passed. A review that never ran is not a clean result. Unavailable review evidence or an unknown expected review set is a blocker.

Record blockers when evidence shows a required check's producer cannot run for this PR; a check or review prerequisite awaits human authorization; an outstanding changes request has neither actionable feedback nor a trackable reviewer decision; or a retained older-head approval lacks current-head evidence and no trackable review run, request, or verified pending prerequisite will start a fresh review. Record the required action and responsible party when known. Notify the user immediately of each new human-action blocker, then keep watching pending checks without repeating the notification.

Record a completed check whose terminal conclusion is neither accepted as successful nor routable to `pr-fix-ci` as a failure as a blocker. While any check is pending, keep watching even when another check has failed or any blocker is recorded. Otherwise, stop and report recorded blockers; if none exist and an expected review has not completed on the current head, a reviewer decision is outstanding, or a review prerequisite is pending, keep watching. Return to Step 2 for the next pass; do not end the watch after scheduling a wait or completing one pass. On a clean verdict or explicit stop, report the PR, head, review and check results, and any blockers.
