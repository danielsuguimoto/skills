---
name: ship-changes
description: "Ship current work end-to-end: branch, commit, push, and open a PR. Use for shipping requests, not PR-only requests."
---

Run the change scan, branch, commit, push, PR creation, and ticket linking in the current session, in order. Invoke installed subskills inline; use the standalone steps below when a companion is missing. A Ticket Brief may run inline or be delegated when the delegation gates permit; delegate another step only on explicit request.

An explicit shipping request authorizes branch creation, commit, push, PR creation, and verified in-scope ticket linking. Execute them without asking for separate confirmation; honor mandatory safety gates.

## Required `<project-root>/docs` reads

Shell-read before shipping end-to-end (reuse session reads): `<project-root>/docs/git-hosts.md`. Missing spec or operation → report the gap; use available standard Git and host interfaces, or stop if unavailable.

Use the interactive question tool for user-facing questions when available.

## Operations

| Operation | Tool | CLI fallback |
|-----------|--------------|--------------|
| Pre-scan change state | git host change scan | change-scan fallback per spec |

All git/gh operations follow `git-hosts.md`. Forward git host tool availability to subskills.

### 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Explicit ticket URL/reference → `<ticket-url>` · explicit skip → `<ticket-mode>` = `skip` · wording influencing branch name/commit → `<additional-context>` · base branch → `<base>`. Without an explicit ticket or skip, use the unambiguous ticket targeted by the session's current work; ambiguous → ask; no session ticket → `<ticket-mode>` = `skip`. A selected ticket → `<ticket-mode>` = `provided`; `skip` → `<ticket-url>` empty.

### 2. Pre-Scan Changes (Shared Context)

Run the change scan once per the table → `<current-branch>`, `<uncommitted>` (status + file list + diff stat), `<ahead-commits>` (`@{u}..HEAD` log; no upstream, e.g. detached `HEAD` → `origin/<default>..HEAD`; empty if none). Collect individual changed file paths, including untracked files, when the scan omits paths or collapses directories. The scan and the ticket brief below are independent; run them concurrently.

When `<ticket-url>` is defined, get a ticket brief (see Ticket Brief) for the original request and relevant requirements. Store the ticket reference and brief or blocker as `<ticket-brief-result>`, even if no usable brief returns. Anchor `<ship-intent>` in the session's work and the brief; compare requested outcomes with the changes and disclose known missing outcomes. No usable brief → use session work and diff for the changes, note the gap, and do not infer the customer's request from the diff. Diff stats and commit messages carry the what; intent supplies the why.

Reconcile `<uncommitted>` against `<ship-intent>`: each changed file maps to a theme or is flagged. Inspect the file's diff (per `git-hosts.md`) when its role is unclear. Ask the user about flagged files (unrelated work, debug artifacts, secrets/dotenv); never sweep them in. Store as `<excluded>` (empty when none).

Derive `<included>` = changed files in `<uncommitted>` that are not in `<excluded>`.

Blocker: `<included>` empty and `<ahead-commits>` empty → STOP: "Nothing to ship."

Build `<change-summary>` from `<included>` (primary) or `<ahead-commits>` (fallback), grounded in `<ship-intent>`: 2-4 logical themes, what and why (not how), considering `<additional-context>`.

Derive `<branch-category>` from `<change-summary>`: `feature`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `build`, or `ci`.

Use an installed companion for its stage; use a standalone path only for a missing companion. Before publishing, resolve the base host/repository and push remote/repository; ambiguous → ask. Verify authenticated PR creation and lookup access and host support for the head, including cross-fork ownership; unsupported or unavailable → stop. Resolve the full destination ref before publishing.

Forward to subskills as explicit input, never relying on harness invocation syntax to carry values:
- `new-branch`: `<additional-context>`, `<current-branch>`, `<uncommitted>`, `<ahead-commits>`, `<change-summary>`, `<branch-category>`, `<ticket-url>`, `<ticket-mode>`, `<ticket-brief-result>`, `<orchestrated-branch-mode>` = `create-or-stop`.
- `commit-and-push`: `<additional-context>`, `<uncommitted>`, `<ahead-commits>`, `<change-summary>`, `<excluded>`, `<pr-update-mode>` = `defer`.
- `pr-create`: `<additional-context>`, `<change-summary>`, `<excluded>`, `<ticket-url>`, `<ticket-mode>`, `<ticket-brief-result>`, and `<base>` when defined.

### 3. Create Work Branch

Skip when `<current-branch>` is NOT the detected default (per `git-hosts.md` fallback) AND is already ticket-related → `<new-branch>` = `<current-branch>`. Ticket-related means the branch slug or embedded reference unambiguously matches the selected ticket or session work.

Otherwise invoke `new-branch`, passing `<additional-context>`, `<current-branch>`, `<uncommitted>`, `<ahead-commits>`, `<change-summary>`, `<branch-category>`, `<ticket-url>`, `<ticket-mode>`, `<ticket-brief-result>`, `<orchestrated-branch-mode>` = `create-or-stop` → `<new-branch>`. Missing companion → stop on a non-ticket non-default branch; otherwise create `<branch-category>/<slug>` at the current checkout without tracking the base; slug is 2–4 kebab-case words from the ticket title or summary. Name collision → try `-2` once. "Nothing to branch from" or "Branching skipped" → STOP and report.

### 4. Commit and Push

`<included>` empty → skip the commit substep; still push when `<ahead-commits>` is non-empty.

Refresh the index. Any staged `<excluded>` path → stop before committing or pushing; ask the user to preserve or unstage it. Leave the index untouched.

`commit-and-push` installed → invoke it, passing `<additional-context>`, `<uncommitted>`, `<ahead-commits>`, `<change-summary>`, `<excluded>`, `<pr-update-mode>` = `defer` → `<hash>`, `<push-target>`, `<remote-tip-before-push>`.

Standalone → stage and commit only `<included>` paths; message `<prefix>: <message>`, lowercase, under 50 characters. Skip the commit when `<included>` is empty. Resolve `<push-remote>` and `<push-ref>` from the verified destination. Query its live tip → `<remote-tip-before-push>`; verified absence → empty, lookup failure → stop. When non-empty, require the cached destination tracking tip `<replay-base>` to exist and be an ancestor of HEAD; otherwise stop and report the missing replay boundary. Push HEAD to that exact remote and ref; set upstream only when absent, preserving existing tracking. Rejected non-fast-forward with no `<replay-base>` → stop and report the missing replay boundary. Otherwise fetch that ref → `<new-tip>`, then `git rebase --onto <new-tip> <replay-base>` over a linear range without merge commits. Clean → retry once; conflict → `git rebase --abort`, stop. Never force-push. Return HEAD as `<hash>` and the actual remote and full ref as `<push-target>`.

Set `<published-head>` = `<hash>`. Set `<first-publish>` = `yes` when `<remote-tip-before-push>` is empty, otherwise `no`. "Nothing to commit or push" → STOP and report.

### 5. Create Pull Request

`pr-create` installed → invoke it with the inputs above plus `<published-head>`, `<push-target>`, and `<first-publish>`.

Standalone → select the requested or default base, fetch it from the verified repository, and compare its three-dot diff with HEAD. Rescan individual untracked files; stop for changes outside `<excluded>`, staged exclusions, a base-branch checkout, or an empty diff. Probe all repo PR-template locations; fill the selected template without changing its structure, or use Ticket, Issue, Description, Checklist. Include the problem, changes, and ticket or `SKIPPED`; disclose known missing requested outcomes or an unverified request source. Title follows the commit convention. Verify `<push-target>` matches the preflight target and its remote ref matches HEAD. Create or find the PR against the verified base and head, pinning the host/repository for lookup; update a stale body without discarding unrelated content, then verify it. Edit fails → report and continue. Link the PR in each verified, in-scope ticket; ask on ambiguous targets and report failed links.

Output the PR URL. Verify the PR link was posted to every verified, in-scope ticket; if the link step was skipped, run it once now without duplicate retries.

**Mandatory:** probe the PR template before composing the body. Accept `<pr-template>` = `none` only after the probe completes.

## Ticket Brief

Reuse current, scoped evidence; otherwise use `issue-trackers.md` to dedupe by tracker/ID, read only scoped fields, and read the latest comment page for behavior or constraints. Follow older material or other links only to settle a gap; for the target PR return decision references without fetching feedback. Return cited answers, decision status (confirmed/proposed/superseded), gaps and blockers; mark partial answers and leave tracker state unchanged. Read inline, or delegate one bounded read-only brief when it saves distracting context or the user requests it; pass the refs, scope, `<project-root>` and target PR. Worker unavailable → inline; completed lookup blocker → do not retry. Missing spec → report the gap.
