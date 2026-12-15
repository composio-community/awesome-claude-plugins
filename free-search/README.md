# Free Search — keyless multi-engine web search

Zero-config web search for Claude Code and other MCP-compatible agent hosts (Codex, Grok). No API key, no account, no quota — works with any model, including small local ones. *(Unofficial community plugin, not affiliated with Anthropic.)*

## Install

```bash
claude plugin marketplace add terry2010/claude-free-search
claude plugin install free-search@free-search
```

Codex and Grok consume this same plugin payload via their own marketplaces (`claude-free-search` repo). Other MCP hosts: merge the repo's `plugins/free-search/mcp.json` server entry into your MCP config.

Requires Node.js — the MCP server runs via npx. After a restart, the MCP server list should show it connected.

## Why this exists

Most agent hosts ship a single-backend built-in search (or none at all). When it rate-limits, region-blocks, or simply misses, the model has nowhere else to go. Free Search gives your agent a live multi-engine toolkit: 25 keyless engines with failure-aware fallback, parallel fan-out with consensus ranking, page fetching, and a health probe that shows which engines are alive right now.

## Tools

| Tool | What it does |
|---|---|
| `search` | Web search across keyless engines. Default: failure-aware fallback chain. Pin one with `engine`, or `engine: "all"` for parallel fan-out — URLs confirmed by multiple independent engines rank higher. |
| `fetch` | Fetch any URL as clean markdown of the main content. |
| `probe` | Live engine health report: per-engine latency, result counts, failure classes (quota exhausted, bot-walled, region-blocked). |

A bundled **consensus-search skill** teaches the agent when cross-engine consensus matters — and that engine agreement alone never verifies a claim — API signatures, version facts, anything where one wrong answer costs you an hour — and when it's the wrong tool, like breaking news where consensus structurally favors established pages.

## What fan-out looks like

`search` with `engine: "all"` fires every healthy engine at once and returns consensus-ranked results — URLs corroborated by multiple independent engines float to the top, with a per-engine breakdown of what each backend contributed:

```
1. awesome-opencode/awesome-opencode [exa,keenable,tavily] https://github.com/awesome-opencode/awesome-opencode
2. opencode.ai/docs [bing,parallel,you] https://opencode.ai/docs
...
exa: 8 ok
parallel: 7 ok
ddg: failed
```

## What it's good at

- **Consensus ranking** — answers "how many independent engines agree on this?", which no single-backend search can. Agreement is a prioritization signal, not proof — the bundled skill trains the fetch-and-cite workflow that turns candidates into verified answers.
- **Failure transparency** — the probe shows the live battlefield instead of silent degradation.
- **Zero keys forever** — no signup, no credit card, no vendor relationship, nothing to rotate.
- **Small-model friendly** — short tool names, engine errors spelled out in plain language.

## Data routing — where your queries go

Only the **query text** you ask the agent to search (plus an optional language/market hint) leaves your machine — the same exposure as typing into any search box, minus cookies and tracking. No API keys are sent unless you configure them; there is no account and no telemetry of ours. `fetch` retrieves the URL you give it directly.

**Default fallback chain** — keyless engines, no signup, tried in order until one answers:

| Engine | Endpoint(s) |
|---|---|
| Bing | `bing.com/search` (public results page) |
| DuckDuckGo | `html.duckduckgo.com`, `lite.duckduckgo.com` |
| AnySearch | `api.anysearch.com` |
| Exa | `api.exa.ai`, `mcp.exa.ai` |
| Keenable | `api.keenable.ai` |
| Firecrawl | `api.firecrawl.dev` |
| Parallel | `api.parallel.ai`, `search.parallel.ai` |
| You.com | `api.you.com` free tier, `ydc-index.io` |
| Tavily | `api.tavily.com` |

**Opt-in SERP engines** (`serp` mode — public CN search pages): `baidu.com`, `so.com` (360), `sogou.com`, `wx.sogou.com` (WeChat articles), `so.toutiao.com`.

**Keyed engines** — skipped entirely unless you set their env key yourself: Zhihu (`developer.zhihu.com`), Baidu Qianfan (`qianfan.baidubce.com`), Doubao (`open.feedcoopapi.com`), Aliyun DashScope (`dashscope.aliyuncs.com`), Zhipu (`open.bigmodel.cn`), Bocha (`api.bochaai.com`), Metaso (`metaso.cn`).

**Special cases**: SearXNG runs only against an instance you configure (`searxngUrl`) or the bundled public-instance list (opnxng.com, priv.au, searx.be, searx.tiekoetter.com, search.inetol.net, paulgo.io); TinyFish (`api.search.tinyfish.ai`) is available as an extra opt-in engine.

**Your controls**: pin one engine per call (`engine` param), reorder or disable engines via `chain`/`disabledEngines` in `~/.free-search/config.json` (loaded at server start — restart the host to apply), repoint any endpoint through its `FS_*_URL` env var, or route through your own proxy. Each endpoint is a separate third-party service governed by its own privacy policy — queries sent to them carry the same exposure as any web request.

## Honest limitations

Keyless engines rate-limit aggressively. The fallback chain absorbs this, but under heavy load results can be sparse or slow. This plugin is a resilience layer, not a replacement for a paid search API if you need guaranteed volume. Consensus fan-out costs latency — use it for facts worth verifying, not for every lookup.

Source and issue tracker: https://github.com/terry2010/claude-free-search — MIT licensed.
