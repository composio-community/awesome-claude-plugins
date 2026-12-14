# Collect Sales Navigator results and resume interrupted runs

Use the verified search URL, exact workspace and app ID, and the requested
scope. Keep the search filters fixed. Capture all visible requested pages when
the user asks for all results. Keep the search observation separate from
collection and a subsequent CRM import.

Use the ChatGPT cloud browser first, then the ChatGPT in-app browser. Check
whether the allowed browser exposes documented network inspection. When
available, read only the responses already loaded by normal UI navigation.
Identify the lead-search response by its verified filter expression, successful
status, offset and size. Wait for the response to finish before reading it.
Keep cookies, request headers, session parameters and authenticated command
exports out of artifacts. Use the UI's Next control. Stop at an access
challenge or rate limit. If network inspection is unavailable, report that
capability gap and use a supported UI collection path when authorized.

Checkpoint each verified page before moving on. Keep a private manifest with
the workspace app ID, search URL without transient tracking, observation time,
response offset, actual row count and any source-reported total. Resume from
the first missing offset using the same search and scope. Reconcile contiguous
coverage, source caps and any count changes before declaring completion.
A plus-label is a lower bound, and a bounded shortlist covers only its
observed pages.

For an authorized CRM import, freeze the workspace baseline, exclude reference
identities and records restricted from sharing, and deduplicate by exact source
identity. Hold ambiguous identities or employers for review. Save through the
supported IndieCRM import workflow, verify the saved batch, and recover
available photos and company logos separately. Report observed coverage,
new/reused/held records and any remaining gaps. Close temporary browser tabs.

When the local IndieCRM skill is available, its Sales Navigator
collection reference contains the detailed checkpoint format, preparation
helpers and local CLI recovery steps. The browser and workspace authorization
rules apply to both hosts.
