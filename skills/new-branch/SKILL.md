---
name: new-branch
description: "Create a work branch from a description, ticket, issue, or current work."
---

## Required `<project-root>/docs` reads

Shell-read before creating or switching to the branch (reuse session reads): `<project-root>/docs/git-hosts.md`. If a spec is missing, report the gap and use a documented fallback.

Use the interactive question tool for user-facing questions when available.

An explicit branch request authorizes creating and switching to the resolved work branch, whether invoked directly or forwarded by an orchestrating workflow. Execute without a separate confirmation; honor tool-enforced permissions.

# Branch From Argument or Work

Create and switch to a categorized branch. All git/gh operations follow `git-hosts.md`.

| Operation | Tool | CLI fallback |
|-----------|------|--------------|
| Load change state | git host change scan | change-scan fallback per spec (sync first per spec, then ahead) |
| Create branch | git host branch create (`branch_name`), if it does not publish | `git checkout -b <cat>/<slug>` |

### 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Classify the explicit argument first. A forwarded `<ticket-url>` counts as the ticket argument; a forwarded `<ticket-mode>` = `skip` suppresses session inference and sets `<arg-mode>` = `none`. `<orchestrated-branch-mode>` = `create-or-stop` means the caller owns current-branch reuse. Otherwise, without an explicit argument, use the unambiguous ticket targeted by the session's current work; ambiguous → ask. Classify the result → `<arg-mode>` (`description`|`ticket`|`none`) + `<branch-context>`:

- **Description:** free-form text, not a URL/issue link → use directly as `<branch-context>`.
- **Ticket/issue link:** get a ticket brief (see Ticket Brief) scoped to title and purpose, plus labels/type for branch naming only when no `<branch-category>` is forwarded → `<branch-context>`. A forwarded `<ticket-brief-result>` covering that scope → reuse it directly, no second read; a forwarded blocker for the same reference → accept it as the final lookup outcome, never retry. No usable brief → fall back to a slug-relevant fragment (issue number, path slug); note the gap.
- **None:** no argument or session ticket; `<branch-context>` empty; name derived from git changes (Step 2).

### 2. Load Changes

Validate git changes every invocation.

Pre-scan forwarded → use `<current-branch>`, `<uncommitted>`, `<ahead-commits>`, `<change-summary>`, `<branch-category>` directly; skip to Step 3.

Otherwise: (1) load change state per the table → `<current-branch>`, `<uncommitted>`; (2) `<uncommitted>` empty → check ahead using `origin/<current-branch>..<current-branch>`, or `origin/<default>..HEAD` on a detached `HEAD` (sync per `git-hosts.md` first to avoid stale refs) → `<ahead-commits>`; (3) analyze `<uncommitted>`, or `<ahead-commits>` as fallback. Group into logical themes and summarize what and why → `<change-summary>`.

### 3. Check Blockers

- Nothing to branch from: `<arg-mode>` = `none` AND `<uncommitted>` AND `<ahead-commits>` all empty → STOP: "Nothing to branch from."
- `<orchestrated-branch-mode>` = `create-or-stop` AND `<current-branch>` is neither empty nor the detected default → STOP: "Branching skipped because the caller did not select this branch for reuse."
- Already on a work branch: `<current-branch>` has a `(feature|fix|refactor|docs|test|chore|feat|bugfix|hotfix|perf|build|ci)/` prefix → STOP: "Branching skipped because the current branch already looks like a work branch."

Note: `<arg-mode>` = `description`/`ticket` → missing git changes do NOT block; the branch is created from the argument and the empty change state is recorded as validation output.

### 4. Determine Category and Slug

`<branch-category>` forwarded from pre-scan → reuse; only generate the slug. Otherwise infer:

- `ticket` → from ticket type/labels first; fall back to `<change-summary>` + `<branch-context>`.
- `description` → from `<branch-context>`; fall back to `<change-summary>`.
- `none` → from `<change-summary>` + `<branch-context>`.

Categories: `feature` (new functionality) · `fix` (bug fixes) · `refactor` (restructure, no behavior change) · `docs` · `test` · `chore` (tooling/deps/maintenance) · `perf` · `build` · `ci`.

Slug: concise kebab-case, 2-4 descriptive words → `<branch-slug>`. Source: `description`/`ticket` → `<branch-context>` (consult `<change-summary>` only to disambiguate); `none` → `<change-summary>` + `<branch-context>`.

### 5. Create and Checkout Branch

`<branch-category>/<branch-slug>` via git host branch create or `git checkout -b` per the table. Base: `<uncommitted>` or `<ahead-commits>` non-empty → current checkout; else `origin/<default>` (fresh from the Step-2 sync), passed to the branch-create operation only when it accepts a base. Never track the base: the new branch must have no upstream, so a later publish establishes `origin/<new-branch>`. Verify after creation. Branch exists → retry once with numeric suffix (`-2`) → `<new-branch>`.

Output the new branch name. Pull or publish only when the user explicitly requests it.

## Ticket Brief

Reuse current, scoped evidence; otherwise use `issue-trackers.md` to dedupe by tracker/ID, read only scoped fields, and read the latest comment page for behavior or constraints. Follow older material or other links only to settle a gap; for the target PR return decision references without fetching feedback. Return cited answers, decision status (confirmed/proposed/superseded), gaps and blockers; mark partial answers and leave tracker state unchanged. Read inline, or delegate one bounded read-only brief when it saves distracting context or the user requests it; pass the refs, scope, `<project-root>` and target PR. Worker unavailable → inline; completed lookup blocker → do not retry. Missing spec → report the gap.
