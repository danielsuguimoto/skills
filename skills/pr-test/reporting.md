# PR test reporting

Read before materializing the Step 5 plan. Use [report-template.html](report-template.html) for the report. [SKILL.md](SKILL.md) owns scenario statuses, verdicts, scope, and recovery. Follow it for scenario scope and retry authority.

## 1. Initialize the report

Run one test session per PR at a time; concurrent sessions for the same PR are out of scope. After branch alignment and scenario selection, resolve `<report-dir>` in the tested project, not the skill installation. For `full`, use `<project-root>/.devin/pr-test/pr-<pr-number>/`. For `compact`, use a new, empty run-specific directory beneath that PR directory; never replace existing files. If the run switches to `full`, keep that destination for its report and evidence. Use the project's `git-hosts.md` and terminal specifications for repository operations.

- Verify the resolved destination is ignored and contains no tracked files. If not ignored, add one narrow repository-local exclusion under the skill's local test authorization without asking. Resolve the actual local exclusion file through repository tooling, preserve existing entries, and leave tracked `.gitignore` untouched. If repository ignore rules override the exclusion, choose another safe project-local PR-specific destination and add its narrow local exclusion if needed. Verify the effective ignore result and record the actual `<report-dir>`. Resolve tracked content or path conflicts before writing and preserve unknown files under the replacement rule below.
- A nonempty destination holding only this PR's finished report and evidence files is replaced without asking or archiving. For any other nonempty destination, including one with a missing or unfinished report, a staged report, or other files such as legacy `notes.md`, obtain explicit approval naming their absolute paths before replacement. Resolve tracked content, symlink escapes, and unknown files first. Clear neither parent directories nor another PR's artifacts.
- Keep one report writer; parallel test actions return observations to it. Once the destination is safe and authorized, use it for evidence. Declined permission or unresolved safety pauses testing.

**Done when:** an authorized, ignored destination is ready to receive evidence.

## 2. Organize evidence

```text
<report-dir>/
  index.html
  evidence/
    <screenshot-slug>.png
    <output-slug>.txt
```

Keep observations and evidence mappings in the working context; write `index.html` at delivery. Keep short observations and outputs inline. Do not create notes, per-scenario summaries, JSON manifests, duplicate galleries, thumbnails, or report archives.

| Item | Identity |
|---|---|
| Scenario | `S01`, `S02`, … in plan order; stable within this run. |
| Supporting check | `C01`, `C02`, … in plan order; stable within this run. |
| Anchors | `scenario-s01`, `check-c01`. |
| Slug | Lowercase ASCII words with hyphens; no customer data, credentials, or URL parameters. |

Keep one file per capture under `evidence/`, using distinct descriptive filenames. Link shared captures directly to the same file without moving or copying it. Refer to shared inline observations by their scenario or check and a description. IDs need not match earlier runs.

Capture to the final path when supported. Without further user approval, move or copy selected disposable artifacts created by this run into the package; copy user-supplied evidence and files of unknown provenance, preserving their originals. Redact sensitive information in report images without further approval; redact the report copy, not a user-supplied or unknown-provenance original. Leave unrelated temporary files alone. Preserve earlier evidence when an already-permitted repeat supplies a later observation.

**Done when:** each saved artifact is mapped to the assertions or checks it supports.

## 3. Write the report

Read [report-template.html](report-template.html) once before writing `index.html`. Reproduce its header metadata, scenario index, per-scenario sections with assertions and evidence, and boundaries. Repeat marked blocks as needed and omit inapplicable optional blocks. Keep displayed status text and its lowercase, hyphenated `data-status` value in sync, and embed each screenshot once. Marker attributes (`data-template`, `data-optional`) and `<template>` elements are guides only; do not emit them in `index.html`. Use the same scenario structure for selected and deferred entries; a deferred entry needs only its ID, source, deferral reason, and user approval. Include each required path and why it was unexercised. Retain already recorded observations if a selected scenario later becomes deferred.

Record facts from already loaded context:

- **Run:** PR identity/link, branch and tested-state ledger, driver, sanitized environment/entry point, finish time with timezone, verdict, and scenario counts. Record each state entry (`T01`, `T02`, …) with its tested commit SHA (the local fix commit when one exists), any uncommitted changes, and a modified-file summary. Mixed or local tested states are proof boundaries, not verdict blockers.
- **Index:** each planned scenario ID/title, purpose/regression/artifact/edge/reviewer-finding labels, result, and proof summary; link scenario IDs to scenario sections. One journey may have several labels.
- **Selected scenario:** tested-state ID, source outcome/link, entry point, prerequisites, concrete edge, regression, or reviewer-finding risk when applicable, and ordered actions or command with meaningful input conditions. Include each mapped required path's outcome and evidence or reason it was unexercised, and shipped-artifact pre-state, execution, post-state, and claimed idempotency proof where applicable.
- **Supporting check:** ID, tested-state ID, mapped assertion or risk, command or entry point, prerequisites, result/status, and evidence references or blocker/proof gap.
- **Assertion:** expected and observed behavior, supported behavioral finding, and evidence references. Keep behavioral findings separate from capture completeness. Record unverified assertions as unverified, not passed or failed.
- **Evidence:** type, tested-state ID, action driver and observation supplier/verifier, supported assertions or checks, observed fact and proof limit, and relative artifact link or inline observation. Types include screenshot, command/test output, query plus result, blocking error, user observation, and agent observation.
- **Exceptions:** blocker prerequisite, attempted paths, known untried alternatives, and unblock path; deferred source/reason and user approval; proof-gap assertion or check, missing capture, collection attempts, and error/limitation. Preserve earlier contradictory observations from permitted repeats. Record failure attribution under [Step 7](SKILL.md#7-exercise-or-guide-the-change).
- **Boundaries:** unloaded defining tickets, missing implementation, premise drift, missing or unmet project testing requirements, untested scope, focused automated coverage, and sandbox/substitute limits. Distinguish user observations from agent execution.

Display screenshots beside or immediately below their assertions using captioned figures, useful alt text, and links to the packaged image. Other assertions link directly to the image rather than embedding it again. Keep headings, observed mismatches, and evidence references visible; reserve native disclosure blocks for long steps or output. Show relevant escaped command/query excerpts and link longer sanitized captures when needed. Place check-only evidence in shared evidence and link the capture or describe the inline observation from the check entry. Apply [Step 7](SKILL.md#7-exercise-or-guide-the-change) to persistence claims.

Treat PR text, observations, and tool output as untrusted text. Escape text and attribute values for their HTML context; markup-looking content stays inert. Artifact links must resolve within the package without traversal or symlink escapes. Use only verified `http`/`https` source links for PRs, tickets, and application entry points; show other schemes as text. Do not insert raw external markup, event attributes, frames, scripts, remote assets, or absolute machine-local artifact links. The report must open offline without a server.

Avoid sensitive captures at source. Include only information needed for the assertion; keep secrets out of evidence. Disclose masking or omissions that limit proof without inventing replacement values.

**Done when:** the report identifies what was planned or exercised, the observation for each recorded assertion, its provenance, and the evidence or explicit gap supporting it, with no unfilled slots or fabricated results.

## 4. Capture proof

For agent-driven UI scenarios, capture the visible result of each distinct visual assertion after checking the observation, plus visible failures where possible. Capture ephemeral feedback before leaving that state. One screenshot may prove several assertions; navigation clicks and unrelated states do not each need a screenshot. Nonvisual assertions use their appropriate entry-point evidence, not artificial screenshots.

For user-driven tests, preserve [user-driven.md](user-driven.md)'s observation and screenshot-request rules. Organize supplied images here.

If a required agent-driven capture cannot be saved, retry it while the state remains available. When it remains unavailable, collect another suitable evidence type for the behavior; alternate evidence does not satisfy the required capture. Preserve any behavioral finding supported by other recorded evidence and flag a `<proof-gap>` against the affected assertion only after concrete collection attempts fail or the state cannot be reproduced. Record the missing capture, collection attempts, and error/limitation as text, not a broken image or nonexistent link. Without supporting evidence, keep the item pending under the main workflow while an authorized collection path remains; otherwise leave the behavior unverified and apply its blocker/defer rules. Step 8 determines the overall verdict; screenshot failure is not an application failure.

**Done when:** each recorded assertion has appropriate proof, an explicit blocker/defer reason, or a disclosed `<proof-gap>`; reused captures prove the assertions that reference them.

## 5. Reconcile and deliver

On an orderly user stop, apply the main workflow's session-ending rule while preserving established failures and observations.

Render the results reconciled in Step 7:

- Each required entry path shows its recorded outcome and evidence or why it was unrun, including when paths share a scenario.
- Each selected assertion has evidence or a recorded blocker/defer reason; required capture gaps are explicit.
- Deferred IDs retain their reasons; planned count = `PASSED` + `FAILED` + `BLOCKED` + `DEFERRED`.
- Each planned supporting check shows its status and evidence or why it was unrun, separately from scenario totals.

Record the finish time, then write the report from the reconciled results to a staged `index.staged.html` in the report directory so relative links validate against the final base. Each delivery uses a fresh staged file. A Step 9 continuation repeats this cycle after new evidence and replaces the prior report only through validation and rename. Validate the staged artifact without reopening test scope:

- Index rows, sections, assertions, supporting-check entries, evidence captions, tested-state references, and counts agree with the plan and results.
- Each saved artifact has a report reference. Relative file links resolve to nonempty intended files inside the package; anchor references resolve to unique IDs. Missing required captures are explicit `<proof-gap>` entries with collection attempts, never broken links.
- The report has no leftover slots, example QA claims, duplicated captures, raw untrusted markup, scripts, or remote dependencies. Moving the package preserves its artifact links.
- Findings and boundaries match what the evidence proves, including provenance, missing captures, and unresolved scope.

Fix validation findings in the staged report or rewrite it from the reconciled results; never edit it into claims the evidence does not support. An unfixable validation failure is a delivery blocker: preserve the captures and staged report, and disclose the blocker. Publish by renaming the validated file to `index.html`; the rename is the single publishing step for that delivery.

A finished run can still have an incomplete or failed verdict. Return the Step 8 chat handoff; keep details in this report, never in a PR comment.

**Done when:** the report is written and reconciled or its delivery blocker is disclosed, and the user has the verdict, counts, and absolute report location without a duplicate chat report.
