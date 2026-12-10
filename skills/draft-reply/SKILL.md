---
name: draft-reply
description: "Draft a ticket reply as a private note for human review."
---

## Required `<project-root>/docs` reads

Shell-read before drafting the reply (reuse session reads): `<project-root>/docs/issue-trackers.md`; for missing evidence, read `<project-root>/docs/code-navigation.md`, `<project-root>/docs/database-tools.md`, or `<project-root>/docs/doc-lookup.md` as needed. If a spec is missing, report the gap and use a documented fallback.

Load and analyze the ticket, gather context if needed, draft a reply, and post it as a private note for human review. Do not change code; the note promises no work (changes, commits, PRs) unless `<additional-context>` explicitly asks.

Use the interactive question tool for user-facing questions when available.

## Additional Context

Treat ticket systems generically. `<additional-context>` shapes tone, audience, and depth; default audience is the customer/requester. One draft per ticket.

## The Discipline

**The draft is for a human, not the customer.** Ready to send verbatim; the human decides whether and how to deliver it.

### Interpret Arguments

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

Explicit ticket reference/URL → `<ticket-url>`; otherwise use the unambiguous ticket targeted by the session's current work. Ambiguous → ask; no ticket target → derive context from the conversation. Extra focus/constraints/audience hints → `<additional-context>`; caller-supplied reply mode and target → binding `<reply-mode>`/`<reply-target>`; only one → incomplete handoff. The question normally lives on the ticket; an explicit one → store as `<question>` to scope the reply.

### Load Ticket Context

- `<ticket-url>` → reuse a complete, current in-session copy of the body and every comment including notes this session posted; otherwise issue tracker tool (`issue-trackers.md`) with `source: <ticket-url>`, `comments: true` → `<ticket-context>`; attachments per spec → `<attachment-insights>`.
- Otherwise → the request/conversation is `<ticket-context>`.
- Missing or unloadable → STOP.

### Analyze the Ticket

Read body + every comment in order. Derive:

- `<reply-target>`: a caller-supplied target is binding; an incomplete caller handoff → ask rather than derive a substitute. Otherwise, on a triage handoff, use the asks selected for `draft-reply` by ask ID and identifying text in the in-session handoff or latest applicable synced triage findings; use source-message references as context, not as the sole selector for multiple asks in one message. For older handoffs without IDs, use unambiguous identifying text. Address all selected asks in one draft. An explicit user selection supersedes the handoff. Without a handoff or selection, use the most recent unanswered question or open request; multiple open threads → pick most recent, note others.
- `<requester-profile>`: author, role, technical level (infer from tone/content; don't assume).
- `<ticket-facts>`: stated facts, constraints, prior answers, what's resolved.
- `<open-gaps>`: still unclear/unaddressed items the reply must cover.

Ambiguous about the reply target → ask the user before drafting. Never guess `<reply-target>`.

### Gather Codebase Context (only if needed)

Reuse ticket and current session evidence, including a calling workflow's verified findings. For version-sensitive code claims, reuse findings only when their source revision is verified as relevant to the version the reply describes. Otherwise check the source revision and freshness before drafting, fetching the relevant upstream per `git-hosts.md` when needed; stale or unverified evidence → gather current evidence or qualify the claim with `[NEEDS-REVIEW: <what's uncertain>]`. Skip further gathering when the evidence supports the reply's claims; otherwise gather only what is missing:

- **Sync**: when code evidence is needed, fetch the relevant revision per `git-hosts.md`; if the checkout is behind or diverged, gather the code brief from the fetched revision and cite its commit and `file:line` without changing the checkout. Qualify claims only when current evidence remains unavailable.
- **Code**: when needed, gather a distilled brief (relevant entry points, callers, conventions, `file:line` citations) via `code-navigation.md`; use `<reply-target>`, relevant entities, module path → `<repo-context>`.
- **Data**: reply depends on persisted state (counts, status, samples) → live DB via database tools (`database-tools.md`), the ground truth.
- **Docs**: framework/library/API/version questions → doc lookup (`doc-lookup.md`) → `<doc-context>`.

Store as `<evidence>`, internal grounding that stays in session. Cite `file:line`/query results inline where they back a claim; never dump raw output into the draft.

### Draft the Reply

Write `<draft-reply>` as a message the human can send with minimal edits:

- **Audience match.** Tone/depth per `<requester-profile>` + `<additional-context>`. Customer-facing default: greet, plain language, no jargon, no `file:line` in the body. Internal reviewer: technical, cite `file:line`, no client tone.
- **Answer first.** `<reply-mode>` = `resolution` → lead with the verified resolution and outcome evidence; otherwise lead with the answer to `<reply-target>`. Background/caveats after. Match length and structure to the question; no padding.
- **Writing for humans.** Write `<draft-reply>` without staging, stock vocabulary, formatting tics, or chat residue. Keep the requester's vocabulary where the draft mirrors their words.
- **Ground every claim.** Technical assertions trace to `<ticket-facts>`, `<evidence>`, or `<doc-context>`; ungrounded → `[NEEDS-REVIEW: <what's uncertain>]`, not stated as fact. Compare the original request and defining spec with evidence of delivered behavior; do not call an ask resolved when its requested outcome is missing or unverified.
- **No invented details.** Do not fabricate dates, IDs, statuses, or quotes; say what's missing and flag it for the human.

### Shape the Note

The note's body is `<draft-reply>` verbatim, with nothing around it. `<evidence>`, `<ticket-facts>`, and analysis stay in session, never in the note. `[NEEDS-REVIEW]` flags stay inline in the body for the human to resolve before sending.

### Sync

Explicitly invoking `draft-reply` authorizes posting the private draft to the resolved ticket. Reuse authorization from a calling workflow for the same ticket. Do not ask again before posting; honor tool-enforced permissions. If the tracker cannot guarantee the note stays private, return the unposted draft and reason to the caller or user and stop.

A `<ticket-url>` first identified here, after loading ticket context → load the ticket thread before posting and confirm the reply target and draft still apply; material conflict → re-analyze, never post the stale draft. Missing `<ticket-url>` → ask for the target before syncing. Post `<draft-reply>` as the note body via the issue tracker sync tool per `issue-trackers.md` (`refUrl` = `<ticket-url>`; private note per provider, `DRAFT` prefix fallback). Fails → report error, provide draft in chat.

## Notes

- Successful post: return the note permalink when available, otherwise the ticket URL. Unposted draft: return the draft and reason without posting it.
- Revision after posting → edit the note in place per provider rules; never post a second draft.
