---
name: fal-itemized-human-review
description: Build a temporary HTML review page where the user judges a text artifact item by item with a binary decision and a one-line note. Then apply the returned decisions. Useful when the user wants fine-grained control over adopting, removing, or adjusting individual sentences or list items in a document or plan.
---

# Itemized human review

This skill supports fine-grained manual review by the user. Divide a text artifact into items, render them in a temporary HTML page, and apply the user's returned decisions back to the artifact.

The user reads and judges each item in isolation from the rest.

## Items

An item is the smallest passage the user can accept or reject without simultaneously deciding on another passage. List items are typical units, and standalone sentences within a paragraph also qualify when decidable alone. Whenever removing one coupled statement would leave the remaining statement broken or nonsensical, keep the coupled statements together in one item.

Give any item that overlaps with or depends on another item an agent note citing the other item's ID. The user then sees the relation before deciding.

Partition the artifact exhaustively. Every sentence or line, including transitional prose between lists, belongs to exactly one item.

## Content of each item

- A stable ID that stays fixed throughout the review (such as `A12`), prefixed with a per-file letter when reviewing multiple files at once.
- The item's original location when generated, such as section heading and line number.
- The original text, quoted verbatim.
- A one-sentence summary in the user's language stating what the item says.
- An optional agent note included only when it aids judgment, such as a note citing the IDs of overlapping or dependent items.
- A binary decision control.
- A single-line text input for a user note.

At the top of the page, state what the binary options mean (such as keep or remove, or adopt or reject). Default every item to whichever option leaves the artifact unchanged. Users enter partial edits, rewordings, or questions in the note field whenever the binary choice is too coarse.

## The page

Build a self-contained HTML file with no external assets, legible in both light and dark color schemes. Define all items in one JavaScript array, render them from it, and visually mark any item whose decision differs from the default.

Store decisions and notes in `localStorage` under a key containing the filename, so the user can resume later without key collisions with other review pages.

Render the output as plain text inside a read-only text area paired with a copy-to-clipboard button. Line 1 names the HTML file so that the returned output can be matched to the page. Subsequent lines list only items with a changed decision or a note, one per line, in this format.

```text
<ID>: <decision> / <note>
```

Items whose decision stayed at the default while receiving a note still display that unchanged decision before the slash.

After writing the file, check that the script parses (for example, by extracting it and running `node --check`). Also confirm that the rendered item count matches your division.

## Saving and delivering the page

If the user requested a path, save the HTML file at that path. Otherwise, save it in the current working directory.

In your reply, state the path, the binary options' meaning, and how to return results (pasting the copied text into chat). Briefly summarize how you divided the artifact into items, and highlight any overlaps or dependencies recorded in agent notes.

## Applying the result

Treat the pasted output lines as direct user instructions keyed by item ID. Match each item back to the artifact by its verbatim original text rather than line numbers, which may have shifted since the page was generated. If an edited artifact no longer contains an item's verbatim text, report that item rather than guessing its new location or wording.

Apply binary decisions without a note directly. Execute user notes as edit instructions scoped to that item. If a note leaves the intended edit ambiguous, ask the user about that specific item, and apply all clear items immediately.

Once the user accepts the updated artifact, offer to delete the temporary HTML file. Remove it only after explicit user confirmation.
