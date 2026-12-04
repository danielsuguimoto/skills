# Conditional parallel execution

Read before parallelizing Step 7. Parallel execution is the default for agent-driven independent scenarios; serial execution remains the default for user-driven runs and doubtful independence.

Parallel execution is agent-driven only and requires a suitable subagent profile. Decide before running any scenario. Use it whenever at least two selected scenarios are independent and the harness's delegation gates permit dispatch; keep serial for dependencies, shared mutable writes, doubtful independence, or when those gates do not permit fan-out.

Independent means:

- Disjoint tenants, records, and fixtures, with non-overlapping values on globally unique fields (names, emails, slugs, sequences).
- Assertions only on owned data, never unfiltered global views, counts, or queues.
- No shared mutable writes: shipped-artifact execution, feature-flag changes, or global configuration updates.

Shared infrastructure is not a barrier: one database, server, or browser process qualifies. Doubtful independence stays serial. Parallel workers do not write shared fixtures. Remove or quarantine a failed fixture stream's partial records before other streams proceed. Each parallel browser scenario uses a separate context or profile for its dedicated actor because tabs in one context share cookies and storage.
