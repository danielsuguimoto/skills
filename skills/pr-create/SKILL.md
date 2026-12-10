---
name: pr-create
description: "Open a pull request for the current branch, standalone or during shipping."
---

## Required `<project-root>/docs` reads

Shell-read before creating the PR (reuse session reads): `<project-root>/docs/git-hosts.md`, `<project-root>/docs/issue-trackers.md` when loading or linking a ticket. If a spec is missing, report the gap and use a documented fallback.

Use the interactive question tool for user-facing questions when available.

## Operations

MCP tools take business-level inputs (title, body, base, head), not CLI flags. All git host ops per `git-hosts.md` (detect branch+default base, check uncommitted, fetch base+diff, push, create issue, create/view PR, auth). Ticket comments via issue tracker update-ticket (`issue-trackers.md`).

As a subskill, the caller owns change scanning and branch selection. Forwarded publication evidence means the caller also owns publication; otherwise `pr-create` owns the Step-8 push. `pr-create` always owns PR readiness, metadata, creation, and ticket linking.

An explicit PR or shipping request, or caller-forwarded authorization naming PR creation, authorizes the normal branch push and PR creation. A verified ticket selected within an authorization scope naming ticket linking authorizes posting the PR link there as part of Step 10; create a ticket only in the explicitly selected `auto` mode. Do not ask again for these covered actions. Honor safety gates and tool-enforced permissions.

### 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Base branch → `<base>`; explicit auto-create ticket → `<ticket-mode>` = `auto`; explicit ticket URL/reference → `<ticket-url>` + `<ticket-mode>` = `provided`; explicit skip → `<ticket-mode>` = `skip`; guidance/focus areas, caller-supplied purpose, or layer scope → `<additional-context>`; binding caller title → `<pr-title>`; files deliberately left uncommitted → `<excluded>`; caller-suppressed ticket backlinks → `<link-mode>` = `skip`; caller publication evidence → `<published-head>`, `<push-target>`, and `<first-publish>` (`yes`/`no`); no base → detect default in Step 2. Without an explicit ticket choice, retain a forwarded `<ticket-mode>`; otherwise use a forwarded `<ticket-url>` or the unambiguous ticket targeted by the session's current work as `provided`. Ambiguous → ask; no session ticket → `<ticket-mode>` = `skip`. `skip` → `<ticket-url>` = `SKIPPED`; `auto` → `<ticket-url>` empty until a ticket is created.

### 2. Load & Analyze Changes

- **Context.** `git branch --show-current` → `<current-branch>` (`git-hosts.md`). No `<base>` → detect default base per spec fallback. `<resolved-base>` = user `<base>` or detected default (strip `origin/`). Use `<remote-base>` = `origin/<resolved-base>` for all comparisons; the local base is often stale.
- **Changes.** Rescan worktree and index, listing individual untracked files; fetch `<resolved-base>` from `origin` and record its tip → `<base-tip>`. Diff against `<remote-base>` with **three-dot syntax** (`...`) to exclude base-branch-only changes: ahead log, `git diff --stat`, `git diff` → `<changes>`.

### 3. Check Blockers

Uncommitted changes outside `<excluded>` → STOP (report + list files). A staged `<excluded>` path → STOP (staged work escapes the exclusion). On base branch → STOP (suggest `git checkout -b <feature-name>`). No changes → STOP ("Nothing to include in a PR.").

### 4. Sync with Base

The base can advance while implementation runs. `git merge-base --is-ancestor <base-tip> HEAD` → up to date, skip to Step 5. Otherwise merge `<base-tip>` into `<current-branch>` before summarizing and publishing so the PR does not open on a stale base.

- Forwarded `<published-head>`/`<push-target>`: the merge moves HEAD past the caller's verified commit, so `pr-create` completes that publication — but only of that verified commit. Before merging, require HEAD and the destination ref's remote tip to both equal `<published-head>`; mismatch → STOP and report.
- A merge/rebase already in progress → STOP and preserve.
- `git merge --no-ff --no-edit --no-overwrite-ignore --no-autostash <base-tip>` → clean → continue. Conflicts → resolve within the branch's scope, preserving both sides' intent; a conflict needing a product decision → `git merge --abort`, STOP and report the paths. Other merge errors → STOP and report. Never `--squash`.
- After a merge, recompute `<changes>` as the three-dot diff `<remote-base>...HEAD`; empty → STOP ("Nothing to include in a PR.") before any push. Steps 5–7 use the refreshed `<changes>`.
- Forwarded evidence present → push HEAD to the `<push-target>` destination, fast-forward only (the pre-merge tip is an ancestor); rejected → STOP and report. Set `<published-head>` to the new HEAD so Step 8 verifies the synced tip.

### 5. Summarize Changes

`<change-summary>` forwarded → reuse verbatim, skip re-analysis. Otherwise derive from commits ahead of `<remote-base>`: review messages, group into 2-4 themes, summarize what and why (not how) → `<change-summary>`.

### 6. Load PR Template

Do not compose `<pr-body>` until this gate completes.

Probe all repo PR-template locations once. Keep the selected template verbatim in `<pr-template>`; set it to `none` only when the completed probe finds none. Step 7 fills it.

### 7. Generate Metadata + Prepare Ticket Reference

Generate missing `<pr-title>`, `<issue-summary>`, `<pr-body>`, and (when `auto`) `<ticket-title>`/`<ticket-body>` from `<resolved-base>`, `<ticket-mode>`, `<ticket-url>` (when `provided`), `<additional-context>`, `<pr-template>`. A caller-supplied `<pr-title>` is binding.

Generated `<pr-title>`: `<prefix>: <message>`, lowercase, under 50 chars. Prefixes: feat, fix, chore, docs, refactor, test, style; prefix = the dominant change type.

`<issue-summary>`: 1-2 sentences explaining the problem the PR addresses. For `provided`, use a forwarded `<ticket-brief-result>` only if it matches `<ticket-url>` and covers the original request and relevant requirements, or is a blocker for that lookup. Otherwise get a ticket brief (see Ticket Brief) for the missing scope. Compare those requirements with `<changes>`; disclose known undelivered outcomes and avoid claiming the whole request is resolved. No usable brief → note the gap and describe the changes without presenting an inferred customer request as fact. For `auto` or `skip`, infer from `<changes>` directly. Include only details appropriate for the PR audience. Restate the problem even when linking `<ticket-url>`.

`<ticket-mode>` = `auto`: reuse `<change-summary>` themes from actual commits/diff. Title ≤70 chars reflecting the delivered outcome; description = what and why; checklists = 2-4 functional sections + final `Validation` section (reviewer-facing: "Verify that...", "Confirm that..."). Create via git host create issue (title, body, assignee `@me`); CLI fallback: pass `<ticket-body>` inline with shell quoting that preserves its contents. No attribution lines. Issue URL → `<ticket-url>`.

Otherwise: `provided` → use it; `skip` → `SKIPPED`.

**Compose `<pr-body>` from `<pr-template>`:** ≠ `none` → template verbatim as skeleton; fill placeholders/sections (`## Ticket`, `## Description`, `## Checklist`) from `<changes>` + `<ticket-url>` + `<issue-summary>`; preserve structure, headings, and reviewer checkboxes. Do not use the Step-9 hardcoded body. `<issue-summary>` must appear in the body: merge into the template's description section, else append a `## Issue` section as the sole permitted structure change. `none` → the Step-9 default structure.

### 8. Push Branch

Any forwarded publication input means the caller intends to own publication. That handoff is incomplete without both `<published-head>` and `<push-target>` → stop and report the incomplete handoff. With both present, resolve the destination repository and full branch ref from `<push-target>` → `<pr-head>`; require `<published-head>` to match current HEAD. Verify the destination ref's current remote tip equals HEAD. Both match → skip the redundant push. Any mismatch → stop and report the publication mismatch; never substitute `origin` or another ref for the caller's verified destination.

Without forwarded publication evidence, `<pr-head>` = `<current-branch>`; push with upstream via git host push or `git push -u origin <current-branch>` (`git-hosts.md`); never force-push.

Report `Push: yes/no` (`no` if skipped or "Everything up-to-date") → `<push-status>`, `<pushed-line>`.

### 9. Create PR

Use `<pr-title>` + `<pr-body>` (already reflects `<pr-template>`). Body when `<pr-template>` = `none`:
```markdown
## Ticket
<ticket-url>

## Issue
<issue-summary>

## Description
<short-description>

## Checklist
<checklist-items>
```
- `<pr-template>` ≠ `none` → the filled template from Step 7. No attribution lines. Preserve markdown newlines (single-line strings render `\n` literally).
- `<first-publish>` ≠ `yes` → check for an existing open PR before creating; use it only when its base and head repository/ref pairs exactly match the create inputs. `<first-publish>` = `yes` → skip that lookup because the verified absent remote tip proves none existed before publication.
- No reusable PR → create via git host create PR (title, body, base, head, assignee `@me`). CLI fallback: pass `<pr-title>`, `<resolved-base>`, `<pr-head>`, assignee `@me`, and `<pr-body>` inline with shell quoting that preserves its contents.
- An already-exists response means a race; look up the PR matching those same base/head pairs through git host view PR or the spec CLI fallback (fields=`url,number`).
- URL → `<pr-url>`. Verify the rendered body through the selected PR's number or URL (fields=`body`); re-edit if needed.
- Output the PR URL, created or existing.

### 10. Link PR in Ticket(s)

Skip when `<link-mode>` = `skip`, or when `<ticket-url>` = `SKIPPED` AND `<pr-body>` references no issues.

Reuse the creation workflow's authorization for verified, in-scope tickets. A stray or ambiguous reference is not consent to post; ask only if the target or intended link remains unresolved.

Collect every unique issue reference: `<ticket-url>` (unless `SKIPPED`) + issue URLs or `#N`/`OWNER/REPO#N` in `<pr-body>` (`#N` resolves against the current repo). For each verified, in-scope reference, post `PR: <pr-url>` via the issue tracker update-ticket operation (`issue-trackers.md`); CLI fallback `gh issue comment <issue-ref> --body "PR: <pr-url>"`. Report any ticket lacking a matching tracker operation.

## Ticket Brief

Reuse current, scoped evidence; otherwise use `issue-trackers.md` to dedupe by tracker/ID, read only scoped fields, and read the latest comment page for behavior or constraints. Follow older material or other links only to settle a gap; for the target PR return decision references without fetching feedback. Return cited answers, decision status (confirmed/proposed/superseded), gaps and blockers; mark partial answers and leave tracker state unchanged. Read inline, or delegate one bounded read-only brief when it saves distracting context or the user requests it; pass the refs, scope, `<project-root>` and target PR. Worker unavailable → inline; completed lookup blocker → do not retry. Missing spec → report the gap.
