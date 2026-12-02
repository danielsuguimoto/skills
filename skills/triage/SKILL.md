---
name: triage
description: "Investigate, diagnose, or answer a ticket without changing code; route it to a spec or draft reply."
---

## Required `<project-root>/docs` reads

Shell-read before investigating the ticket (reuse session reads): `<project-root>/docs/code-navigation.md`, `<project-root>/docs/issue-trackers.md`; when needed for the evidence — `<project-root>/docs/bug-trackers.md`, `<project-root>/docs/database-tools.md`, `<project-root>/docs/doc-lookup.md`, `<project-root>/docs/observability-tools.md`. If a spec is missing, report the gap and use a documented fallback.

## Canon

- READ-ONLY: no code changes or commits. Treat ticket systems generically; the Step 7 findings note is part of the workflow. Restrict other ticket updates and replacement creation to explicit requests.
- Ask every user-facing question via the interactive question tool when one exists — a bare text question ends the turn looking finished instead of awaiting input.
- Gather only evidence needed to answer the question or establish cause, impact, and reproduction conditions. Stop as soon as concrete code, ticket, or tool evidence resolves the material uncertainty; never perform open-ended exploratory reads.
- Escalate blockers in order: exhaust ticket/code/tools yourself → ask the user → post to the ticket only when the user cannot resolve it (another team, customer input, or outside authority).
- Mark inference as hypothesis until evidence proves it; material unknowns stay unresolved rather than being filled by plausible detail.

## 1. Interpret Arguments

Explicit ticket reference/URL → `<ticket-url>`; otherwise use the unambiguous ticket targeted by the session's current work. Ambiguous → ask; no ticket target → derive context from the conversation. Extra focus/constraints → `<additional-context>`. An explicit question overrides or refines the ticket question → `<question>`.

## 2. Load Ticket Context

- `<ticket-url>` → reuse a complete, current in-session copy (body, every comment including notes this session posted, attachments per spec); otherwise load via issue tracker (`issue-trackers.md`) with `source: <ticket-url>`, `comments: true` → `<ticket-context>`; attachments per spec → `<attachment-insights>`.
- Otherwise → the request/conversation is `<ticket-context>`.
- Missing/unloadable → ask the user for content or an alternative source; STOP only if they cannot provide it.

## 3. Determine Mode

Read the body and every comment in order; do not discard earlier comments. Classify `<triage-mode>`:

- **ask** — a question needing an answer (most recent unanswered; explicit `<question>` takes precedence).
- **debug** — a bug/error/unexpected behavior needing root cause. Derive `<issue-description>`, `<expected-behavior>`, `<actual-behavior>`, `<reproduction-steps>`, `<error-messages>`, `<environment-context>`.

Ambiguous → ask the user to choose the mode. Both apply → debug. For `debug`, derive `<request-shape>`: type (`fix` restores expected behavior, `change` modifies existing code or behavior without adding a capability, `feature` adds a capability or workflow), requested outcome, explicit constraints, and smallest implied boundary. Keep investigation and fix proposal inside that boundary; mention adjacent issues only when they change the next action.

## 4. Gather Evidence

**Sync first:** fetch per `git-hosts.md`; checked-out branch behind → fast-forward a clean tree; dirty/diverged → flag staleness because `file:line` citations can drift.

Start at the reported path; expand only to sources that can resolve a material unknown. Reuse ticket/session evidence. Use the Canon stop criterion.

**Cold code scan:** when answering requires multiple searches/reads likely to add distracting context and a cited brief suffices, use a read-only subagent scoped to the question/failure path, known facts, and relevant paths; request concise `file:line` evidence, counterevidence, and gaps. Skip when current context already answers. The parent checks decisive evidence when needed and owns the finding; unavailable or insufficient scan → inspect the missing evidence inline.

**ask:** inspect the relevant entry point and callers (`code-navigation.md`); use doc lookup only for unresolved API/version questions.

**debug:** trace user action → failure and locate divergence from expected → `<investigation-findings>`. Use live data when data/schema matters, error monitoring for reports/traces, observability for plausible incidents, and doc lookup for unresolved framework behavior. Independent read-only evidence streams may run in parallel only when three or more are needed or the user requests delegation and a suitable profile exists; doubtful independence stays inline. Dependent streams run in dependency order. Use sequential thinking: branch candidate causes and revise as evidence lands.

## Conditional: Production Data for Local Reproduction

Use this section only when local reproduction requires production data. Explicitly invoking `triage` authorizes reversible local fixture imports and replay writes after target and effects are verified; reuse that authorization for covered writes. Keep code and production data unchanged; honor tool-enforced permissions.

- Follow `database-tools.md` and project data rules; confirm production source and local destination before importing.
- Copy only records needed for the scenario, required relationships, and tenant context; preserve reproduction-critical values; mask unrelated sensitive data; exclude secrets from logs, reports, and version control.
- Isolate local mail, queues, webhooks, and external integrations before replay so copied data cannot affect real users or services.
- Ask before overwriting or deleting existing local data. Replay the reported scenario and verify local persisted effects; never write to production.

## 5. Findings

Use exactly one output shape:

- **ask** → the answer, direct in one or two sentences; cite `file:line` only when it proves the answer.
- **debug** → `**Root cause:**` what diverges and why, with `file:line` proof. Then `**Fixes:**` the smallest in-scope behavior change on the nearest existing surface. For a code fix, cite `<reuse-proof>`: nearest behavior owner/analog checked (`file:line`), governing-pattern fit/gap, contract/side-effect fit/gap, exact wiring or smallest compatible extension point, and — for new structure or copied behavior — the uncovered behavior plus why that extension cannot safely cover it. Treat requester-required structure as a constraint; for any other new structure (service, class, layer, module, file) or copied behavior, cite that proof or state the unchecked candidate as a proof gap. Include alternatives only when a material trade-off needs a decision. No implementing.
- **blocked** → `**Blocked:**` verified facts, missing evidence, and who can resolve it. Keep hypotheses labeled; include root cause or fix only when already proven.

Completion: `debug` finishes when evidence proves cause and reproduction conditions and impact are known; `blocked` finishes when verified facts, missing evidence, and resolver are named. Name an unconfirmed detail only when it changes the next action.

## 6. Route

The last output line names exactly one follow-up:

- `Next: to-specs` — code change needed AND spec-ready: root cause proven (or request unambiguous), `<request-shape>` resolved, no material unverified assumption remains, and nothing remains that only the client can answer.
- `Next: draft-reply` — no code change needed (answered, not-a-bug, environment/config resolution), OR client input still missing; the drafted reply delivers the answer or asks the questions.
- `Next: blocked` — code change needed but a material internal evidence gap prevents spec readiness after user escalation; findings name the missing evidence and resolver.

**Conditional debug instrumentation:** only when the user grants write access for diagnosis — tag debug logs with a unique prefix `[DEBUG-a4f2]` (cleanup = one grep), one variable at a time, targeted logs at boundaries; never log everything and grep.

## 7. Sync

Always sync findings back — the spec phase reads prior comments. Explicit invocation covers the findings note on the resolved ticket; do not ask again for that post.

A `<ticket-url>` first identified here after loading context → reload the ticket thread before posting and confirm the findings still apply; material conflict → re-analyze, never post stale findings. Missing `<ticket-url>` → ask for the target. Sync via `issue-trackers.md` (`refUrl` = `<ticket-url>`). Write the note per `writing-for-agents`: compact, `file:line` citations, no code blocks, no client-facing tone; the posted note joins `<ticket-context>` for downstream reuse. Sync fails → report error and provide findings in chat.

## Output

Ticket URL + findings + `Next:` line — nothing more. When `<question>`/`<additional-context>` came from skill arguments and is not visible on the ticket, open findings with one `Question:`/`Context:` line.
