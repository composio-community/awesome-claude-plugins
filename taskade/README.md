# Taskade

Source and updates: https://github.com/taskade/skills. This folder is a copy of version 0.10.2.

This plugin connects Claude to your [Taskade](https://www.taskade.com) workspace. Its skills tell Claude which Taskade tools to use and what to check before it reports back.

## Install

In Claude Code, run this command:

```sh
/plugin install taskade --marketplace taskade/skills
```

An older version of Claude Code needs two commands:

```sh
claude plugin marketplace add taskade/skills
claude plugin install taskade@taskade-skills
```

Then run `/mcp`, select **taskade** and sign in.

## Skills

- **taskade**: the front door. It connects Taskade, shows what is in the workspace, reads and changes projects, tasks, fields, AI agents and Taskade Genesis app files, picks the project view that answers a question, and reads, runs and turns automations on or off.
- **taskade-launch-app**: turns a goal in one sentence into a live app. It copies an app kit that fits, else sends the build to Taskade EVE, and gives you the live link.
- **taskade-build-app**: plans a new Taskade Genesis app, writes the build request for Taskade EVE with a link that fills it in, and checks the build against the plan.
- **taskade-spreadsheet-to-app**: turns a CSV or Excel file into a project or app, with sample rows first and the real rows after a yes, and skips duplicates.
- **taskade-fix-app**: fixes a problem in a Taskade Genesis app, one checked change at a time, and proves it for a visitor, the owner and a signed-in member.
- **taskade-report**: writes a one-screen status report on your projects and automations.
- **taskade-check-app**: checks the pages, lists and automations of your apps, each as pass, fail or not checked, with the fix. It changes nothing.
- **taskade-fix-first-screen**: makes the first screen show the result at once on a phone, with one first action that saves with 0 AI credits and marked sample rows.
- **taskade-secure-app**: checks who can sign in and which lists are private, reads who can use each list, and sets the sign-up with your yes (or names the 2 settings to confirm in Taskade).
- **taskade-fix-flows**: finds and fixes what stops your automations, with a preview and your yes before each change.
- **taskade-clone-kit**: copies an app kit and makes it yours in 3 steps.
- **taskade-publish-app**: backs up an app, walks you through Publish in Taskade, publishes a kit version, and names the way back.
- **taskade-build-agent**: creates or tunes an AI agent with instructions that you approve, the projects and files that it must know, and a few test questions.
- **taskade-know-my-business**: writes your business profile once, as a project in your workspace, from facts that you give or approve. Later jobs read it before they ask you.
- **taskade-repo-to-project**: turns the plan of a code repository into a Taskade project, and updates it on a later run with no duplicate.
- **taskade-markdown**: writes a Markdown or CSV file that Taskade imports as a clean project. It needs no connection.
- **taskade-api**: writes code that calls the Taskade API (REST API v1, Action API v2, OAuth 2.0 with PKCE and signed webhooks) from the live specs, and keeps the token out of the code. It needs no connection.

## How it connects

The plugin uses the hosted Taskade MCP server at `https://www.taskade.com/mcp`. You sign in once with your Taskade account through OAuth. You do not need an API key. MCP access is part of every Taskade plan, Free included, with a daily number of MCP calls for each plan. The skill `taskade-markdown`, the view advice of `taskade`, the plan and build request of `taskade-build-app`, and `taskade-api` work with no connection. The code that `taskade-api` writes needs a personal access token or an OAuth app. You need a Taskade account to import a file, to change a view or to start a build.

## What this plugin sends and where

- **One server.** The plugin declares one MCP server in `.mcp.json`: the hosted Taskade server at `https://www.taskade.com/mcp`. You sign in to it with your Taskade account through OAuth. Each Taskade tool call goes to that server. The server reads and writes only the workspaces that your account can access.
- **No code of its own.** The plugin has no hooks, no scripts and no local server. Installing it runs nothing on your machine.
- **Your yes.** A skill changes your workspace only when you ask for the change or say yes to it.
- **Commands.** `taskade-repo-to-project` reads the local repository with `git`, and sends no source code to Taskade. When you want the open GitHub issues, it reads them with the GitHub CLI and your own GitHub sign-in. `taskade-api` can run the calls of the code that it writes, from your shell. Each API call goes over HTTPS to `https://www.taskade.com`, with the token of your environment variable and the data of the request. A code exchange or a refresh for an OAuth app goes to the token endpoint on the same host, with the client ID and, for a confidential app, the client secret. A test of your webhook receiver goes to your own server. The skill asks for your yes before a call that writes. When the Taskade tools do not show after the sign-in, the front door `taskade` can run `npx @taskade/cli doctor`. It downloads the Taskade CLI from npm, checks the setup and changes nothing.
- **Pages.** `taskade-know-my-business` reads a web page only when you give its address and ask for it. The front door `taskade` reads `https://www.taskade.com/llms.txt` to answer a question about Taskade. With no kit search tool, `taskade-clone-kit` and the front door read the public kit pages on `https://www.taskade.com`. When your client has a browser, `taskade-fix-app` and `taskade-fix-first-screen` open the link of your app to check it. `taskade-api` reads the public API specs and developer docs on `https://www.taskade.com` and `https://docs.taskade.com`.
- **Local files.** `taskade-publish-app` writes its backup to a local folder (`./taskade-backup/` unless you name another one). When your client can write files, some skills keep a local log of the rows that they add.

## What you do in Taskade

Taskade EVE builds an app inside Taskade, and makes the automation changes that the tools cannot make. When the server lists the tools, the plugin also copies an app kit, creates an automation Off and adds a step at its end. The plugin writes the request for Taskade EVE, and for a new app it gives you a link that fills in the request and starts nothing. You publish an app, choose who can use it, turn an automation On or Off (or let the skills do it with your yes), and connect a domain in Taskade. Taskade EVE can propose who can use the app.

## Links

- Documentation: [taskade.com/docs/mcp](https://www.taskade.com/docs/mcp)
- Support: [help.taskade.com](https://help.taskade.com/en/)
- Privacy policy: [taskade.com/privacy](https://www.taskade.com/privacy)
- Terms of service: [taskade.com/terms](https://www.taskade.com/terms)
- License: MIT
