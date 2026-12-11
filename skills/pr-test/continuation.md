# Continuation after failed or blocked results

Read when Step 9 continues a run. [SKILL.md](SKILL.md) owns the unblock/fix/leave decision and immediate notification; this file owns recovery, checkout, tested-state, and rerun mechanics.

## Restore the intended checkout

Before editing or rerunning, verify the intended tested checkout or the user-selected fixed checkout. Re-enter it if the prior branch was restored. For a preserved stash, verify the recorded modified files. If absent, apply `<preserved-fix-state>` without dropping it unless the user selected a different checkout. Stop and ask if checkout or edits cannot be restored without disturbing user changes.

At handoff, if `<previous-branch>` is the tested branch, leave fix changes in place. If it differs and uncommitted fix changes exist, ask whether to stash them or keep the tested checkout before switching; when stashed, record the stable stash SHA and modified-file summary as `<preserved-fix-state>`. If fix commits exist on a detached checkout, ask whether to keep it or preserve them on a clearly named local branch. Never discard user-directed fix changes. Before switching, refresh `<tested-checkout>` and report where preserved fix changes live.

## Record tested state

When tested code changes, record the next state ID (`T02`, `T03`, ...) with the actual tested commit SHA (including a locally committed fix), uncommitted changes, and modified files. Set `<tested-state>` to that ID; retain it when tested code is unchanged. A local working tree is valid without commit, push, or PR-head update. When a fix already retested as uncommitted changes is committed without content changes, record the new commit SHA as the tested state without rerunning; when the commit adds untested content, record it and retest the affected scenarios below.

## Recover and preserve evidence

When a blocked dependency clears, verify it, prepare under Step 6, and execute the affected work under Step 7. Preserve original failure evidence and replace a current failure only with fresh passing evidence. If no safe fix can be identified or a fix or rerun requires unavailable access, a human decision, or safety approval, notify the user with the dependency and request help; preserve the failure and continue independent work. Retry a failed fix while a concrete authorized repair remains; do not repeat an unchanged attempt. If the user ends the session, preserve observed results under the deferral gate.

## Rerun and report

When Step 9 handles a failure during Step 5 before the test plan and authorized report destination are complete, queue journey verification for Steps 6 and 7 after those Step 5 gates finish.

Reassess affected `<requirement-failure>` entries against the new tested state. If a code-proven failure may be fixed, plan and exercise its required journey under Step 7. Group affected paths by the behavior or dependency the fix changed. Restore minimum prerequisites under Step 6, then rerun each affected journey end to end under Step 7, including failed required paths. Reuse compatible setup and actor contexts through the batch; keep distinct actor or session conditions separate when the assertions require them. Tag fresh evidence with the tested-state ID. Keep earlier results and IDs for independent items; clear no result without fresh execution.

Apply the database restoration rule for already-applied artifacts before handoff. Regenerate the report under [reporting.md](reporting.md) with fresh results and evidence, even if the verdict stands. Check destination safety. On delivery failure, preserve fresh evidence and disclose the blocker. Report verdict, counts, remaining failures or blockers, and absolute report location.
