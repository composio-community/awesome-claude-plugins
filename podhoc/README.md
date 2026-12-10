# Podhoc for Claude Code

Create a private podcast from your own notes, documents or URLs. Choose the language, duration and voice, then check the quote before spending generation credits.

## Setup

1. On an active or trialing Podhoc Pro account, [create a delegated API key](https://app.podhoc.com/account/api-access). Select the permissions you need, an expiry and a credit limit.
2. Set `PODHOC_API_KEY` in the environment where you start Claude Code. A password manager can supply the value.
3. Install `podhoc@awesome-claude-plugins` from this marketplace and restart Claude Code. Open `/mcp` to check the connection.

## Example

> Estimate the credits for a five-minute English podcast from these meeting notes. Show me the quote and wait for approval before generating it. Keep the episode private.

This configuration uses the same endpoint and header as the [official Podhoc 1.2.0 agent bundle](https://podhoc.com/downloads/podhoc-agents/podhoc-agents-1.2.0.zip). The plugin connects directly to Podhoc over HTTPS. Estimating is free. Generating an episode uses Podhoc credits. Share source material you have permission to process. See the [Podhoc agent guide](https://podhoc.com/integrations/ai-agents/) for scopes, account requirements and usage limits.

The connector configuration and documentation are available under the MIT license. The hosted service is covered by the [Podhoc Terms of Use](https://podhoc.com/terms/) and [Privacy Policy](https://podhoc.com/privacy/).
