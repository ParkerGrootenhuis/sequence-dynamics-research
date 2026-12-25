# For AI agents

New here? Read [HANDOFF.md](HANDOFF.md) first: how we work, where things stand, and what to try next.

## Commit attribution

These instructions apply to any AI agent that creates commits in this repository, such as OpenAI Codex or Anthropic's Claude.

For every commit you create, preserve the primary author and any existing attribution. Include one `Co-authored-by` trailer naming yourself, exactly once, in the final trailer block of the commit message, separated from the message body by a blank line. Use your own agent's standard identity:

| Agent | Trailer |
|---|---|
| OpenAI Codex | `Co-authored-by: Codex <noreply@openai.com>` |
| Anthropic Claude | `Co-authored-by: Claude <noreply@anthropic.com>` |

An agent not listed should use its vendor's published co-author identity, or its name with a vendor no-reply address. Credit only the agent that actually helped produce the commit; never add another agent's trailer. When several agents contributed to one commit, include one trailer for each.

Apply this to commits made through Git and the GitHub API, including squash and merge commits whose messages you control.
