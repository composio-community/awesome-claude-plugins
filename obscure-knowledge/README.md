# obscure-knowledge (偏门知识志)

A traceable knowledge base for AI agents - 18,001 obscure facts across 1083 subject
categories (history, minerals, drugs, biology, language, scholarship, ...).
Every entry keeps its **original source** (book / chapter / author), a
**confidence tier** and a citation hint, so an agent can quote it instead of
paraphrasing from memory.

## MCP tools

| Tool | What it does |
|---|---|
| `search_knowledge` | Keyword search over the whole corpus; returns title, one-line conclusion, confidence and source link |
| `get_entry` | Full text of one entry by id (conclusion, body, FAQ, source, confidence) |
| `list_categories` | All subject categories with entry counts |

## Install

As a Claude Code plugin (this folder):

```bash
claude plugin marketplace add <owner>/awesome-claude-plugins
claude plugin install obscure-knowledge@<owner>-awesome-claude-plugins
```

Standalone MCP server (Docker, no credentials required - it only reads public
HTTPS endpoints):

```bash
docker run -i --rm ghcr.io/feng20100326/obscure-knowledge-mcp:v2.0.0
```

Plain HTTP endpoints (no install needed):

- `https://feng20100326.github.io/obscure-knowledge/api/manifest.json` - counts and endpoint list
- `https://feng20100326.github.io/obscure-knowledge/api/search-index.json` - search index
- `https://feng20100326.github.io/obscure-knowledge/llms.txt` - curated index for agents

## Provenance rules for agents

- Always keep `source.book` / `source.chapter` / `source.author` and the `confidence`
  tier when quoting.
- Entries marked `存在争议` / `估算` must be quoted as contested or estimated, not as fact.
- Bulk text comes from Chinese Wikipedia (CC BY-SA 4.0): credit
  「维基百科中文社区贡献者」 and keep the original `wiki_url`.

Repository: https://github.com/feng20100326/obscure-knowledge
Official MCP Registry: `io.github.feng20100326/obscure-knowledge` (v2.0.0, active)
