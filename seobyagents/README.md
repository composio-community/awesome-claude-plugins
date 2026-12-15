# SeoByAgents

SEO and AI visibility workflows using the hosted [SeoByAgents](https://seobyagents.com) MCP server. This package bundles six skills: setup, Search Console, keyword planning, AI visibility, listicle research and weekly review.

## Setup

After this submission is merged: `/plugin install seobyagents --marketplace composio-community/awesome-claude-plugins`.

Load this folder with `claude --plugin-dir ./seobyagents`. Connect the bundled remote MCP server at `https://seobyagents.com/mcp/claude` and complete OAuth sign-in with your own SeoByAgents account. Account activation is currently required. Installation does not grant paid credit. Google Search Console requires a separate authorized Google connection.

Start with: “Check my SeoByAgents account and show my projects.” For paid research: “Estimate an AI visibility audit for my site before running it. Stop at the budget I approve.”

Skills require explicit approval for paid work, use cost estimates where available and preserve account spend limits. The bundle omits the backlink-buying skill. It contains no local MCP executable, lifecycle hooks, embedded credentials or telemetry.

## Review status

The package passes the Claude Code plugin validator. Public OAuth discovery and authentication boundaries have been checked. An authenticated target-client session and paid research are not part of that validation; the hosted server remains responsible for authorization and purchasing restrictions.

- [Docs](https://seobyagents.com/docs)
- [Privacy](https://seobyagents.com/privacy)
- [Pricing](https://seobyagents.com/pricing)
- [Source](https://github.com/SeoByAgents/seobyagents)
- Support: info@seobyagents.com

MIT client license; hosted service terms apply separately.
