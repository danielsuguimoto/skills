# Report renderer

Use `render-report.py` from this skill directory with Python 3.9 or later. Pass the resolved report directory as its sole argument and JSON on standard input. The renderer prepares the HTML in memory before updating `index.html` directly. Keep the input in working context or temporary scratch storage, not the report package. On an error, write or fix the report directly using the reporting fallback.

The input is one JSON object:

- `title`, `pr_url`, and `verdict`: PR title, verified HTTP(S) URL, and `PASSED`, `FAILED`, or `INCOMPLETE`.
- `run`: object of display labels to nonempty text values, including the run metadata required by `reporting.md`.
- `scenarios`: array of objects with `id` (`S01`, etc.), `title`, `labels` (nonempty array), `status`, `proof`, and `fields` (display labels to text). Include required paths, actions, preconditions, tested state, risks, artifact effects, and blocker or deferral details in `fields` as applicable. Status is `PASSED`, `FAILED`, `BLOCKED`, or `DEFERRED`.
- A scenario may have `assertions`, each with `title`, `status`, `fields`, and `evidence` (array of evidence IDs). Include expected, observed, finding, and any proof gap in `fields`. Assertion status may also be `UNVERIFIED`, `PROOF GAP`, or `INCOMPLETE`. Scenario-level `evidence` may link evidence not attached to an assertion.
- `checks`: optional array of objects with `id` (`C01`, etc.), `status`, `fields`, and `evidence` IDs. Include the supporting check's required details in `fields`.
- `requirement_failures`: optional array of objects with `fields` and `evidence` IDs. Include source, tested state, expected and actual behavior, and decisive evidence.
- `evidence`: object keyed by IDs such as `E01`. Each value has `description` and `fields` containing type, observed fact and proof limit, driver, observation supplier/verifier, tested state, and supported assertions or checks. Optional `path` is a nonempty file relative to the report directory. For screenshots, set `image` to `true` and supply descriptive `alt` text. Each artifact uses one ID; reference it wherever it proves an assertion or check.
- `boundaries`: array of nonempty text entries.

Any field value may instead be `{"text": "<label>", "url": "<verified-http-or-https-url>"}` to link a source. Other field values are plain text.

The renderer escapes input, embeds each screenshot once at its first reference, computes scenario counts, checks IDs and statuses, and rejects missing, empty, escaping, or unreferenced artifacts. It cannot determine whether evidence proves assertions, whether fields are complete, or whether the verdict is correct. Reconcile those against the working plan and check the report under `reporting.md`.
