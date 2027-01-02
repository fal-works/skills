---
name: fal-whiteboard
description: Conduct a discussion with the user on a single draw.io diagram used as a shared whiteboard instead of a long Markdown document. Keep detailed commentary in chat. Includes a script that checks text density and board extent and exports PNG previews. Useful for design or planning discussions that cover multiple issues and for collaboratively developing conceptual models or architecture diagrams.
---

# Whiteboard discussion

This skill guides discussions with the user on a single draw.io diagram used as a shared whiteboard instead of a long Markdown document.

## Principle

Whenever a choice arises during the session, model your behavior on how colleagues collaborate in front of a physical whiteboard. Most specific rules in this skill follow directly from dividing work cleanly between board and speech. That division has two parts:

- The board stays fully visible to everyone at a glance, holding only concise labels and arrows. Settled points are erased or moved aside, and a cluttered board is reorganized so the whole picture stays clear.
- Spoken commentary points to shapes on the board and supplies nuance the board cannot hold, such as rationale and background history.

Here the draw.io diagram is the board and chat replies are the spoken commentary. Modeling the session on a physical whiteboard discussion excludes habits such as the following:

- Placing background detail on the board that the discussion does not need
- Restating in chat what the board already displays clearly
- Sending more explanation in one reply than the user can follow at once

Because you edit XML while the user sees the rendered canvas, run "Check after every update" after every edit to detect layout defects.

You may adapt any rule here or pass custom limits to the check script when a session benefits from it. State any adjustment and its reason briefly in chat.

## Relation to other instructions

General communication or approval rules (such as `CLAUDE.md` rules or output styles) usually assume prose-only chat. Adapt them to this split between board and chat. Whenever those general rules conflict with this skill, follow this skill.

## Board file

- Work in a single `.drawio` file. If the user did not specify a path, choose one and tell the user its full path.
- If an existing file uses compressed XML, re-save it uncompressed.
- Once the file exists, update it in place rather than recreating it. Before writing updates, read and preserve existing cell IDs and the positions to which the user moved shapes.

## Text and layout

Choose visual layout and colors to fit the topic. Follow these constraints for text and layout:

- Match the human language of the discussion on the board.
- Keep `fontSize` at `12` or larger, and keep board dimensions within the check script's limit so labels remain legible when viewing the whole board.
- When space is insufficient, remove content, such as by clearing settled items or moving explanation to chat, rather than shrinking fonts.
- Divide the board into draw.io container areas (such as open matters, decisions, tasks, or a system diagram). Place child shapes at coordinates relative to their container so moving an area moves its contents together.
- Before changing the container structure itself, obtain user approval. You may summarize settled matters and move them to decisions without prior approval.

## Matters to consider, questions, and notices

Present each board item requesting user attention as one of three visual kinds so trade-offs are distinct from minor confirmations:

- Matter to consider: A choice needing user judgment, such as a proposal, a change to requirements or decisions, or a new concern. Include your recommendation and brief reason.
- Question: A request for information that only the user possesses.
- Notice: A routine choice in which you see no special risk, made within user instructions and shown so the user can change it if needed.

Points already settled by user instructions or explicit approval belong in decisions rather than in any of these three kinds.

Draw the three kinds in distinct visual styles, with one item per shape. Do not repeat the board's item list in chat. Add chat commentary only when an item needs more explanation than its shape holds. Name which item the commentary covers.

## Check after every update

If the check script cannot locate or launch draw.io, consult [references/setup.md](./references/setup.md) for environment requirements.

1. Run `python3 <directory of this skill>/scripts/board-check.py <board file>`. The script checks character and line limits per shape, total characters, board extent, and font size, and then exports a PNG. To exempt a shape requiring long text (such as a mock-up or code excerpt) from the limits per shape, add `boardcheck=dense-ok` to its style.
2. If the script reports violations, shorten the text or make the layout more compact, and rerun from step 1 until it reports no violations.
3. Inspect the exported PNG visually for overlapping shapes, clipped or overflowing labels, and overall clarity.
4. If the board is no longer understandable at a glance, rearrange it following "Text and layout" or propose changing the areas to the user.
