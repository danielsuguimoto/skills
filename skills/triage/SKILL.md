---
name: triage
description: "Investigate, diagnose, or answer a ticket without changing code; route it to a spec or draft reply."
---

## Required `<project-root>/docs` reads

Shell-read before investigating the ticket (reuse session reads): `<project-root>/docs/code-navigation.md`, `<project-root>/docs/issue-trackers.md`; when needed for the evidence, read `<project-root>/docs/git-hosts.md`, `<project-root>/docs/bug-trackers.md`, `<project-root>/docs/database-tools.md`, `<project-root>/docs/doc-lookup.md`, or `<project-root>/docs/observability-tools.md`. If a spec is missing, report the gap and use a documented fallback.

## Canon

- READ-ONLY: no code changes or commits. Treat ticket systems generically; the Step 7 findings note is part of the workflow. Restrict other ticket updates and replacement creation to explicit requests.
- Use the interactive question tool for user-facing questions when available.
- Investigate only the requested question or behavior. Before each search, read, query, or delegated scan, identify the unresolved request-specific question and how that evidence can answer it; otherwise skip it. Stop investigating that ask as soon as its answer or root cause and necessary fix boundary are established.
- Escalate blockers in order: exhaust relevant ticket/code/tools yourself → ask the user → post to the ticket only when the user cannot resolve it (another team, customer input, or outside authority).
- Mark inference as hypothesis until evidence proves it; material unknowns stay unresolved rather than being filled by plausible detail.

## 1. Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Explicit ticket reference/URL → `<ticket-url>`; otherwise use the unambiguous ticket targeted by the session's current work. Ambiguous → ask; no ticket target → derive context from the conversation. Extra focus/constraints → `<additional-context>`. An explicit question overrides or refines the ticket question → `<question>`.

## 2. Load Ticket Context

- `<ticket-url>` → reuse a current in-session copy of the body and every comment including notes this session posted; otherwise load via issue tracker (`issue-trackers.md`) with `source: <ticket-url>`, `comments: true` → `<ticket-context>`. Read attachments and linked sources needed to identify the original ask, constraints, or evidence; do not recursively explore incidental references → `<attachment-insights>`.
- Otherwise → the request/conversation is `<ticket-context>`.
- Missing/unloadable → ask the user for content or an alternative source; STOP only if they cannot provide it.

## 3. Determine Mode

Read the body and every comment in order; do not discard earlier comments. Anchor each distinct requester ask to its source message and classify it separately; an internal diagnosis or proposed fix is evidence, not a new requester ask. Classify `<triage-mode>` per ask:

- **ask:** a question needing an answer (most recent unanswered; explicit `<question>` takes precedence).
- **debug:** a reported malfunction or requested change needing investigation. Derive applicable `<issue-description>`, `<expected-behavior>`, `<actual-behavior>`, `<reproduction-steps>`, `<error-messages>`, `<environment-context>`.

An explicit user direction can refine the source ask. Ambiguous → ask the user to choose the mode. A question stays `ask` even when its answer reveals a defect, unless the user directs a change; a separate reported malfunction or requested change is `debug`. For each `debug` ask, derive `<request-shape>` from that ask and any user direction: type (`fix` restores expected behavior, `change` modifies existing code or behavior without adding a capability, `feature` adds a capability or workflow), requested outcome, explicit constraints, and smallest implied boundary. Keep investigation and fix proposal inside that boundary; mention adjacent issues only when they change the next action.

## 4. Gather Evidence

Use the ticket and existing session evidence first. If they answer the ask, skip code, database, logs, and external research. When code freshness matters, fetch the relevant revision per `git-hosts.md` and gather freshness-sensitive evidence from it. If the checkout is behind or diverged, inspect the fetched revision directly without changing the checkout; cite its commit and `file:line`. Report a freshness gap only if the relevant revision or evidence remains unavailable.

Start at the reported entry point or the smallest known owner. Follow only the path needed to answer the ask or establish the reported failure and its fix boundary. Widen to a caller, dependency, tenant, platform, or data source only when a specific unresolved question requires it; stop that branch when answered. A shared module, possible edge case, adjacent defect, or chance to improve architecture is not a reason to widen. Do not survey the codebase, audit all callers, or investigate unrelated workflows.

Delegation follows the same boundary and stop condition: name the unresolved question, relevant path, and needed evidence. A delegated scan cannot expand the investigation or run a general audit.

**ask:** answer from existing evidence when sufficient; otherwise inspect only the entry point and any caller needed to answer (`code-navigation.md`). A defect discovered while answering is evidence, not a mandate to investigate or redesign adjacent behavior.

**debug:** trace the reported action → failure and locate the divergence from the request's expected behavior → `<investigation-findings>`. Current code establishes actual behavior, not the requested outcome; retain each in-scope customer symptom even when the code behaves differently. Inspect live data, logs, or docs only when a specific unanswered question about the reported behavior requires them. Reproduce or assess impact only as far as needed to distinguish the cause and fix. Investigate necessary security and side effects of the proposed change, not pre-existing adjacent issues. Use sequential thinking when competing causes remain.

The first cause found is usually a consequence, not the root cause. For each `debug` malfunction, after establishing a cause ask why it occurs and trace that hop upstream: repeat until the cause is the earliest point whose correction prevents the reported failure — fixing it removes the failure without requiring the causes below it to change. That earliest cause is the root cause; report it. Proving a hop does not end the trace: check whether its cause has another relevant upstream cause, and continue until the last proven cause has none. Stop descending only when evidence establishes the root cause, when the next hop needs evidence you cannot reach (name it unresolved), or when the remaining cause is environmental or external rather than a defect.

## Conditional: Production Data for Local Reproduction

Use this section only when local reproduction requires production data. Explicitly invoking `triage` authorizes reversible local fixture imports and replay writes after target and effects are verified; reuse that authorization for covered writes. Keep code and production data unchanged; honor tool-enforced permissions.

- Follow `database-tools.md` and project data rules; confirm production source and local destination before importing.
- Copy only records needed for the scenario, required relationships, and tenant context; preserve reproduction-critical values; mask unrelated sensitive data; exclude secrets from logs, reports, and version control.
- Isolate local mail, queues, webhooks, and external integrations before replay so copied data cannot affect real users or services.
- Ask before overwriting or deleting existing local data. Replay the reported scenario and verify local persisted effects; never write to production.

## 5. Findings

Use one output shape per ask:

- **ask** → the answer, direct in one or two sentences; cite `file:line` only when it proves the answer.
- **debug** → for a malfunction, `**Root cause:**` the earliest cause whose correction prevents the failure, with `file:line` proof; when intermediate causes exist, one line each for the causal chain (`symptom → cause → root cause`). For a requested change without a malfunction, cite the current behavior and requested outcome instead. Then `**Fixes:**` the smallest in-scope behavior change on the nearest existing surface. Cite the owner and wiring needed for the proposed change. For new structure or copied behavior, cite `<reuse-proof>`: nearest owner/analog checked (`file:line` or searched scope with `none found`), governing-pattern and contract/side-effect fit, and the uncovered behavior plus why the smallest compatible extension cannot safely cover it; an explicit requester requirement also justifies structure. If proof is missing, state the gap rather than scanning unrelated code. Include alternatives only when a material trade-off needs a decision. No implementing.
- **blocked** → `**Blocked:**` verified facts, missing evidence, and who can resolve it. Keep hypotheses labeled; include root cause or fix only when already proven.

For mixed asks, use the corresponding shape for each. Preserve each source ask and its classification in the synced findings; label proposed remedies as proposals. Include only evidence and decisions needed for the ask and its next action; omit exploratory context, unrelated defects, speculative hardening, and unrequested features. Answer a question even when a separate fix is needed. A discovered defect alone does not turn a question into an implementation request.

Completion: `debug` finishes when the requested outcome is grounded and, for a malfunction, evidence proves the root cause and the conditions or impact needed to choose the fix; `blocked` finishes when verified facts, missing evidence, and resolver are named. Name an unconfirmed detail only when it changes the next action.

## 6. Route

Name a follow-up per ask; group asks with the same follow-up. Give each ask a distinct stable ID and concise identifying text, plus its source-message reference when available. Include those identifiers in each `Next:` line and the synced findings so a ticket-only follow-up can distinguish asks even within one message.

- `Next: to-specs`: a fix/change/feature was requested, including a reported malfunction implying repair, AND a code change is needed AND is spec-ready: root cause proven (or request unambiguous), `<request-shape>` resolved, no material unverified assumption remains, and nothing remains that only the client can answer.
- `Next: draft-reply`: an answered question, no code change needed (not-a-bug, environment/config resolution), OR client input still missing; the drafted reply delivers the answer or asks the questions.
- `Next: blocked`: code change needed but a material internal evidence gap prevents spec readiness after user escalation; findings name the missing evidence and resolver.

**Conditional debug instrumentation:** only when the user grants write access for diagnosis, tag targeted boundary logs with `[DEBUG-a4f2]` (cleanup = one grep) and test one variable at a time.

## 7. Sync

Sync findings back for the spec phase. Explicit invocation covers the findings note on the resolved ticket; do not ask again for that post.

A `<ticket-url>` first identified here after loading context → reload the ticket thread before posting and confirm the findings still apply; material conflict → re-analyze, never post stale findings. Missing `<ticket-url>` → ask for the target. Sync via `issue-trackers.md` (`refUrl` = `<ticket-url>`). Write the note per `writing-for-agents`: compact, `file:line` citations, no code blocks, no client-facing tone; the posted note joins `<ticket-context>` for downstream reuse. Sync fails → report error and provide findings in chat.

## Output

Return only the ticket URL, findings, and `Next:` line(s). When `<question>`/`<additional-context>` came from skill arguments and is not visible on the ticket, open findings with one `Question:`/`Context:` line.
