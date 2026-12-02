# Agent Guidelines

Skills repository: `skills/<name>/SKILL.md` manifests plus the `README.md` skill index. Consumers are AI agents; skill prose is the product. `docs/` and `.devin/` are gitignored local state. No build or test suite; verify by reading.

## Conventions

- Write concise, direct, token-efficient agent-facing instructions using full sentences and active voice. Cut filler, rhetorical framing, unnecessary adverbs, and em dashes. Preserve exact technical terms, examples, safety qualifiers, and meaning.
- A skill's frontmatter `description` names every distinct invocation case without redundant synonyms or workflow details.
- Keep each step and rule in one place within a skill. Prune duplication, stale content, and no-ops; disclose conditional material without hiding required steps or safety rules.
- Scale investigation, planning, reporting, reads, tool calls, questions, and validation to the request. Use existing evidence and stop when it suffices; preserve correctness, traceability, and required approvals.
- Respect explicit scope. Do not add work, mutate repositories or external state, or demand approval for excluded work unless the request requires it.
- `<angle-bracket>` placeholders for variables; `path:line` for file references.
- Tool names and CLIs live in `docs/` specs; skill bodies name spec files, not tools. The canonical spec list is the Generate table in `skills/setup-skills/SKILL.md`.
- Skills are self-contained; standalone installs ship only the skill's own directory. Restate shared rules locally instead of referencing another skill.
- Added, renamed, or removed skills update the `README.md` table.

## Git

- Commits: `<prefix>: <message>`, lowercase, under 50 chars. Prefixes: feat, fix, chore, docs, refactor, test, style.

## Pointers

- PR review checks: `REVIEW.md`.
- Auto-approval contract: `APPROVAL_POLICY.md`.
