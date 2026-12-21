---
name: consensus-search
description: When and how to use the free-search tools (search, fetch, probe) — especially the cross-engine consensus workflow no built-in search provides.
---

# Consensus Search with free-search

You have three MCP tools (`search`, `fetch`, `probe`) served by this plugin's MCP server — your host prefixes them with its own namespace. They are zero-config: no API key, no account, works with any model.

## Tools

- `search` — search the web across 25 keyless engines. Default: failure-aware fallback chain. Pass `engine` to pin one engine, or `engine: "all"` for **parallel fan-out with consensus-ranked results**.
- `fetch` — fetch a URL and get its main content as clean markdown.
- `probe` — live health probe: which engines work right now, latency, failure classes.

## How to call search — default first, fan-out sparingly

**Default: plain `search` with just a query.** The fallback chain already handles engine failures automatically — one engine answers, fast and quota-cheap. This is the right call for the large majority of queries.

**`engine: "all"` (fan-out) is a heavy weapon — use it sparingly, for correctness-critical facts**: library versions, API signatures, config keys, security-sensitive facts. It fires every keyless engine at once: latency of the slowest engine, and it burns the anonymous quota of ALL of them in a single call. Using it for everyday queries wastes the shared free tiers and is noticeably slower. Never use it more than once per task unless the first fan-out genuinely failed.

## What consensus is — and what it is not

Fan-out ranks URLs returned by several independent engines first. That is a **prioritization signal, not proof**: engines can all surface the same popular page, and a popular but outdated page then looks corroborated. Engine agreement alone never verifies a claim.

**Verification is a workflow, not a ranking.** When an answer must be right:

1. Run `engine: "all"` and take the top consensus candidates.
2. `fetch` at least two of them — prefer primary sources (official docs, the repository, the spec) over aggregators, and prefer pages from different sites over two mirrors of the same text.
3. In your answer, name the fetched sources that support each key claim.
4. When sources disagree, or no independent source confirms a claim, say so — and do not present the claim as verified.

For non-critical queries skip this entirely; snippets plus at most one fetch are enough.

Other reasons to prefer these tools over built-in search:

1. **Built-in search unavailable or degraded** — some hosts gate search behind specific model providers or subscriptions. These tools work regardless of which model you are.
2. **Reading the actual page** — snippets are lossy. When the answer matters, `fetch` the top candidates and read the real content.

## When NOT to use consensus fan-out

- **Anything time-sensitive** (breaking news, just-released versions). Consensus structurally favors older, well-established pages — a URL must be crawled by multiple indexes before it can appear in multiple engines. For freshness-sensitive questions use plain `search` (optionally with `timeRange`) or the host's built-in instead.
- **Simple lookups** where one snippet suffices — fan-out costs 5x the latency and quota for zero benefit here.
- **Casual exploration** — if you are not going to fetch and compare sources for the answer, you did not need consensus.

## Practical notes

- Fan-out latency is the slowest healthy engine's; typical single-chain search is faster.
- If results look thin, run `probe` — engines get rate-limited or bot-walled routinely, and the probe tells you exactly which ones and why (quota / bot-wall / region / transient).
- Results are as fresh as the underlying public indexes; this is inherent to all index-based search.
