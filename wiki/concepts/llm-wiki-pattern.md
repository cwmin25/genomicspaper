# LLM Wiki Pattern

An LLM wiki is a persistent knowledge base maintained by an agent in markdown files.

Instead of relying only on retrieval from raw documents at question time, the agent compiles information into durable pages that can be revised, cross-linked, and reused.

## Key idea

The wiki sits between the user and the raw sources.

- raw sources remain the ground truth
- wiki pages store synthesized understanding
- the index helps the agent navigate the wiki
- the log records how the wiki evolved over time

## Why it helps

This pattern reduces repeated synthesis work. Cross-references, summaries, and contradictions can be maintained once and then improved incrementally as new sources arrive.

## Repository-specific interpretation

In this repository:

- `raw/` is immutable
- `wiki/` is agent-maintained
- `AGENTS.md` defines behavior and workflow

## Related pages

- [../overview.md](../overview.md)

## Sources

- Repository bootstrap based on the external "LLM Wiki" pattern description that motivated this scaffold.
