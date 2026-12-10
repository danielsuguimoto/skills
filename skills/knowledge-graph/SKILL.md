---
name: knowledge-graph
description: "Build, update, cluster, add sources to, or watch a persistent knowledge graph; query it, trace paths, explain nodes, answer architecture questions, generate wikis/reports, or manage hooks and always-on context."
---

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Shell-read `<project-root>/docs/knowledge-graphs.md` before a graph operation. If missing, note the gap; do not invent tool interfaces.

## Route

- `--help` or `-h` alone: read the Usage table in [build.md](build.md), print it, and stop.
- `query`, `path`, or `explain`: apply the interpreter guard, then follow [queries.md](queries.md).
- Architecture question with an existing graph: apply the interpreter guard, then query it via [queries.md](queries.md). Do not build a graph unless requested.
- `--update`, `--cluster-only`, or `add`: apply the interpreter guard, then follow the matching section in [build.md](build.md).
- `--watch`, git commit hook, or always-on context: if `graphify-out/.graphify_python` is missing, run Step 1 in [build.md](build.md), then verify the recorded interpreter can import graphify; failure → stop and report. Follow [flags.md](references/flags.md).
- Otherwise, follow the build steps in [build.md](build.md). Use `.` when no path is given.

Before a guarded subcommand, check `graphify-out/.graphify_python`; if missing, re-resolve the interpreter using the interpreter guard in [scripts.md](references/scripts.md).
