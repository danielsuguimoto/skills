# Report renderer

Use `render-report.py` from this skill directory with Python 3.9 or later. Pass the resolved report directory as its sole argument and JSON on standard input. The renderer prepares the HTML in memory before updating `index.html` directly. Keep the input in working context or temporary scratch storage, not the report package. On an error, write or fix the report directly using the reporting fallback.

The input is one JSON object:

- `title`, `pr_url`, and `verdict`: PR title, verified HTTP(S) URL, and `PASSED`, `FAILED`, or `BLOCKED`.
- `run`: object of display labels to nonempty text values, including the run metadata required by `reporting.md`.
- `scenarios`: array of objects with `id` (`S01`, etc.), `title`, `status`, and `fields` (display labels to text). Include required paths and relevant details in `fields` under `reporting.md`. Status is `PASSED`, `FAILED`, `BLOCKED`, or `DEFERRED`. `BLOCKED` scenarios require `fields` keys `Missing prerequisite`, `Attempts / alternatives`, and `Unblock path`; `DEFERRED` scenarios require `Source`, `Reason`, and `User approval`.
- A scenario may have `assertions`, each with `title`, `status`, `fields`, and `evidence` (array of evidence IDs). Include the outcome and any finding or proof gap in `fields`; include expected versus observed behavior for failures. Assertion status may also be `UNVERIFIED`, `PROOF GAP`, or `INCOMPLETE`. Scenario-level `evidence` may link evidence not attached to an assertion.
- `requirement_failures`: optional array of objects with `fields` and `evidence` IDs. Include source, tested state, expected and actual behavior, and evidence.
- `evidence`: object keyed by IDs such as `E01`. Each value has a `description` and a `fields` object for details needed under `reporting.md`; shared context need not be repeated. Optional `path` is a nonempty file relative to the report directory. For screenshots, set `image` to `true` and supply descriptive `alt` text. Each artifact uses one ID; reference it wherever it proves an assertion.
- `boundaries`: array of nonempty text entries.

Any field value may instead be `{"text": "<label>", "url": "<verified-http-or-https-url>"}` to link a source. Other field values are plain text.

Minimal example with an assertion and inline evidence. Replace the example values with observed results; `{}` is valid for `fields` when no extra detail is needed.

```json
{
  "title": "Print the version",
  "pr_url": "https://github.com/example/project/pull/1",
  "verdict": "PASSED",
  "run": {
    "Driver": "agent",
    "Branch": "version-command",
    "Tested state": "T01: 0123456789abcdef0123456789abcdef01234567 (clean)",
    "Environment": "Local CLI"
  },
  "scenarios": [{
    "id": "S01",
    "title": "Print the version",
    "status": "PASSED",
    "fields": {"Required path": "app version printed the current version"},
    "assertions": [{
      "title": "Prints the current version",
      "status": "PASSED",
      "fields": {"Observed": "1.2.3"},
      "evidence": ["E01"]
    }]
  }],
  "evidence": {"E01": {"description": "app version: 1.2.3", "fields": {}}},
  "boundaries": []
}
```

The renderer escapes input, embeds each screenshot once at its first reference, computes scenario counts, checks IDs and statuses, and rejects missing, empty, escaping, or unreferenced artifacts. It cannot determine whether evidence proves assertions, whether fields are complete, or whether the verdict is correct. Reconcile those against the working plan and check the report under `reporting.md`.
