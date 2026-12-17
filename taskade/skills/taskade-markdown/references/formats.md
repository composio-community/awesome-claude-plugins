# Markdown that `create_project` accepts

`create_project` reads its `content` as Markdown and makes the rows of the new project from it. Each rule below shows a WRONG input, what Taskade makes of it, and the CORRECT input. The **Markdown** import in the Taskade app follows the same rules. `create_task` and a paste into the List view follow other rules for some blocks.

## 1. Start with one `# Title` line

WRONG:

```markdown
Website launch

- Buy the domain
```

The project gets an empty name, and "Website launch" becomes a row.

CORRECT:

```markdown
# Website launch

- Buy the domain
```

When the first line is a `#` heading, it becomes the project name. A setext title (`Website launch` over a line of `=`) works too. With no such heading, the `title` of the front matter is the name.

## 2. Use `#` only for the title

WRONG:

```markdown
# Website launch

## Before launch
- Buy the domain

# Launch day
- Publish the site

## After launch
- Send the email
```

"Launch day" becomes a heading row, and each row after it nests under it, "After launch" included.

CORRECT:

```markdown
# Website launch

## Before launch
- Buy the domain

## Launch day
- Publish the site

## After launch
- Send the email
```

## 3. Use a deeper heading for a section inside a section

WRONG:

```markdown
# Website launch

## Copy
## Home page
- Write the hero text
```

A heading holds the rows after it, up to the next heading of the same or a higher level. So "Home page" is a row next to "Copy", not under it.

CORRECT:

```markdown
# Website launch

## Copy
### Home page
- Write the hero text
```

A `###` to `######` heading keeps its level, and the rows after it nest under it.

## 4. Make each row a list item

WRONG:

```markdown
# Errands
Buy milk
Call the bank
```

Lines next to each other join into one row: "Buy milk Call the bank".

CORRECT:

```markdown
# Errands
- Buy milk
- Call the bank
```

A blank line between two lines of text also makes two rows. `*` and `+` make the same bullet rows as `-`. A blank line between list items changes nothing.

## 5. Nest a row with a list item, not with a line of text

WRONG:

```markdown
# Shopping

Dairy
- Eggs
- Milk
```

"Dairy" is a row, and "Eggs" and "Milk" are rows next to it, not under it.

CORRECT:

```markdown
# Shopping

- Dairy
  - Eggs
  - Milk
```

## 6. Put a detail in a sub-item

WRONG:

```markdown
# Venue

- Call the venue
  Ask about parking
```

A second line inside a list item joins the text of the item: "Call the venue Ask about parking". A line break with two trailing spaces does the same inside an item.

CORRECT:

```markdown
# Venue

- Call the venue
  - Ask about parking
```

For a note on the row, use a quote (rule 11).

## 7. Indent a sub-item 3 spaces under `1.`

WRONG:

```markdown
# Launch

1. Publish the site
  - Check the links
```

Two spaces under `1.` do not nest: "Check the links" becomes a row next to "Publish the site".

CORRECT:

```markdown
# Launch

1. Publish the site
   - Check the links
- Send the email
  - Attach the press kit
```

Under `-`, 2 spaces nest a sub-item. Under `1.`, the sub-item needs 3 spaces, the width of `1. `.

## 8. Write a checkbox only with `-`

WRONG:

```markdown
# Launch

1. [ ] Publish the site
2. [x] Buy the domain
```

A numbered item stays a numbered row with no checkbox. `[x]` marks the numbered row as done.

CORRECT:

```markdown
# Launch

- [ ] Publish the site
- [x] Buy the domain
```

To keep the numbers, put the checkboxes under a numbered row, indented 3 spaces.

## 9. Mark a done row with `[x]`

WRONG:

```markdown
# Launch

- [ ] Buy the ~~old~~ new domain
```

A strike inside a row only removes the strike style. The row stays open.

CORRECT:

```markdown
# Launch

- [x] Buy the new domain
```

A row whose text starts with `~~` is a done row too, and the strike style goes.

## 10. Send the Markdown with no code fence around it

WRONG:

````markdown
```markdown
# Launch
- Buy the domain
```
````

`create_project` takes off this one fence. A paste and `create_task` do not: each line inside becomes a plain row with its `#` or `-` as text.

CORRECT:

```markdown
# Launch
- Buy the domain
```

A code block inside the file also becomes one plain row for each line of code.

## 11. Put a note in a quote right under its row

WRONG:

```markdown
# Venue

- Call the venue

> Ask about parking
```

After a blank line, a quote is a row of its own: a quote row next to "Call the venue".

CORRECT:

```markdown
# Venue

- Call the venue
  > Ask about parking
```

On the next line, indented like the text of its row, the quote is the note of that row. The same holds for a line of text and a heading, with no indent. `create_task` and a paste make no note: there, the quote joins the text of the list item. Use `set_task_note` after `create_task`.

## 12. Write a list, not a table

WRONG:

```markdown
# Stock

| Item | Count |
|---|---|
| Eggs | 12 |
```

Each table row becomes one plain row of the cell text, the header row included: "Item Count", "Eggs 12".

CORRECT:

```markdown
# Stock

- Eggs, 12 left
- Milk, 1 left
```

For real columns, declare each field in a `fields:` block at the top of the file, and put the values at the end of each row:

```markdown
---
fields:
  - name: Count
    type: number
  - name: Status
    type: select
    options: [In stock, Low]
---
# Stock

- Eggs [Count:: 12] [Status:: In stock]
- Milk [Count:: 1] [Status:: Low]
```

The field types are `string`, `number`, `boolean`, `select`, `rating`, `datetime`, `daterange`, `event` and `assign`. A name that is not in the block stays text in the row. A select value that is not in `options` is lost, and `warnings` lists it.

## 13. Write dates and people in brackets at the end of the row

WRONG:

```markdown
# Rent

- [ ] Pay the rent 2026-12-31 @sam
```

The date and the mention stay plain text in the row. The row gets no due date and no assignee.

CORRECT:

```markdown
# Rent

- [ ] Pay the rent [due:: 2026-12-31] [assignee:: sam]
```

- A range: `[start:: 2026-12-18] [due:: 2026-12-20]`
- A time: `[due:: 2026-12-20T15:00:00+07:00] [timezone:: Asia/Jakarta]`
- A repeat: `[due:: 2026-12-20] [repeat:: RRULE:FREQ=WEEKLY]`
- Two people: one bracket for each, with the handle or the email of a workspace member

A bracket in the middle of the line stays text. One call takes at most 500 dates and assignees, and it refuses a larger file whole. `create_task` and a paste keep the brackets as text: use `set_task_date` and `assign_task` there.

## What the import drops

- Each front matter key other than `title` and `fields`
- A `---` rule
- A block of HTML on its own lines
- A footnote and its note
- The style of inline code and of a code block

## Checklist

Before you call `create_project`:

1. The first line is the title, as `# Title` or as a setext title, and no other line starts with `# `.
2. Each section that holds rows is a `##` to `######` heading. A section inside a section has a deeper heading.
3. Each row is a list item.
4. A sub-item has 2 spaces under `-` and 3 spaces under `1.`.
5. Each checkbox is `- [ ]` or `- [x]`.
6. The file has no code fence around it and no table.
7. Each date, person and field value is in brackets at the end of its row, and the `fields:` block names each field.
8. Each note is a quote on the line right under its row.

After the call, read `warnings`, then read the project with `read_project`. Make sure that the name, the row count, the nesting and the done boxes match the file.
