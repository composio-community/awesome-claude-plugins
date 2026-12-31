# Fine Structure: AI agents and apps, over MCP

Set up AI agents that work for your business on WhatsApp, web chat and email, and build and host the web apps they work with. This repository has two things:

- The setup guide for the remote [Fine Structure](https://finestructure.ai) MCP server, for any MCP client: Cline, Claude, Cursor and others.
- A Claude Code plugin with ready commands and a skill for that server.

| | |
| --- | --- |
| Server URL | `https://finestructure.ai/api/mcp` |
| Transport | Streamable HTTP |
| Sign-in | OAuth 2.1 in the browser, or a token you create |
| Install on your computer | Nothing, the server is remote |
| Account | Needed to run tools. You can create a free one while connecting |

## What you can do with it

- **Agents.** Create an agent or a team, give it recurring work, read its conversations, see what it did and what waits for your approval, pause it or change its instructions. An agent has its own email address and can message its verified owner on WhatsApp. To let it talk with customers, connect a channel for that in Fine Structure.
- **Knowledge.** Keep notebooks of documents and notes, and ask questions that are answered from them with sources.
- **Apps.** Create a web app, edit its files, manage its database, login and access rules, publish it, connect a domain, read its traffic and errors.

## Connect Cline

These steps are complete: nothing has to be cloned, built or installed.

**1. Get a token.** Ask the user to do this part. They sign in at https://finestructure.ai/mcp, choose which apps the connection may reach and what it may do, and press **Create MCP setup**. The token starts with `fse2_mcp_` and is shown once.

**2. Open Cline's MCP settings file.**

- Cline in an editor: **MCP Servers** icon, **Configure** tab, **Configure MCP Servers**.
- Cline CLI: `~/.cline/data/settings/cline_mcp_settings.json`

**3. Add this server** under `mcpServers`, next to any servers that are already there, with the token in place of `YOUR_TOKEN`:

```json
{
  "mcpServers": {
    "finestructure": {
      "type": "streamableHttp",
      "url": "https://finestructure.ai/api/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_TOKEN"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Keep `"type": "streamableHttp"`. Without it Cline uses the older SSE transport, which this server does not have.

In the Cline CLI, one command does steps 2 and 3:

```bash
cline mcp add finestructure https://finestructure.ai/api/mcp --transport http --header "Authorization: Bearer YOUR_TOKEN" --yes
```

**4. Check the connection.** Run the `list_apps` tool. It only reads. A list, even an empty one, means the connection works. Then run `get_platform_guide` before any other work.

The token is a password. Keep it out of the chat, out of git and out of screenshots. You can revoke it at any time on the same page.

### Cline with browser sign-in (OAuth)

The same entry without `headers`:

```json
{
  "mcpServers": {
    "finestructure": {
      "type": "streamableHttp",
      "url": "https://finestructure.ai/api/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

Fine Structure shows its list of tools before sign-in and asks for sign-in when a tool runs. Cline looks for the sign-in request while it connects, so it can show the server as connected, or "already authorized", without opening the browser. If tools are listed but running one returns `401` or "Missing or invalid Authorization header", use the token setup above.

## Connect other clients

**Claude (web and desktop):** add `https://finestructure.ai/api/mcp` as a custom connector and approve the access in the browser.

**Claude Code, without the plugin:**

```bash
claude mcp add --transport http finestructure https://finestructure.ai/api/mcp
```

Then run `/mcp`, choose `finestructure` and sign in.

**Any client that supports remote servers with OAuth:** give it the server URL. It finds the sign-in details by itself, and no client ID or secret is needed.

**A client without OAuth:** create a token at https://finestructure.ai/mcp and send it with every request, as `Authorization: Bearer YOUR_TOKEN`.

## The Claude Code plugin

```
/plugin marketplace add finestructure-ai/claude-plugin
/plugin install finestructure@finestructure
```

On first use your browser opens a Fine Structure page. Sign in or create a free account, read what access is requested, and approve.

| Command | What it does |
| --- | --- |
| `/deploy` | Publish the current project on Fine Structure and get a live URL |
| `/fs-status` | App status, live links and recent runtime errors |
| `/fs-domain example.com` | Connect a custom domain, with its DNS records and certificate |

The plugin also has a skill that teaches Claude how to work with agents, apps, data, domains and Saved Versions on Fine Structure. Describe what you need in your own words.

## If something does not work

| What you see | What to do |
| --- | --- |
| `401`, or "Missing or invalid Authorization header" | The connection is not signed in. Sign in, or add a token as shown above |
| "This Fine Structure key no longer works" | The token was copied only in part, replaced or revoked. Create a new one at https://finestructure.ai/mcp |
| `Permission denied` | The connection was not given that permission. Create a new one with the permission it needs |
| The server does not connect in Cline | Check that `type` is `streamableHttp` and the URL is exactly `https://finestructure.ai/api/mcp` |
| A credits error | Building apps with AI and running agents use account credits. `get_credit_balance` shows what is left |

## Privacy

The server works only with the account that approved the connection. Apps, files, records and agent conversations made through it are kept in that Fine Structure account, under the [privacy policy](https://finestructure.ai/privacy). The plugin sends no data anywhere else. In your project it can write one file, `.finestructure.json`, with the ID of the linked app.

## Links

- Server documentation: https://finestructure.ai/api/mcp/docs
- List of tools: https://finestructure.ai/api/mcp/manifest
- Privacy policy: https://finestructure.ai/privacy
- Terms: https://finestructure.ai/terms
- Support: support@finestructure.ai

MIT license.
