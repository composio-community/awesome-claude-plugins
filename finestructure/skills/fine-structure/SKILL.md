---
name: fine-structure
description: How to set up and manage AI agents on Fine Structure, and build, change, publish and operate the apps they work with, through its MCP server. Use when the user wants to create or manage a Fine Structure agent, deploy or edit a Fine Structure app, connect a domain, work with app data or secrets, or asks what Fine Structure can do.
---

# Working with Fine Structure

Fine Structure (finestructure.ai) runs AI agents: standing workers on the account with schedules, an email address and WhatsApp to the verified owner. It also hosts complete web apps: React pages, a managed database (called entities), login, custom domains with automatic TLS, Saved Versions and traffic analytics.

All work goes through the `finestructure` MCP server. Call `get_platform_guide` once in a new session, and `get_recommended_workflow` for the tool order of a task. Reference: https://finestructure.ai/api/mcp/docs

## Agents

- Create and schedule: `create_agent`, then `schedule_agent_task` (once, interval, hourly, daily, weekly or cron, in the owner's timezone). For "tell me when a new lead arrives", schedule with `watch` instead of polling.
- Talk to an agent: `send_agent_message`, then follow `get_agent_task` and read `get_agent_conversation`. The answer is in the conversation. Accepted is not done.
- Manage: `get_agent`, `update_agent`, `set_agent_status` (pause, resume, archive), `update_agent_task`, `archive_agent_task`, `stop_agent_task` and `cancel_agent_run`. `run_agent_task_now` runs a task's instructions at once, which can message people and uses agent credits, so confirm with the owner first.
- Check: `list_agent_activity`, `list_agent_approvals` and `get_credit_balance`. Held actions are approved by the owner in Fine Structure, at the review link each one carries.
- WhatsApp to the owner: `get_agent_whatsapp`. If the phone is not verified, `start_owner_phone_verification` with the owner's own number and `confirm_owner_phone_verification` with the code. `attach_agent_whatsapp` gives an agent a number the owner can message.
- Agents message only the verified owner until a channel for other people is connected in Fine Structure. Say so instead of promising a message to a customer.

## Apps

- Create: `create_app` with a detailed description, follow `get_job_status`, then `publish_app` and `get_app_links`. A build (`create_app`, `update_app`) uses build credits, billed like the same build in the Studio; publishing is free.
- Edit: `get_app_files` and `read_app_file`, then `write_app_file` or `patch_app_file`. For several files at once use a change set: `create_change_set`, `add_file_change`, `validate_change_set`, `apply_change_set`. Rebuilding a whole feature with AI is `update_app`, which uses credits. File edits are free.
- Check: `validate_app` before publishing, `get_errors` after.
- Data: `get_entities` lists the tables. `query_entity` reads records. `create_entity_records`, `update_entity_record`, `update_entity_records` and `delete_entity_records` change them.
- Access: `set_route_policy` puts pages behind a login, `set_entity_policy` decides who reads and writes data, and app members come through `invite_app_member` and `update_app_member_role`.
- Domains: `add_custom_domain`, the DNS records from `get_domain_verification`, then `check_domain_verification` and `set_primary_domain`. `get_domain_ssl_status` shows the certificate.
- Versions: every write keeps a Saved Version. Use `list_saved_versions`, `compare_current_to_version`, `preview_saved_version` and `restore_file_from_version`.
- Traffic: `get_app_analytics`.
- Secrets and services: `set_secret` for API keys, never in code. `list_integrations` and `configure_integration` for supported services.
- Linked project: keep the app id in `.finestructure.json` at the project root, as `{"app_id": "..."}`.

## Rules

- Confirm with the owner before a tool marked destructive: it deletes, replaces or cancels something.
- Credit and sign-in errors are not retryable. Explain what happened in the user's language and stop; `get_credit_balance` shows what is left.
- Generation jobs take minutes. Follow `get_job_status` and do not start the job again because it is slow.
- The tool list follows the permissions of the connection. Image, video and social publishing tools appear only when media permissions were given. If a tool is absent, say which permission is missing instead of retrying.
- On a sign-in error, ask the user to reconnect the server (`/mcp` in Claude Code). On a credit error, point to https://finestructure.ai/upgrade.
