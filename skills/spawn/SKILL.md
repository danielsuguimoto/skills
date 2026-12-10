---
name: spawn
description: "Spawn a subagent for a prompt or skill when delegation gates allow it."
---

Spawn a subagent to run work off-thread. The harness infers a raw prompt or target-skill invocation from the input.

## Inputs

Input source: the visible invoking user message or input explicitly forwarded by a caller; "explicit" values come only from that input.

- `<input>`: a target skill identifier (as the harness addresses skills), optionally followed by arguments, or a raw prompt for the subagent.

## Procedure

1. Inspect `<input>`. If its leading token matches a registered skill name (via the harness's skill-listing mechanism), treat it as a skill invocation: `<skill-name>` = that token, `<arguments>` = the remainder. Otherwise treat the entire `<input>` as a raw prompt. Do NOT read the target skill's manifest from the parent.
2. Discover subagent profiles via the harness's native mechanism; default: general-purpose, full tool access, foreground.
3. Spawn via the same mechanism. For a skill invocation, prompt it to invoke `<skill-name>` and include `<arguments>` verbatim as explicit input; never rely on harness invocation syntax to carry them. For a raw prompt, execute `<input>` directly. Front-load all needed context; subagents are stateless.
4. Return its raw output.
