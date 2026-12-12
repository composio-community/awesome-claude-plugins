# Markdown that `create_project` accepts

`create_project` reads its `content` as Markdown and makes the rows of the new project from it. Each rule below shows a WRONG input, what Taskade makes of it, and the CORRECT input. Paste into the List view follows other rules for some blocks, so these rules are for `create_project`.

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

When the first line is a `#` heading, it becomes the project name. A setext title (`Website launch` over a line of `=`) works too.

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

## 3. Use `##` for a section that holds rows

WRONG:

```markdown
# Website launch

### Copy
- Write the home page
```

A `###` to `######` heading becomes a bold row. Nothing nests under it, so "Write the home page" is a row next to it.

CORRECT:

```markdown
# Website launch

## Copy
- Write the home page
```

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

A second line inside a list item, or a second paragraph, joins the text of the item: "Call the venue Ask about parking". A line break with two trailing spaces does the same inside an item.

CORRECT:

```markdown
# Venue

- Call the venue
  - Ask about parking
```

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

The fence lines go, and each line inside becomes a plain row with its `#` or `-` as text. The project gets an empty name.

CORRECT:

```markdown
# Launch
- Buy the domain
```

A code block inside the file also becomes one plain row for each line of code.

## 11. Write each link inline

WRONG:

```markdown
# Docs

- Read [the guide][guide]

[guide]: https://example.com/guide
```

The row loses the link and its text: "Read".

CORRECT:

```markdown
# Docs

- Read [the guide](https://example.com/guide)
```

A bare URL becomes a link too. `**bold**` and `*italic*` keep their style.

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

For real columns, write a CSV for the **Import CSV** tab (see the skill), or add a field after the import with `set_field`.

## 13. Set dates and people after the import

WRONG:

```markdown
# Rent

- [ ] Pay the rent 2026-12-31 @sam
```

The date and the mention stay plain text in the row. The row gets no due date and no assignee.

CORRECT:

```markdown
# Rent

- [ ] Pay the rent
```

After `create_project`, set the date with `set_task_date` and the person with `assign_task`.

## What the import drops

- Front matter at the top of the file
- A `---` rule
- A block of HTML on its own lines
- A footnote and its note

## Checklist

Before you call `create_project`:

1. The first line is the title, as `# Title` or as a setext title, and no other line starts with `# `.
2. Each section that holds rows is a `##` heading.
3. Each row is a list item.
4. A sub-item has 2 spaces under `-` and 3 spaces under `1.`.
5. Each checkbox is `- [ ]` or `- [x]`.
6. The file has no code fence around it, no table and no reference-style link.
7. No row holds a date or a person that the user expects as a field.

After the call, read the project with `read_project`. Make sure that the name, the row count, the nesting and the done boxes match the file.
