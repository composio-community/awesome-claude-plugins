---
name: sales-navigator-audience
description: Build and resume a verified Sales Navigator audience in IndieCRM using 1–3 CRM contacts or LinkedIn profile URLs as seeds, or a step-by-step filter interview with live observed result counts. Finalize the real search URL before a separate collection/import request.
---

# Build an IndieCRM Sales Navigator audience

Use this skill for audience design through the connected IndieCRM MCP tools.
This portable workflow
is owned by IndieCRM and needs no local skill path or Mac setup. It stores
planning evidence, not leads. Read [workflow and tool contract](references/workflow.md)
for examples, resume rules and collection boundaries, and [skill boundaries](references/skill-boundaries.md)
when choosing among overlapping workflows.

## Check executable product capabilities before starting

Inspect the host's actually callable tools, including its normal namespace
prefixes. Before creating a draft or changing source filters, require
`request_audience_filter_change`, `observe_audience_search` and
`finalize_audience`. Unverified seeds also require `verify_audience_seed`;
new drafts require `create_sales_navigator_audience` or the original start tool.
The server's `describe_tools` catalog is schema discovery, not evidence that a
tool is callable in this host.

If a required operation is missing, stop before any draft or browser mutation.
Use an available read tool to preserve/report the exact draft ID, revision,
pending request and last observation with its timestamp. Report a product
capability failure, not a finished test. Never substitute a local command-line tool, SDK,
raw API request, generic executor, another connector or a second draft. Do not
finish, reset or replay an existing pending request to hide this failure.
Resume the same draft only after the native product path is actually available.

Resolve the actual workspace app ID and exact product ID with `list_workspaces`
and `list_products`/`get_product`. Follow pagination. Do not confuse a workspace
UUID with its app/data-scope UUID or merge same-name products. Inspect live tool
schemas before calls. Keep source URLs and seed details private.


## Keep product choices grounded in saved records

Keep the chosen workspace/app and ongoing task across digressions, sign-in and
reconnects. Resume them without another workspace question unless the user
changes scope or access is lost. Retain an already selected exact product ID.

Before offering product choices, call `list_products` in that exact workspace
without a search filter and follow every `nextOffset` until null. Combine all
actual rows across pages; a partial page or filtered search is not the complete
inventory. Offer only the exact returned names together with their immutable
product IDs. Use `get_product` to inspect saved context when needed. Keep
same-name products as separate records, even when their names match exactly;
ask only the minimal distinguishing question if a choice remains necessary.

Context inferred from an email, reference person or company must be explicitly
labeled as an inference and kept separate from saved product choices. Never
turn an inferred service description into a product name or ID, present it as a
saved product, or create a product to make the inference appear real. For
example, correspondence about dashboard consulting does not establish a saved
product named Dashboard-/Power-BI-Beratung. Use actual inventory evidence;
example names are never default product choices.

## Choose one starting mode

- **Seeds / lookalike:** `start_sales_navigator_audience` with mode
  `seed_lookalike`, 1–3 distinct same-app `contactId` objects or observed
  `profileUrl` objects, a stable requestId and a short name. Saved CRM context
  is a starting point, not current source verification. Resolve and inspect each
  exact person in the permitted Sales Navigator UI; verify profile links,
  company/location/job context and own signed-in source account. Record each
  through `verify_audience_seed`. Never invent an
  opaque identity or infer a public profile URL from a Sales Navigator ID.
- **Interview:** start with mode `filter_interview` and no seeds. Ask one useful
  filter question at a time, using existing user instructions and reasonable
  explicitly labeled suggestions. Start with the audience's geography or
  business function when neither is known. Seller product features are not
  automatic buyer targeting. When the user delegates choices, make provisional
  evidence-based choices and explain them without demanding another interview.

### Company name from the person profile

Read the company name as an input from the verified LinkedIn **person/contact
profile**. The user need not supply or correct it. Inspect the visible company
field and current Experience roles, their dates/Present labels and actual company
links; preserve parallel current roles rather than choosing the first employer.
A title, historical email signature, seller product or saved CRM company is not
this input. Record the exact observed company in the `company` field of `verify_audience_seed`,
plus `companyProfileUrl` and `companyRoleDateLabel` when actually visible; explain
missing links or ambiguous roles in `evidence` without inventing them.

Use the returned `referenceInputs[seedIndex].companyName` for the next company
input. It comes from the verified person observation; each seed's `company` in `state`
may still be historical CRM context. Pass the observed name unchanged to a
company-name control when that step is intended; do not substitute the person's
job title or automatically add a Current job title filter. Use the visible
**Current company** field for a current employer.

- Start with the company link recorded on the person's profile. If it uses a
  public slug, follow that link in the permitted browser and use the actual
  numeric company ID from its visible Sales Navigator link or rendered page,
  when available. Never infer an ID from the company name.
- Type the exact company name and wait for the suggestions for that input.
  Inspect the rendered suggestion's link or stable company ID. When the host
  provides supported DevTools, passively observe the response triggered by
  typing and tie the candidate ID to the actual visible suggestion. Keep only
  the relevant company name and ID from that response.
- Choose Include or Exclude through the normal UI only when the suggestion
  matches the reference company ID or the exact company link. If the host
  cannot establish the match or cannot map it to a unique visible suggestion,
  preserve the pending step and report the specific missing evidence.
- After selection, confirm the active company pill and the company ID in the
  actual search URL. Reopen that full URL in the permitted browser and confirm
  the same company ID and inclusion or exclusion state before recording the
  observation. Use the refreshed visible result label from the reopened page.
Keep inferred company traits and broader audience filters separate from this
source input. If the source is unavailable, preserve the checkpoint and report
that source gap instead of asking the user to type a company the profile exposes.

Both modes use the same persisted draft and filter loop. A named reference such
as Buse is an input to one instance, never a requirement for the product flow.
No demo's geography, size, CXO level, activity or tenure is a default.

### Use country-level Location

Country is the most granular allowed Location for this audience workflow.
When deriving Location from a verified profile's city, metro or subnational
region, verify its country from source evidence and select the exact country
suggestion in Sales Navigator's Geography control. If the country is ambiguous,
leave Location unset and record the evidence gap. Keep this distinct from
company headquarters. Reopen the complete search URL and confirm the included
country, its actual facet ID and the refreshed result count. When replacing an
older subnational filter, preserve its observation and record the replacement,
rationale and before/after result counts in the draft.

## Test additional lookalike filters

A filter passes when the refreshed results still contain every verified
reference profile by its source identity. This is the pass criterion whether
the reference is the only match or other people also remain. Never rank, reject
or choose candidate filters by how many other people remain. A candidate is
unverified if the reference identity cannot be checked. Use
professional facets and keep names and direct profile IDs out of candidate
filters. Test each value against the same baseline before combining it. Use
the browser's supported JavaScript UI controls to group repeated operations
when available, and verify the selected filter and refreshed results each time.

Build the combination with the most distinct, professionally supported facets
you can verify. Start with the verified baseline, add passing facets one at a
time, and check the exact references after each refresh. If a new facet drops a
reference, restore the last passing combination and try supported alternatives.
Reopen the complete final URL and check both the filters and reference identities
again. Describe it as the largest verified combination among the tested facets.
Distinguish a source filter classification from an independently verified fact
when they differ. Revalidate the combination in each new search.

Profile text can suggest a candidate facet. Only a live result confirms how
Sales Navigator classifies the profile. Test function, industry, title,
headquarters, person location, total experience, company tenure, role tenure
and profile language separately. Suggestions shown outside applied results
do not count. Lead with which criteria kept the reference in the results.
In Voice, give the criterion and whether the reference remained in a complete
sentence. Give counts when asked or when measuring audience size. Keep observed
counts in MCP evidence. Reopen
the full URL for the intended combination and repeat the identity check before
saving the selected criteria in IndieCRM.

### Broaden a verified lookalike search

Start from the last verified combination. Clear temporary first and last name
filters and the reference's current employer when broadening beyond that company.
Current employer and company headquarters are separate filters. Preserve criteria
the user prioritizes, even if the source classification is imperfect. Change
one other criterion at a time, and record the observed count label and full URL.
When the result list grows, a reference absent from the first page is unverified,
not excluded. Save an explicitly selected broad search as observed with that
limitation. Count labels such as 1.5K+ are lower bounds, not coverage. Report
collection coverage separately and use the supported all-page continuation path.

## Change, observe, explain

### Continue from a chat without a browser

When the user authorizes a new cloud chat and the current session cannot
control the ChatGPT cloud browser, use the host's create-thread tool with
target `chatgptWorkCloud` where available. Keep the current conversation for
steering. Pass the exact workspace, product and draft IDs, revision, pending
request, last verified criteria and reference profiles, and the requested next
test. Continue the same draft. For exploratory tests, keep the saved criteria
and use a temporary browser tab.

Check that the new chat can control the browser, access the native IndieCRM
tools and open the authenticated Sales Navigator search. A thread creation
receipt alone only confirms setup was requested. If the cloud route is
unavailable or cannot perform the required action, try the ChatGPT in-app
browser in the background. Report the specific blocker after both routes
have been checked.


1. Discover available browser capabilities. Use ChatGPT cloud browser first,
   then ChatGPT in-app browser. Reuse a suitable source tab in the background;
   preserve focus and existing tabs. Native Chrome pairing is separate and
   never licenses launching Chrome/extensions. No cookies, tokens, native API
   headers or undocumented source endpoints. Pause only the step requiring a
   real login, consent or security challenge. Stop on source-account changes or
   rate limits; no metered fallback.
2. Call `request_audience_filter_change` with the specific addition/removal. This
   immediately invalidates the previous count, URL and final selection. Apply
   the change in the actual UI. Select the actual Include/Exclude suggestion;
   typing text is not a selected filter. Removing a filter differs from
   excluding its value. Use fresh controls, never recording coordinates.
3. Wait for refreshed results. Read the entire actual filter summary, complete
   page URL, visible result label and own source account URL. Record
   `observe_audience_search`, `observedAt`, `visibleFilterSummary` and count. Use `exact`
   for an actual exact count, `lower_bound` for labels such as `20K+`,
   `approximate` for an approximate source label, or `unknown` with null value
   when unavailable/loading. Never turn a plus-label into an exact total, copy
   an intermediate count, infer count from pagination, or fabricate an opaque
   filter ID. The tool parses the real URL into the saved spec; do not rebuild
   that URL from labels. A stored observation is not live now.
Keep the result list visible while tuning criteria where the host supports it.
During refresh, label the last verified results with their previous filters.
After each change show the active criteria. In seed mode, lead with reference
presence and keep before/after counts in the observation. In interview mode,
report the before/after counts.
In Voice, mention visible matches when they help decide the next filter.

4. In filter-interview mode, after **each actual filter change**, report the actual new label and its
   limitation, then the next useful choice. For example: “Function Legal now
   shows 1K+; exact total unavailable. Next narrow geography?” This is an example,
   not a live result. Keep the current state even for zero or unknown results;
   never silently broaden criteria to avoid zero. You can add and remove
   filters and revisit earlier choices.
5. For seed mode, remove temporary first/last-name lookup filters before the
   audience is finalized. Keep Function, job title and seniority distinct;
   geography and company headquarters distinct; and each tenure field distinct.
   Suggested facets are exploratory, not automatic selections. Derive useful
   common traits from verified seeds and explicit user intent; disagreement
   among seeds is an uncertainty to show, not a reason to invent one persona.
6. Once the intended audience is established, call `finalize_audience` with a
   concrete selectionBasis. This requires all seed observations, current source
   URL/filter spec and an observed count or count bound. Unknown counts and
   an empty global search cannot finalize. Verify the full URL opens the same
   filters in the permitted browser. This selection creates no research batch.

## Resume and collect separately

Use `get_sales_navigator_audience` with the exact appId/draftId; use paginated
`list_sales_navigator_audiences` if the ID was lost. Reuse requestId and identical
operationId/input after uncertain responses. Each mutation needs expectedRevision;
a conflict means reread, not overwrite. The persisted state contains product,
seeds, source account, current spec, pending change, real URL/count/timestamp,
selection and step receipts. A filter change always requires a fresh observation
and selection. Do not recreate a finished draft on restart.

Audience selection alone does not authorize collection. When a separate explicit
collection instruction already exists, quote it to `prepare_audience_collection`
with the selected revision, stable sessionId, actual permitted browser
capabilities and explicit limit (up to 25 for this bounded handoff). Do not invent
a provider from an incomplete request. The tool prepares; it does not collect.
Follow its scope-bound baseline, new/reused/held identity decisions and separate
normalized import digest requirements. Use `save-lead-research` for authorized
persistence and managed images. Batch completion automatically creates/reuses CRM
contacts, companies and list memberships; no pipeline deals or outreach. No new
eligible rows means no new batch. Existing lists are preserved after an audience
mistake. For larger or all-page collection, follow [collection and recovery](references/collection.md). It requires actual
coverage accounting; a bounded handoff never proves all-page completion.

Report the mode, draft ID/revision, final criteria, observed label and timestamp,
actual search link, selection state, and whether collection was merely prepared
or actually saved. Host observations remain host evidence, not independent
server verification. Close only temporary tabs created for this work when done.
