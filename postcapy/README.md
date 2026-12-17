# Postcapy for AI agents

[Postcapy](https://postcapy.com) lets you draft, schedule and review social media posts from an AI assistant. Connect your channels once in Postcapy, then use the same calendar from your assistant and the web app.

> Turn our latest release notes into three drafts for Bluesky. Use the channel’s writing guide and suggest open times next week. Leave the drafts unscheduled.

## Connect your assistant

For clients that support Streamable HTTP and OAuth, add this remote MCP server and sign in through your browser.

```text
https://postcapy.com/mcp
```

| Client | Setup |
| --- | --- |
| Claude Code | `claude mcp add --transport http postcapy https://postcapy.com/mcp` |
| Codex CLI | `codex mcp add postcapy --url https://postcapy.com/mcp` |
| Gemini CLI | `gemini extensions install https://github.com/AmberCodeApps/postcapy-agent` |
| Cursor or VS Code | Add the [remote server](https://postcapy.com/docs/mcp) in your MCP settings. |

Check your connection by asking “Which channels are connected, and what time zone does this workspace use?” Connect or reconnect social accounts in Postcapy itself.

## Install the skill

The skill teaches your assistant how to check channel rules, avoid duplicate drafts and use the calendar. It needs a connected MCP server or a workspace API credential.

```sh
npx skills add AmberCodeApps/postcapy-agent --skill postcapy
```

You can also copy the [postcapy skill directory](skills/postcapy) into your client’s skills folder.

### Claude Code plugin

The plugin bundles the skill and the MCP connection. If you use it, skip the separate installation steps above.

```text
/plugin marketplace add AmberCodeApps/postcapy-agent
/plugin install postcapy@postcapy
```

Run `/mcp`, select Postcapy and sign in.

## Try it

- “Find two available slots this week and suggest a topic for each.”
- “Check this caption against the Instagram channel’s posting rules and save it as a draft.”
- “Which posts performed best over the last 30 days? Suggest a follow-up for each of the top three.”

Review drafts in your calendar. Scheduled posts publish at their assigned times. For TikTok, prepare a draft and finish publishing in TikTok.

## Access and licensing

The [MIT license](LICENSE) covers the skill and integration files in this repository. Postcapy runs the hosted service and keeps its server implementation private. The service requires a paid plan after a seven-day trial. Starting the trial requires a card.

Use the browser sign-in flow for MCP. For the [REST API](https://postcapy.com/docs/api), keep credentials in a secret store and out of chat and source control. Review [permissions](https://postcapy.com/docs/mcp/tools) and [security](https://postcapy.com/docs/mcp/security) before connecting.

[MCP setup](https://postcapy.com/docs/mcp) · [Registry manifest](server.json) · [Support](https://postcapy.com/support) · [Privacy](https://postcapy.com/privacy) · [Terms](https://postcapy.com/terms)
