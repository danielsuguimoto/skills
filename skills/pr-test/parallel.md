# Conditional parallel execution

Read before parallelizing Step 7. Keep user-driven and dependent journeys serial.

Run agent-driven batches concurrently only when at least two batches are independent, a suitable profile is available, the harness permits dispatch, and expected time savings exceed isolation and handoff costs. Decide before execution. Keep journeys using the same actor, fixtures, or mutable state in one batch; keep their dependency order. Doubtful independence stays serial.

Independent means:

- Disjoint tenants, records, and fixtures, with non-overlapping values on globally unique fields (names, emails, slugs, sequences).
- Assertions only on owned data, never unfiltered global views, counts, or queues.
- No shared mutable writes: shipped-artifact execution, feature-flag changes, or global configuration updates.

Shared infrastructure is not a barrier: one database, server, or browser process qualifies. Doubtful independence stays serial. Parallel workers do not write shared fixtures. Remove or quarantine a failed fixture stream's partial records before other streams proceed. Use a separate browser context or profile per actor in each concurrent batch. Reuse it for compatible journeys in that batch; tabs in one context share cookies and storage.
