---
name: taskade-markdown
description: Write a Markdown or CSV file that Taskade reads as a clean project. It needs no account. Use when the user asks for a checklist or outline "for Taskade", wants to move notes from another app into Taskade, or asks which Markdown Taskade keeps. Not for exporting a Taskade project (use taskade).
---

# Write Markdown for Taskade

Taskade reads Markdown into a project. Each list item becomes a row, and rows nest under their heading or parent item. Write only what survives the import, then give the user the steps in "Import it".

## Requirements

- Write the file: nothing. No account, no connection.
- Bring it in: a Taskade account. The **Markdown** import, the paste path and the **Import CSV** tab work on any plan and use no AI credits.

## What Taskade makes

| You write | Taskade makes |
|---|---|
| `# Title` as the first line | The project name with `create_project`. A heading row when you paste. |
| `#` to `######` headings | Heading rows that keep their level. The lines below nest under them, up to the next heading of the same or a higher level. |
| `- item`, indented `- sub` | Bullet rows, nested |
| `1. item` | Numbered rows |
| `- [ ] task`, `- [x] task` | Checkbox rows, open or done |
| `**bold**`, `*italic*`, `[text](url)`, a bare URL | The same style or link |
| `#word` inside a row | Text that Taskade shows as a tag |
| `~~text~~` at the start of a row | A done row. The strike style goes. |
| Table | One plain row for each table row, header included |
| Code block, `` `code` `` | Plain rows or plain text, no code style |
| `> quote` | After a blank line, a quote row. On the line right under a row, the note of that row with `create_project` and **Markdown** import. In a paste, such a quote joins a list item. |
| `![alt](url)` | A link with the alt text. The picture does not import. |
| Front matter | `title` and `fields` with `create_project` and **Markdown** import, nothing in a paste |
| `[due:: 2026-12-20]`, `[assignee:: sam]` at the end of a row | The due date and the assignee with `create_project` and **Markdown** import, plain text in a paste |
| `---` rule, HTML, footnotes | Nothing |

```markdown
# Website launch

## Before launch
- [ ] Write the home page copy #content
  - [ ] Hero section
  - [ ] Pricing section
- [x] Buy the domain
- [ ] Test on a phone with the [QA list](https://example.com/qa)

## Launch day
1. Publish the site
2. Send the announcement email
```

## Import it

**Markdown** import (keeps the most: notes, dates, assignees and fields too):

1. Click **+** next to Projects, then **Import**.
2. Under "Or import from", click **Markdown**.
3. Paste the text or pick the `.md` file. If Taskade lists parts that it cannot import, read the list first.
4. Click **Import**. It uses no AI credits.

Paste (into a project that is open):

1. In the Taskade sidebar, click **+** next to Projects, then **Start Blank**.
2. Copy the Markdown as raw text from a plain text editor.
3. Click an empty row in the List view and paste.

CSV (for columns):

1. Click **+** next to Projects, then **Import**, then the **Import CSV** tab.
2. Drop the `.csv` file.
3. Click the header of the column that holds the row names. It becomes the **Primary** column.
4. Click the gear on each other column to set its **Column Type**: Text, Select or Number.
5. Click **Import**. The project opens in the Table view, named after the file.

The **Import with AI** tab also takes `.md` files and **Paste Text & Markdown**. An AI model rewrites the text first, and the import uses AI credits.

## With a connection

- `create_project` and `create_task` come from the hosted Taskade MCP server, which works on every Taskade plan, Free included. With no Taskade tools in your tool list, the import steps above do the job.
- `create_project` takes a `spaceId` and the Markdown as `content`. It returns the new project id and `warnings`, the parts that it did not keep. Pass `view` (`list`, `table`, `board`, `calendar` or `mindmap`) to open the project in that view.
- To add Markdown under an existing project, use `create_task`. It reads each task's content as Markdown by default. One call takes at most 20 tasks. For a full file, use `create_project`.
- When the description of `create_project` says that the Markdown sets no field, date or note, the server has the old import. Write no brackets, no `fields:` block and no note. After the call, use `set_field` for each field and `set_task_field_value` for each value, then `set_task_date`, `assign_task` and `set_task_note`. `set_field` makes only text, number, date and select fields: name each value of another field type to the user.

## Known problems

Before you call `create_project`, read `references/formats.md`. It gives a WRONG and a CORRECT example for each rule of `create_project`, and a checklist.

- With `create_project`, lines next to each other join into one row. A paste makes each line its own row. Use list items to be safe.
- Do not wrap the file in a ```` ```markdown ```` fence. A paste turns each line of the fence into a plain row.
- Copy raw text, not a rendered preview. Taskade reads formatted text as HTML, not as Markdown.
- `# word` with a space is a heading. Write a tag as `#word`.
- Dates, assignees and custom fields come in only in the bracket form of `references/formats.md`, and only with `create_project` or **Markdown** import. `create_task` and a paste keep the brackets as text. A plain date or an `@name` stays text everywhere. A CSV brings in Text, Select and Number columns.
- A CSV can hold 5,000 rows and 5 MB at most. Each column that you do not set becomes a Text field.

## Check

- After an import or a paste, compare the rows, the nesting and the done boxes with the file.
- After `create_project`, read `warnings`, then call `read_project` on the new id. Make sure that the name, the row count and the checkbox states match the file. The `# Title` line is the project name, not a row.
- After `create_task`, call `read_project`, and make sure that each new row is there.

## Scope

- Rows with duplicate checks and field values in an existing project: use `taskade-spreadsheet-to-app`.
- A new app with data, agents and automations: use `taskade-build-app`.
- This skill does not change or delete rows that exist.
