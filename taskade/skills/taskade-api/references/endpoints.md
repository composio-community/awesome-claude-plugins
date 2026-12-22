# Taskade API endpoints, errors and webhook events

This file lists the main endpoints of each object, the error tables and the webhook events. The live specs hold the full list and the exact schema of each call:

- REST API v1: `https://www.taskade.com/api/documentation/v1/json`
- Action API v2: `https://www.taskade.com/api/documentation/v2/json`

When this file and a spec differ, the spec is correct. Read the spec before you write a call.

## REST API v1

Paths are relative to `https://www.taskade.com/api/v1`. The token goes in `Authorization: Bearer <token>`.

### Workspaces, folders and your projects

| Method | Path | What it does |
|---|---|---|
| `GET` | `/workspaces` | List the workspaces of the account |
| `GET` | `/workspaces/{workspaceId}/folders` | List the folders of a workspace |
| `POST` | `/workspaces/{workspaceId}/projects` | Create a project from Markdown: `contentType` `text/markdown` and `content` |
| `GET` | `/folders/{folderId}/projects` | List the projects of a folder. A workspace ID lists its home folder |
| `GET` | `/folders/{folderId}/agents` | List the agents of a folder (`page`, `limit`) |
| `POST` | `/folders/{folderId}/agents` | Create an agent: `name` and `data` |
| `POST` | `/folders/{folderId}/agent-generate` | Generate an agent from a description: `text` |
| `GET` | `/folders/{folderId}/medias` | List the media of a folder (`page`, `limit`) |
| `GET` | `/folders/{folderId}/project-templates` | List the project templates of a folder (`page`, `limit`) |
| `GET` | `/me/projects` | List your projects (`page`, `limit`, `sort` `viewed-asc` or `viewed-desc`) |

### Projects

| Method | Path | What it does |
|---|---|---|
| `GET` | `/projects/{projectId}` | Read a project. v1 has no project update or delete |
| `POST` | `/projects` | Create a project in a folder: `folderId`, `contentType` `text/markdown`, `content` |
| `POST` | `/projects/from-template` | Create a project from a template: `folderId`, `templateId` |
| `POST` | `/projects/{projectId}/copy` | Copy a project to a folder: `folderId`, `projectTitle` |
| `POST` | `/projects/{projectId}/complete` | Mark the project complete |
| `POST` | `/projects/{projectId}/restore` | Restore a completed project |
| `GET` | `/projects/{projectId}/members` | List the members (`page`, `limit`) |
| `GET` | `/projects/{projectId}/fields` | List the custom fields |
| `GET`, `PUT` | `/projects/{projectId}/shareLink` | Read the share link, or turn it on |
| `GET` | `/projects/{projectId}/blocks` | List the top-level blocks (`limit`, `after`, `before`) |
| `GET` | `/projects/{projectId}/tasks` | List the tasks (`limit`, `after`, `before`) |

### Tasks

Paths start with `/projects/{projectId}/tasks`.

| Method | Path | What it does |
|---|---|---|
| `POST` | The path itself | Create 1 to 20 tasks: `tasks`, each with `contentType`, `content`, `placement` and an optional `taskId` |
| `GET`, `PUT`, `DELETE` | `/{taskId}` | Read, change or delete one task. `PUT` takes `contentType` and `content` |
| `POST` | `/{taskId}/complete`, `/{taskId}/uncomplete` | Mark a task done or open |
| `PUT` | `/{taskId}/move` | Move a task: `target` with `taskId` and `position` |
| `GET`, `PUT` | `/{taskId}/assignees` | Read or set the assignees: `handles` |
| `DELETE` | `/{taskId}/assignees/{assigneeHandle}` | Remove one assignee |
| `GET`, `PUT`, `DELETE` | `/{taskId}/date` | Read, set or remove the date: `start` and an optional `end`, each with `date`, `time` and `timezone` |
| `GET`, `PUT`, `DELETE` | `/{taskId}/note` | Read, set or remove the note: `type` and `value` |
| `GET` | `/{taskId}/fields` | Read each field value of a task |
| `GET`, `PUT`, `DELETE` | `/{taskId}/fields/{fieldId}` | Read, set or remove one field value: `value` |

- A Select field takes an option ID, not its label. Read the options from `/projects/{projectId}/fields`.
- Send digits for a text field as a JSON string, for example `"01234"`.
- The API never returns the value of a Password field.
- Each assignee handle must belong to a person who can open the project. Else the call returns `400`.

### Agents, media and bundles

| Method | Path | What it does |
|---|---|---|
| `GET`, `PATCH`, `DELETE` | `/agents/{agentId}` | Read, change or delete an agent |
| `PUT` | `/agents/{agentId}/publicAccess` | Make an agent public |
| `GET`, `PATCH` | `/agents/{agentId}/public-agent` | Read or change the public agent settings |
| `POST` | `/agents/{agentId}/knowledge/project`, `/agents/{agentId}/knowledge/media` | Add a project (`projectId`) or a media file (`mediaId`) to the knowledge |
| `DELETE` | `/agents/{agentId}/knowledge/project/{projectId}`, `/agents/{agentId}/knowledge/media/{mediaId}` | Remove them from the knowledge |
| `GET` | `/agents/{agentId}/convos`, `/agents/{agentId}/convos/{convoId}` | List the conversations (`page`, `limit`), or read one |
| `GET` | `/public-agents/{publicAgentId}` | Read a public agent by its public ID |
| `GET`, `DELETE` | `/medias/{mediaId}` | Read or delete a media file |
| `GET` | `/medias/{mediaId}/download` | Download one media file |
| `GET` | `/medias/spaces/{spaceId}/download` | Download the media of a space as a ZIP file |
| `POST` | `/medias/spaces/{spaceId}/upload` | Upload a file as the raw body, with `filename` in the query |
| `GET` | `/bundles/{spaceId}/export`, `/bundles/{spaceId}/export/zip` | Export a space as JSON, or as a ZIP or `.tsk` file (`format`) |
| `POST` | `/bundles/{workspaceId}/import`, `/bundles/{workspaceId}/import/zip` | Import a bundle into a workspace |

A bundle export needs the Pro plan or higher. Below it, the call returns `402` with `"featureId": "space.bundle.export"`.

## Action API v2

The base URL is `https://www.taskade.com/api/v2`. Each operation is a `POST` with a JSON body to `/{operation}`, unless the list shows another method.

| Group | Operations |
|---|---|
| Workspaces and structure | `listSpaces`, `listFolders`, `listMyProjects`, `listTemplates`, `listMedia` |
| Projects | `listProjects`, `getProject`, `createProject`, `createProjectFromTemplate`, `copyProject`, `completeProject`, `restoreProject`, `archiveProject`, `renameProject`, `exportProject`, `listBlocks`, `listFields`, `setField`, `listProjectMembers`, `getShareLink`, `enableShareLink` |
| Tasks, content | `listTasks`, `createTask`, `updateTask`, `deleteTask`, `moveTask`, `completeTask`, `uncompleteTask` |
| Tasks, metadata | `assignTask`, `unassignTask`, `setTaskDate`, `deleteTaskDate`, `setTaskNote`, `deleteTaskNote`, `setTaskFieldValue`, `deleteTaskFieldValue` |
| Agents | `listAgents`, `getAgent`, `createAgent`, `updateAgent`, `deleteAgent`, `promptAgent`, `generateAgent`, `listConversations`, `getConversation` |
| Agent knowledge and public access | `addKnowledgeProject`, `removeKnowledgeProject`, `addKnowledgeMedia`, `removeKnowledgeMedia`, `enablePublicAgentAccess`, `getPublicAgent`, `updatePublicAgent` |
| Media | `uploadMedia`, `getMedia`, `deleteMedia`, `GET /media/{mediaId}/content`, `GET /media/spaces/{spaceId}/content` |
| Bundles | `exportBundle`, `importBundle`, `importBundleZip`, `GET /bundles/{spaceId}/export/zip` |
| Webhooks | `POST /webhooks`, `GET /webhooks`, `GET /webhooks/{id}`, `DELETE /webhooks/{id}` |

The bodies of the calls that the workflows use:

| Operation | Body |
|---|---|
| `listSpaces` | `{}`, or `{ "filterBy": { "name": { "operator": "contains", "value": "Marketing" } } }` |
| `listFolders` | `{ spaceId }` |
| `listProjects` | `{ spaceId, completed? }` |
| `createProject` | `{ spaceId, contentType: "text/markdown", content, view? }`. `view` is `list`, `table`, `board`, `calendar` or `mindmap` |
| `listTasks` | `{ projectId, limit?, after?, before?, completed?, fields?, filter?, taskIds? }` |
| `createTask` | `{ projectId, tasks }`, 1 to 20 tasks |
| `listAgents` | `{ spaceId, filterBy? }` |
| `promptAgent` | `{ spaceId, agentId, prompt }`. The answer is in `summary` |
| `listConversations` | `{ agentId, limit?, page? }` |
| `getConversation` | `{ agentId, convoId, includeTranscript? }` |

- `listTasks` with `fields: true` gives each task its field values in `fields`, keyed by field name, and the reply has `fieldIds`. Password, Assign and Media fields are left out.
- `listTasks` with `filter` keeps the rows that match, keyed by field name or `text`, for example `{ "Value": { "$gte": 5000 } }`. A filter has at most 20 conditions and 3 levels of `$and` and `$or`. The spec lists each operator.
- `listTasks` with `taskIds` returns only those tasks, at most 100.
- `setTaskFieldValue` on a Select field takes the option ID from `listFields`, not the label.
- `setTaskDate` with no time zone uses the time zone of the calling user.
- `assignTask` adds handles and unassigns nobody. Each handle must belong to a member of the project or of its workspace.
- `completeTask` on a recurring task moves its due date forward. `item.recurred` says which change occurred.
- `uploadMedia` takes the file as the raw body, with `spaceId` and `filename` in the query, at most 25 MB. `importBundleZip` takes the file as the raw body, with `workspaceId` in the query, at most 50 MB.
- `createProject` content over 500,000 characters returns `413` with `"code": "PAYLOAD_TOO_LARGE"`.

## API errors

Each error body has `ok: false`, `message`, `code` and `statusMessage`, and a plan error can add `featureId`.

| `code` | Status | Retry | Fix |
|---|---|---|---|
| `FST_ERR_VALIDATION` | 400 | No | Read `message`, fix each field that it names, and send the request again |
| `FST_ERR_CTP_EMPTY_JSON_BODY` | 400 | No | The request has `Content-Type: application/json` and no body. Send a JSON body, `{}` for a v2 operation with no field. For a v1 call with no body, leave out the header |
| `BAD_REQUEST` | 400 | No | Read `message`, and correct the request body |
| `UNAUTHORIZED` | 401 | No | Send `Authorization: Bearer $TASKADE_TOKEN`, or refresh the OAuth access token |
| `PAYMENT_REQUIRED` | 402 | No | The plan does not include the call. `featureId` names the missing entitlement |
| `FORBIDDEN` | 403 | No | Use an account with the correct role in that workspace |
| `NOT_FOUND` | 404 | No | Check the ID, and the access of the account to the item |
| `PAYLOAD_TOO_LARGE` | 413 | No | Split the content into smaller calls |
| `TOO_MANY_REQUESTS` | 429 | Yes | Wait the seconds of `Retry-After`, then retry |
| `TOO_MANY_REQUESTS` with `"featureId": "mcp.call.limit.daily"` | 429 | After the reset | The daily limit of a personal access token on a Free workspace. Wait for the reset that `message` names, or the owner upgrades the plan |
| Any, with a `5xx` status | 5xx | A read only | Retry a read at most 3 times, with backoff. After a write or `promptAgent`, read the item before you send the call again, because the call can be complete |

## OAuth token endpoint errors

The token endpoint answers `400` with an RFC 6749 body:

```json
{ "error": "invalid_grant", "error_description": "Grant not found" }
```

| Message | Cause | Fix |
|---|---|---|
| "Grant not found" | The code is wrong, expired, used, or sent with another redirect URI | Start the authorize step again. Send the same redirect URI in both steps |
| "Missing code_verifier" | The token request has no verifier | Send the verifier that made the challenge |
| "Invalid code_verifier" | The verifier does not match the challenge | Keep the verifier of the authorize step, and send it with no change |
| "Invalid code_challenge_method" | The authorize request used a method other than `S256` | Send code_challenge_method=S256 |
| "Invalid client credentials" | A confidential app sent no client secret, or a wrong one | Send the client secret on the code exchange and on each refresh |
| "Refresh token not found" | The refresh token is wrong, or a newer one replaced it | Use the newest refresh token. If it is lost, send the user through the authorize step again |
| "Cannot create more than 5 personal access tokens." | The account has 5 tokens | Revoke a token that is not in use |

## Webhook events

Register with `POST /api/v2/webhooks`: `targetUrl` (HTTPS, at most 2,048 characters after URL encoding), `events` (at least one) and `spaceIds` (at most 100, empty for each workspace). The response holds `webhook` and `secret`. Taskade shows the secret once.

The body of a delivery is the object of the event, with no envelope and no event name:

| Event | Top-level fields |
|---|---|
| `task.due` | `spaceName`, `spaceId`, `projectName`, `projectId`, `id`, `text`, `isCompleted`, `assignees`, `taskStartDate`, `taskStartTime`, `taskStartTimezone`, `taskEndDate`, `taskEndTime`, `taskEndTimezone` |
| `task.assigned` | `projectName`, `projectId`, `assignerName`, `assignedNodes` (each with `nodeId`, `nodeText`, `isCompleted`, `assignees`), and `nodes`, a copy of `assignedNodes` |
| `comment.created` | `projectName`, `projectId`, `nodeId`, `nodeText`, `commenterDisplayName`, `commenterHandle`, `commentBody`, `commentBodyType`, `assignees`, `mentionedHandles` |
| `project.created` | `spaceName`, `spaceId`, `projectName`, `projectId`, `creatorName` |
| `project.assigned` | `spaceName`, `spaceId`, `projectName`, `projectId`, `assignerName`, `assigneeName`, `assigneeId` |
| `project.joined` | `spaceId`, `projectName`, `projectId`, `joinerName`, `joinerUserId` |

The signature headers of each delivery:

| Header | Value |
|---|---|
| `X-Taskade-Signature` | `sha256=<hex>`, the HMAC-SHA256 of the raw body, keyed with the secret. It does not stop a replay |
| `X-Taskade-Timestamp` | The send time, in unix seconds |
| `X-Taskade-Signature-V2` | `sha256=<hex>`, the HMAC-SHA256 of `<timestamp>.<raw body>`, keyed with the secret. Verify this one |

Registration errors:

| Message | Fix |
|---|---|
| "Webhooks require a Pro plan or higher." (`402`) | Upgrade to Pro or higher |
| "User must be verified." (`403`) | Verify the email address of the account, then register again |
| "url must use https" | Serve the endpoint over HTTPS |
| `"code": "FST_ERR_VALIDATION"` | An event name is not in the list, or a field is missing. Read `message` |
| "A webhook for this URL already exists." | Delete the old registration, or use another URL |
| "Webhook limit reached (max 100 per account)." | Delete the registrations that are not in use |

`DELETE /webhooks/{id}` returns `{ "ok": true, "deleted": <boolean> }` with status `200`. `deleted` is false when no webhook has that ID. A lower plan can always delete its webhooks.

## Start an automation

A Taskade automation with a webhook trigger starts when your code sends a `POST` to its URL. This needs the Pro plan or higher on the workspace. Else the call returns `402`, and the automation does not run.

- The owner adds the trigger in Taskade and copies the URL. It has the form `https://www.taskade.com/webhooks/flow/<automation-id>/sync`, and it does not change.
- The owner picks a check in **Verify requests**: None, Bearer token, Stripe signature, PayPal signature or HMAC-SHA256 signature. With None, anyone with the URL can start the automation.
- With Bearer token, Taskade makes the token when the owner turns the automation on. This webhook token is not `TASKADE_TOKEN`, and it works for this one automation only.
- With HMAC-SHA256 signature, send `X-Taskade-Timestamp` and `X-Taskade-Signature-V2` (`sha256=` and the hex HMAC-SHA256 of `<timestamp>.<raw body>`). The raw body has at most 1 MB, and the timestamp must be within 5 minutes of the Taskade clock.
- The URL takes `application/json`, `multipart/form-data` or `application/x-www-form-urlencoded`. A JSON body larger than about 1.1 MB returns `413`.
- When the automation has a **Webhook Response** output, the call waits for the run and returns that response. Else Taskade returns `200` with an empty body.

```bash
curl -s -X POST "$WEBHOOK_URL" \
  -H "Authorization: Bearer $WEBHOOK_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"event": "form_submitted", "name": "Jane Doe"}'
```

A wrong or missing token returns `401` with the message "Invalid or missing webhook authorization token".
