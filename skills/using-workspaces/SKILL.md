---
name: using-workspaces
description: "Detect or create an isolated workspace for branch work, parallel tasks, or implementation plans."
---

## Required `<project-root>/docs` reads

Shell-read `<project-root>/docs/workspace-isolation.md` before creating a workspace. It may be gitignored; if missing, follow Step 1c, note the gap, and do not invent.

Ensure work happens in an isolated workspace: configured mechanism → harness capability → spec fallback. Never fight the harness.

When the caller passes `<setup-mode>` = `create-only`, detect or create and verify isolation, then return the absolute path and branch state before Step 2. If isolation fails, stop; do not fall back to in-place setup. The caller resumes at Step 2 inside the verified workspace after its checkout and approval gates pass.

A caller may forward `<workspace-name>` and `<consent>` = `implied` with the resolved base.

Use the interactive question tool for user-facing questions when available.

## Step 0: Detect Existing Isolation

Check whether you're already isolated before creating anything:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
```

`GIT_DIR != GIT_COMMON` → a linked workspace unless it's a submodule. Verify:

```bash
# A path here means submodule, not a managed workspace; treat as a normal repo
git rev-parse --show-superproject-working-tree 2>/dev/null
```

VCS checks don't rule out tool-managed isolation: snapshot/copy mechanisms produce plain repos where `GIT_DIR == GIT_COMMON`. Also run the configured mechanism's *detect* operation from `workspace-isolation.md` (marker file, `ancestors`/`list` command, or harness API).

Already isolated → report path and branch state; `<setup-mode>` = `create-only` → return now, otherwise Step 2. A detached HEAD is a valid externally-managed workspace; a branch is needed only at ship time (`new-branch`/`ship-changes`).

A caller-forwarded `<consent>` = `implied`, an explicit workspace request, or an applicable preference for isolation supplies consent. Follow the explicit request over a standing preference. If the user chose to work in place, skip to Step 2; under `create-only`, stop instead. Otherwise ask for consent only if it is missing; declined means work in place and skip to Step 2, or stop under `create-only`.

## Step 1: Create Isolated Workspace

Resolve the base first: a base forwarded by the caller (e.g. `new-workspace` synced already) → use it; otherwise fetch per `git-hosts.md` and use `origin/<default>`. Pass the base to the mechanism wherever it accepts one. With no `<workspace-name>` forwarded, derive one: a concise kebab-case slug naming the work, sourced from the task, ticket, PR, branch, or session context. Pass `<workspace-name>` to mechanisms that accept a name and use it for fallback directory naming; ask the user for a name only when nothing descriptive exists and the mechanism will use one; when the mechanism cannot honor it, report the actual name. A mechanism fixed to the current checkout may snapshot a stale or feature branch; align it after creation.

Under `create-only`, a mechanism whose create operation requires running project setup → stop and report; creation alone must produce a verifiable isolated workspace. This applies to every variant below.

### 1a. Configured mechanism (preferred)

Follow the mechanism in `workspace-isolation.md` and its detect/create/list/remove semantics; never guess commands.

### 1b. Harness-provided capability

Spec names no mechanism but the harness provides one (dedicated tool/command/flag) → use it. Harness capabilities own placement, branching, and cleanup; bypassing them creates phantom state the harness can't see.

### 1c. Documented fallback

Only when neither applies, use the fallback in the spec's Tool Details. Around whichever mechanism runs:

- **Directory**: explicit user-declared location wins; else the spec's documented location; else a project-local hidden directory. Project-local → verify ignored first (`git check-ignore -q <dir>`); not ignored → ask for an ignored location or permission to update `.gitignore`. Never commit as workspace setup.
- **Sandbox**: permission error on creation → tell the user the sandbox blocked it; work in place and run setup there. Under `create-only`, stop instead.

Spec documents no fallback either → ask which mechanism to use; offer to write it into `workspace-isolation.md`.

After creation, verify the workspace `HEAD` points at the resolved base commit via git host operations (`git-hosts.md`). On mismatch, if the worktree and index are clean and the old `HEAD` remains reachable from a ref or the resolved base, switch the new workspace to detached `HEAD` at the resolved base; verify again. Preserve existing refs and commits. A detached `HEAD` satisfies readiness; never switch to `master`/`main` or drop a mechanism-installed worktree link to get a checkout (a shared-git worktree may be unable to take one). If alignment fails or would lose local work, report the blocker and stop. Never return an unverified workspace. Create a task branch only at ship time (`new-branch`/`ship-changes`).

## Step 2: Project Setup

Run only setup needed for the requested work. Copy/snapshot mechanisms may omit dependencies, and the final checkout may differ from the revision they were installed for. When the requested work needs dependencies, refresh them against the final checkout:

- The isolation spec states the create mechanism copies dependencies wholesale (e.g. `--copy-all`) → treat the copy as installed only when the dependency directories exist in the workspace and the final checkout matches the copied state; run refresh commands when dependencies are absent, manifests or lockfiles differ, or a later checkout (e.g. a PR head) changed the tree.
- `<project-root>/docs/dependencies.md` contains runnable refresh commands → run them in the workspace; a source-checkout copy retained in context counts only when it matches the final checkout's manifests and lockfiles — a contradiction (e.g. a package-manager switch) means treat it as missing.
- Missing or still an unfilled stub → infer from lockfiles and manifests (`package-lock.json` → `npm ci`, `composer.lock` → `composer install`, `Gemfile.lock` → `bundle install`, `requirements.txt`/`uv.lock`/`poetry.lock` → the matching install command) or the project's own setup docs.
- Spec missing is normal, not an error; note the gap only when the project clearly needs one.

Report `Workspace ready at <full-path>`.
