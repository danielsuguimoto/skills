---
name: pr-fix-ci
description: "Fix code that causes PR checks to fail."
---

## Required `<project-root>/docs` reads

Shell-read before fixing failing CI checks (reuse session reads): `<project-root>/docs/git-hosts.md`. If a spec is missing, report the gap and use a documented fallback.

Fix failing CI checks on a PR: read logs, fix code, push, verify. Tools: git host (`<project-root>/docs/git-hosts.md`). Check source: `gh pr checks` / `gh pr view --json statusCheckRollup`.

Modes: `review` (default) or `auto`; only the literal `auto` argument explicitly supplied by the user skips the Step 10 approval gate, whether supplied directly or forwarded verbatim by a caller. Invocation and caller-generated authorization never skip it. `<pr-ref>` is the only authoritative source for the target PR; never infer from the current branch.

Use the interactive question tool for user-facing questions when available.

### 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

The literal argument `auto` → `<execution-mode>` = `auto`; a general instruction to proceed, fix, or handle the PR is not `auto`; extra guidance → `<additional-context>`; caller workspace handoff → `<workspace-context>`; otherwise → `review`. Resolve `<pr-ref>` from the explicit PR number/URL, else the unambiguous PR targeted by the session's current work. Missing or ambiguous → ask; never pick an unrelated PR. Load current PR and check state even when the reference came from the session.

### 2. Load PR Context
Verify git host auth (`git-hosts.md`). `git rev-parse --show-toplevel` → `<repo-path>` (use as `cwd`). View the current PR, including its `statusCheckRollup`, via git host view PR or the spec CLI fallback. Reuse an in-session copy of the same PR's state or check rollup loaded earlier this session when it still covers the needed fields; reload what is missing or changed, including new check results. Extract `<pr-branch>`, `<base-branch>`, `<pr-number>`, `<pr-url>`. `git branch --show-current` → `<current-branch>`.

### 3. Identify Failing Checks
Reuse Step 2's check rollup; if the host omitted it, load checks via `git-hosts.md` before deciding. Collect checks in `FAILURE`, `ERROR`, `CANCELLED`, `TIMED_OUT` → `<check>` with `<name>`, `<state>`, `<run-id>` (Actions only), `<url>`. If none failed, report pending checks if any, otherwise report no failing checks; stop without waiting.

### 4. Read Failure Logs
Per `<check>`: Actions run → `gh run view <run-id> --log-failed` (fallback `--log` if empty). Non-Actions → open `<url>` and read rendered output via `webfetch` if reachable, else record `<url>` for the user. Extract `<error-lines>` (first error/stack/assertion), `<failing-file>`, `<failing-test>`, `<failing-command>`.

### 5. Triage Failures
Define `<task-slice>` from the failure evidence: `<error-lines>`, `<failing-file>`, `<failing-test>`, `<failing-command>`, and the changed paths or hunks they implicate. Include direct dependencies needed to diagnose the failure; widen only when evidence shows shared behavior, cross-file causes, or scope ambiguity. Load the PR file list and the narrowest diff slices covering failure-implicated paths through `git-hosts.md`; full-diff fallback → retain only overlapping hunks. A log without a path → select candidate paths from the failing test or command; unresolved ambiguity widens `<task-slice>`.

The PR body, commits, or branch name references an issue/card AND every `<check>` appears `flaky`, `infra`, or `required-status` per the definitions below → compare failure evidence with the PR title/body, relevant commits, and changed paths inside `<task-slice>` via the git host (`git-hosts.md`). Only when that evidence rules out a PR-related cause for every failure → classify and record each as below. A possible connection or missing evidence → continue; known flakiness alone does not establish independence. Until checkout, compare PR and base evidence via the git host or fetched refs, not the current working tree.

Anchor `<pr-intent>` at the smallest sufficient scope. A compile, lint, type, or focused test failure whose log and overlapping changed hunk identify a localized mechanical cause → use PR title/body plus that failure evidence. Behavioral, flaky, cross-cutting, or premise-sensitive failures → add commit messages and ticket briefs (see Ticket Brief) for the issue/card references needed to connect the failure to PR behavior, establish a premise, or arbitrate scope. For each scope-relevant target PR decision reference returned by a needed brief, reuse loaded feedback or retrieve only that decision and its status context (`git-hosts.md`); unavailable or ambiguous → note the gap. A needed but unusable brief → fall back to PR title/body plus any verified decision; note the gap.

When the PR references issues/cards and `<pr-intent>` or PR changes target a failure, investigate the PR-related cause before classifying it as `flaky`.

Classify each `<check>`:
- `code`: caused by the PR's code or preventing its requested outcome (compile error, test failure, lint) → fix candidate for Step 8.
- `flaky`: transient (network timeout, race, known-flaky test) → rerun per Action Rerun; don't fix code.
- `infra`: environment/runner (missing secret, service down, quota) → report; rerun only if user confirms.
- `required-status`: required check missing/pending (e.g. no recent review) → out of scope; report.
- Premise check: a `code` failure in code the PR doesn't touch, or one showing `<pr-intent>`'s assumed behavior no longer holds → verify against `<base-branch>` and the original request or spec. A pre-existing failure that prevents a requested outcome remains in scope; an unrelated pre-existing or drifted failure → `<not-fixing>` with reason. Don't widen scope silently. PR scope covers the PR's changed files and hunks, code directly affected by those changes, and everything connected to the issues, cards, or client tickets the PR references; a `code` fix requiring changes outside it → `<not-fixing>` with reason and report it for a user decision, never implement it without explicit direction.

Record `<classification>`; `flaky`/`infra`/`required-status` → `<not-fixing>` with reason, as does a `code` failure whose remedy is out of scope or otherwise declined. `<actionable-checks>` = `code` failures not marked `<not-fixing>`; empty → apply Action Rerun when required, then report the summary and stop before checkout.

### 6. Align Local Branch
Use a composite alignment operation only when it guarantees the branch, replay, and preservation rules below; otherwise treat it as absent.

Caller-forwarded `<workspace-context>` for the same `<pr-ref>` and workspace may supply prior checkout evidence. Reuse that alignment only after fetching the PR head and confirming the recorded commit is unchanged, the current path matches the workspace, the worktree and index are clean, HEAD is on the recorded checkout, the PR head is an ancestor of HEAD, and the recorded head remote matches the PR head repository. When all hold, record the checkout as `<active-branch>` and the remote as `<head-remote>` without repeating checkout mechanics. Any missing or mismatched fact → use the full alignment below.

`<pr-branch>` unavailable → STOP. Inspect the worktree and index; uncommitted or untracked changes → STOP and ask the user to preserve them before continuing. Fetch the PR head and record its commit → `<pr-head-commit>`. Align via `Align PR branch for editing` in `git-hosts.md` → `<active-branch>`; if it fails due to a behind or diverged local branch, use the fallback below; other failures → STOP. Spec lacks the operation → the fallback: `git switch <pr-branch>` when it exists and tracks the head repository's `refs/heads/<pr-branch>`; any other same-named branch is a collision → `git switch -c` a distinct branch at `<pr-head-commit>`, never modify it; no same-named branch → git host checkout PR or `gh pr checkout <pr-number>` (fast-forward only, fails on a diverged branch) → `<active-branch>`. After checkout, match a Git remote to the head repository; fork checkouts may add it → `<head-remote>`, no match → STOP. Behind → fast-forward to `<pr-head-commit>`; behind alone never blocks. Ahead → continue and flag commits the push publishes. Diverged → `git rebase <pr-head-commit>`, linear range only; a merge in the range → STOP; a clean replay (already-upstream commits drop on their own) → continue, flag the replayed commits in the report; conflict → `git rebase --abort`, STOP and report. No code edits until HEAD is on `<active-branch>` and `<pr-head-commit>` is an ancestor of it. `<pr-branch>` stays the remote destination, not a required local name.

### 7. Plan Fix
Fast path: every `<actionable-checks>` entry straightforward, no cross-check dependencies → `<implementation-plan>` = `trivial`. Partition `<actionable-checks>` into `<fix-groups>` (shared file lands in one group) and mark `parallel-eligible` per the criteria below before skipping to Step 8 when dispatch is viable: three or more groups or the user's explicit request. Otherwise ordered fix list (compile/build → test → lint; then shared file, then check); sequential thinking merges failures sharing one root cause → `<dependencies>`; partition `<actionable-checks>` into `<fix-groups>` (shared root cause or shared file lands in one group) and mark a group `parallel-eligible` when its files are disjoint from the other groups, it has no cross-group dependencies, and it runs no commands writing shared mutable state such as lockfiles or build caches.

### 8. Implement Fix
On `<active-branch>`, make focused, minimal changes following existing patterns. `parallel-eligible` `<fix-groups>` may be implemented in parallel, with one subagent per group editing only its assigned files, only with three or more groups or the user's explicit request to delegate, and only when a suitable subagent profile exists; shared-cause or doubtful-independence failures stay serial. Collect each group's changed files into `<fix-files>`, verifying they stayed within its boundaries; discard or reset a failed group's changes before validating or pushing. Never mix successful and failed group edits. Retry its checks serially in this session; record checks still failing as unresolved in `<validation-results>` and surface them at the approval gate or STOP report, never as fixed. Local validation, commit, and push stay serial. Fix the root cause; never disable a failing test. Fix what it asserts unless the assertion is wrong; justify any assertion change against the request, spec, and code evidence → `<changes-count>` and `<fix-files>`.

### 9. Validate Locally
Reproduce each fixed `<check>`'s `<failing-command>` locally. Set `<validation-passing>` to `no` if any local check fails, including a failed serial retry from Step 8; `unverified` if any check could not run or remains unresolved without a confirmed local result; `yes` only if all pass. Record the details in `<validation-results>` and list unresolved checks at the gate or STOP report.

### 10. Approval Gate (mandatory in `review` mode)
Stop on failed validation or no fixes. Show the PR, fixed checks, file count, local validation (including unverified checks), deferred failures, and existing commits the push would publish. In `review` mode ask once to commit and push this batch: `Go Ahead` authorizes both; `Needs Review` means refine, regroup if files changed, revalidate, and ask again. An unanswered or declined gate stops publication. Explicit `auto` authorizes commit and push for this batch without asking. Honor tool-enforced permissions; no second confirmation for the approved scope.

### 11. Commit and Push (after `approved` or `auto`)
Use a composite push-recovery operation only when it guarantees the replay, revalidation, and retry rules below; otherwise treat it as absent.
Inspect the worktree and index again, including changes within `<fix-files>`. Unexpected changes → STOP and preserve them. If the target or batch changes materially after approval, return to Step 10 in `review` mode, even if the run started in `auto`. Stage and commit only `<fix-files>` with explicit pathspecs (message convention per `commit-and-push`), then `git push <head-remote> <active-branch>:<pr-branch>`. Rejected non-fast-forward (head moved since `<pr-head-commit>`) → `Recover rejected PR push` in `git-hosts.md`; spec lacks the operation → re-fetch and `git rebase --onto <new-head> <pr-head-commit>`. This replays only commits added on top of the recorded head, so replaced PR commits never return; linear range only → a merge → STOP; clean → revalidate on the rebased tree; retry once only if validation passes and the batch is unchanged, then record `<pr-head-commit>`; conflict → `git rebase --abort`, STOP. Never force-push or use a generic message like "fix ci". After a successful push, report and stop without polling CI.

## Action Rerun

Use this section only when no automatic trigger will supersede the failed run. A push that updates the PR head after the failure, including new commits, retriggers these actions → skip the manual rerun to avoid duplicate runs. The failed run's original trigger is not coverage. When no code changes are needed, no superseding trigger applies, and a non-`code` failure requires retry, rerun its action once through the rerun operation in `git-hosts.md`, using `<run-id>` or `<url>`; if the spec lacks a rerun operation, report the gap. Rerun `flaky` failures without asking. Rerun `infra` failures only after user confirmation. Treat another queued or in-progress run on the current head that started after the failure, or is known to supersede it, as sufficient. Verify host acceptance and record `<rerun-results>`; report failed triggers as blockers. Skip `required-status` items and failures with a possible PR-related cause. A rerun never substitutes for a required code fix or push.

## Ticket Brief

Reuse current, scoped evidence; otherwise use `issue-trackers.md` to dedupe by tracker/ID, read only scoped fields, and read the latest comment page for behavior or constraints. Follow older material or other links only to settle a gap; for the target PR return decision references without fetching feedback. Return cited answers, decision status (confirmed/proposed/superseded), gaps and blockers; mark partial answers and leave tracker state unchanged. Read inline, or delegate one bounded read-only brief when it saves distracting context or the user requests it; pass the refs, scope, `<project-root>` and target PR. Worker unavailable → inline; completed lookup blocker → do not retry. Missing spec → report the gap.

## Output
Summarize fixed checks, local validation, action reruns, and pushed state. At the gate, use one line per fix, e.g. "Fixed N failing checks across M files" + validation + "pushed to `<active-branch>`". Never claim CI green without verification.
