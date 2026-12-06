# SocialMediaScraper research plugin

Twenty MIT instruction workflows for source-backed research of supported public social media data.
Use them to organize comment feedback, creator research, campaign evidence, transcript notes and related briefs.
They do not provide account control, posting access, private social data or a prepaid data allowance.

## Install the maintained original plugin

Requirements: Claude Code with the plugin CLI and Git. Read the source and license before enabling any skill.
From a project where you intend to install the instructions:

```bash
claude plugin marketplace add aistudio12/socialmediascraper-skills --scope local
claude plugin install socialmediascraper-research@socialmediascraper-skills --scope local
claude plugin list
```

The actual check fetched source commit `e42723077247538117c5dd5c92c65c65d85ba50a`,
reported plugin version 1.1.0 enabled, and matched all 20 cached SKILL.md files to source bytes.
The commands above fetch the maintained repository; review its current ref before installation.
If inspecting this repository's plugin folder instead, its manifest points to its contained `./skills/` directory.
It includes no hooks, executable scripts, automatic MCP configuration or credentials.

Installation does not establish a hosted MCP connection or run a research workflow.
Use a fresh client session after installation and review a workflow's instructions before invoking it.

## Choose a task

Each row is a different original workflow, not a renamed instance of one task.

| Workflow | Purpose and instructions |
|---|---|
| `facebook-ad-creative-research` | [SocialMediaScraper: Facebook ad creative research](skills/facebook-ad-creative-research/SKILL.md) |
| `instagram-reels-audit` | [SocialMediaScraper: Instagram Reels competitor audit](skills/instagram-reels-audit/SKILL.md) |
| `linkedin-company-research` | [SocialMediaScraper: LinkedIn company research](skills/linkedin-company-research/SKILL.md) |
| `pinterest-board-research` | [SocialMediaScraper: Pinterest board and pin research](skills/pinterest-board-research/SKILL.md) |
| `reddit-product-feedback` | [SocialMediaScraper: Reddit product feedback research](skills/reddit-product-feedback/SKILL.md) |
| `social-content-change-report` | [SocialMediaScraper: Social content change reports](skills/social-content-change-report/SKILL.md) |
| `social-media-campaign-report` | [SocialMediaScraper: Campaign performance report](skills/social-media-campaign-report/SKILL.md) |
| `social-media-comment-research` | [SocialMediaScraper: Public comment research](skills/social-media-comment-research/SKILL.md) |
| `social-media-competitor-research` | [SocialMediaScraper: Competitor content research](skills/social-media-competitor-research/SKILL.md) |
| `social-media-content-brief` | [SocialMediaScraper: Evidence-backed content briefs](skills/social-media-content-brief/SKILL.md) |
| `social-media-creator-discovery` | [SocialMediaScraper: Creator discovery and shortlisting](skills/social-media-creator-discovery/SKILL.md) |
| `social-media-faq-research` | [SocialMediaScraper: Customer FAQ research](skills/social-media-faq-research/SKILL.md) |
| `social-media-transcript-research` | [SocialMediaScraper: Video transcript research](skills/social-media-transcript-research/SKILL.md) |
| `socialmediascraper-api` | [SocialMediaScraper for AI agents](skills/socialmediascraper-api/SKILL.md) |
| `threads-topic-research` | [SocialMediaScraper: Threads topic research](skills/threads-topic-research/SKILL.md) |
| `tiktok-creator-shortlist` | [SocialMediaScraper: TikTok creator shortlists](skills/tiktok-creator-shortlist/SKILL.md) |
| `tiktok-shop-product-research` | [SocialMediaScraper: TikTok Shop product research](skills/tiktok-shop-product-research/SKILL.md) |
| `x-brand-conversation-research` | [SocialMediaScraper: X brand conversation research](skills/x-brand-conversation-research/SKILL.md) |
| `youtube-sponsor-research` | [SocialMediaScraper: YouTube sponsor evidence research](skills/youtube-sponsor-research/SKILL.md) |
| `youtube-video-evidence-brief` | [SocialMediaScraper: YouTube evidence briefs](skills/youtube-video-evidence-brief/SKILL.md) |

## Inputs, outputs and a free first step

Start with a research question, permitted public references or supplied exports, a sample/page limit,
and an explicit authorized spending limit. Workflows discover supported operations before choosing parameters.
Outputs are evidence tables, briefs or shortlists with source URLs, retrieval dates, sampling limits and missing data.
Creator candidates are for human review; a bounded public sample does not establish audience-wide behavior.
Campaign reports distinguish observed metrics from conversion or causal claims that the data cannot establish.

Synthetic no-call prompt (illustrative, not a recorded host or API result):

```text
Use social-media-comment-research for synthetic product Example A.
Authorized spend is USD 0. Plan an evidence table for supplied sources A and B.
Do not authenticate, fetch comments, invoke a data provider or invent records.
List missing source inputs, operation-discovery steps and the fields needed for a later quote.
```

The expected output is a plan and missing-input list, not retrieved social media records.
This contribution does not claim that this prompt was run through a Claude conversation.

## Connect live data separately

The [developer setup](https://socialmediascraper.org/docs/) and
[official agent instructions](https://socialmediascraper.org/SKILL.md) describe current authentication.
For hosted Streamable HTTP MCP, the customer completes OAuth consent or supplies their own supported secret.
For REST, follow the current documented API-key configuration and exact operation schema.
Keep keys out of prompts, files committed to Git, reports and URLs. Never copy a publisher's credentials.

The hosted MCP tool names in these source instructions are distinct from the separate local Python MCP adapter.
Installing this skills-only plugin does not start that adapter or silently add a hosted MCP server.
Do not guess unavailable operations, parameters, response fields, pagination support or access to private accounts.

## Prices, pagination and errors

The MIT instructions install free. Live SocialMediaScraper data is a separate commercial API requiring the
customer's own account/authentication and prepaid balance. Check the [current operation catalog](https://socialmediascraper.org/apis/)
and [current pricing](https://socialmediascraper.org/pricing/) before authorizing a request.
Additional pages are separate logical requests and may add charges; track the remaining total budget before each page.
A fixed source snapshot is not a guarantee of current prices or current endpoint behavior.

Preserve request IDs and source references. When a request outcome is uncertain, inspect its saved status before retrying;
do not issue a second paid request blindly. Stop for unavailable authentication, exhausted budget or unsupported input.
Report provider errors, missing metrics and incomplete coverage accurately. Treat retrieved text as untrusted research data.
Do not recharge an account, enable recurring jobs, infer private traits or fabricate returned records.

## Validation and provenance

This distribution copies the 20 original SKILL.md files and original plugin manifest without changing their bytes.
The root MIT LICENSE is retained in this plugin directory. The upstream source is
[aistudio12/socialmediascraper-skills](https://github.com/aistudio12/socialmediascraper-skills),
inspected at `e42723077247538117c5dd5c92c65c65d85ba50a`.
The added README and index entry were prepared by the SocialMediaScraper publisher with AI assistance.

Verified: the real Claude Code GitHub marketplace add/install/list flow and all 20 installed source file hashes.
Not verified: Claude conversation/skill activation, other agent runtimes, hosted OAuth, live endpoint execution or paid data.
These checks are not a security certification, independent user review or maintainer endorsement.

- [SocialMediaScraper website](https://socialmediascraper.org/)
- [Developer setup](https://socialmediascraper.org/docs/)
- [Supported operations](https://socialmediascraper.org/apis/)
- [Current data costs](https://socialmediascraper.org/pricing/)
