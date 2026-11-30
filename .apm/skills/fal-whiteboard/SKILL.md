---
name: fal-whiteboard
description: Conduct a discussion with the user on one draw.io diagram used as a shared whiteboard, instead of a long Markdown document. The chat holds the explanations that the board cannot hold. Includes a script that checks the amount of text on the board and exports it to PNG. Useful for a discussion of a design or a plan that has several open matters at once. Also useful for a discussion that develops a diagram, such as a conceptual model or the structure of a program.
---

# Whiteboard discussion

This skill describes how to conduct a discussion with the user on one draw.io diagram, used as a whiteboard. The board replaces a long Markdown document.

## Principle

When unsure how to proceed, imagine what people do during a discussion in front of a whiteboard, and decide accordingly. Many rules in this skill also follow from this principle.

In a discussion in front of a whiteboard, the writing on the board and the spoken explanation have separate roles:

- The writing on the board is shared, and everyone keeps all of it in view at all times. It is therefore kept to an amount that can be grasped at a glance, and written in short phrases and arrows. A settled matter is erased or moved to the edge. When the board becomes hard to grasp, it is rewritten and rearranged.
- The spoken explanation points at the board and adds what the board cannot hold, such as reasons and history.

In this skill, the diagram corresponds to the board, and the chat corresponds to the spoken explanation. What to put on the board and what to put in the chat is also decided by imagining such a discussion. For example, the following does not happen there:

- Writing on the board detail that the discussion does not need.
- Repeating aloud what the board already shows.
- Saying more at once than the listeners can follow.

The agent reads and writes the board as XML text, so it easily overlooks that it has not seen the whole rendered board. The user sees the whole board throughout the discussion. The agent therefore also reviews the whole board after every update, as described in "Check after every update".

The rules of this skill and the default limits of the script serve a discussion that follows this principle. Consider what each of them is for. If another way or another value suits the current session better, you can change it for that session only. The script has options for its limits. When you change a rule or a limit, state the change and its reason briefly in the chat.

## Relation to other instructions

During a whiteboard discussion, follow this skill where it conflicts with the user's general instructions on how to communicate with them. Examples are instructions in CLAUDE.md or an output style on how to write chat messages and how to obtain approval for a change. Those instructions were usually not written for a discussion in which the board and the chat have separate roles. Apply them as adapted to that situation.

## Board file

- The board is one draw.io file. If the user does not specify a location, choose one and tell the user its full path.
- If the file is compressed, save it again uncompressed.
- The user sometimes moves elements on the board, so keep updating the same board instead of recreating it.
  - Keep the IDs of the existing cells and the positions to which the user moved them. Before rewriting the whole file, read the current IDs and positions, and keep them in the new file.

## Text and layout

The following rules apply to the text and the layout of the board. Within these rules, decide the layout and the colors as the situation requires.

- Write the text on the board in the language of the discussion.
- Do not set text smaller than the default size (fontSize 12). Keep the extent of the whole board within the limit of the script in "Check after every update". If the board is large relative to its text, the text cannot be read when the whole board is in view.
- When the content no longer fits, reduce the content instead of the text size. For example, remove settled matters, or move detail to the chat.
- Divide the board into areas. Examples are areas for open matters, decisions, and tasks. An area can also hold a diagram of the subject itself, such as a conceptual model or the structure of a program.
- Make each area a draw.io container, and place its elements at coordinates relative to it. Then moving an area does not require moving each element in it.
- Without approval, you can summarize a settled matter and move it to the area for decisions. To change the structure of the areas, present a proposal to the user and obtain their approval first.

## Matters to consider, questions, and notices

Of what the board holds, present each request for the user's judgment, answer, or confirmation as one of three kinds of item. The kind shows how much attention the item needs. The user then does not mistake an obvious consequence for a serious problem. The user can also tell a matter that needs their own judgment from a minor confirmation.

- A matter to consider needs the user's own judgment. Examples are a new proposal, a revision of the user's requirement or of an earlier decision, and a new concern. Add your recommendation and its reason.
- A question requests information that only the user has.
- A notice reports a decision that you made within the user's instructions. You see no particular concern about it, but the user can correct it if it does not match their intent.

A result that the user's instructions or approval settled is none of these kinds of item. Present it as a decision.

Draw the three kinds so that they can be distinguished on the board. Put one item in each shape. In the chat, do not list again the items that are on the board. When an item needs more explanation than its shape can hold, add the explanation in the chat, and state which item it is about.

## Check after every update

When the script cannot find or run draw.io, read [references/setup.md](./references/setup.md), which states what the script requires.

1. Run `python3 <directory of this skill>/scripts/board-check.py <board file>`. The script checks the number of characters and lines in each shape, and the number of characters and the extent of the whole board. It also checks for a shape whose style sets a font size smaller than the default. It then exports the board to PNG with draw.io. A shape that has to hold long text, such as a mock-up or an excerpt of code, can be exempted from the character and line limits. To exempt it, add `boardcheck=dense-ok` to its style.
2. When the script reports a problem, address it, for example by reducing the content of the reported shape or of the whole board. Then start again from step 1.
3. View the exported PNG, and check for overlaps, text that overflows its shape, and whether the whole board is easy to grasp.
4. If the whole board can no longer be grasped at a glance, rearrange it under "Text and layout", or propose a rearrangement to the user.
