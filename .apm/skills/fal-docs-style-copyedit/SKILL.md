---
name: fal-docs-style-copyedit
description: How the writer of Japanese or English text has it copyedited against the fal-docs-style rules. Covers when a copyedit is required, what to pass to the copyeditor, and how to handle its report.
---

# Docs style copyedit

This skill explains how the writer of Japanese or English prose has finished text copyedited against `fal-docs-style`. The copyeditor follows `fal-docs-style-copyeditor` together with `fal-docs-style`. This skill covers when a copyedit is required, what to pass to the copyeditor, and how to handle the resulting edits and report.

## When a copyedit is required, delegate it to another agent

Run a copyedit in any of three situations:

- The user asks for a copyedit.
- User or project configuration requires a copyedit.
- The user invokes this skill with no other request after you have written or edited text in the session. The copyedit's scope is then all text written or edited so far in the session that can still be modified, such as text in files.

Delegate the copyedit to a new agent without access to the current session, whether a subagent or a separate session on any model or application. Prose tends to read naturally in the session in which it was written because the writer chose every word with that working context in mind. Therefore, wording that confuses an outside reader can go unnoticed by the writer.

User instructions or user or project configuration may assign copyediting (sometimes under another name, such as "proofreading") to a specific agent. When an agent is assigned, start a new instance of it. When none is assigned, pick any available new agent without access to the current session. If the assigned agent is unavailable, fall back to any available new agent without session access and tell the user which agent ran instead.

Instruct the agent to apply `fal-docs-style-copyeditor` together with `fal-docs-style`. If the agent lacks those skills, pass their files along with their reference files.

When no separate agent can be started at all, copyedit the text yourself following `fal-docs-style-copyeditor` and tell the user that the copyedit was not delegated.

## Pass the text without the context of its writing

Provide the target text as whole files, files with specified regions, a diff, or inline text when it is not stored in a file. Omit the reasons for the text, the discussion behind it, and the content instructions that shaped it, since passing them recreates the writing context.

Include any user or project style rule that overrides or supplements `fal-docs-style`, along with any user instruction on wording. Also specify the kind of text and its intended reader, such as a commit message for future developers or a chat reply to the user. If the user asked for a report only, instruct the copyeditor not to edit the text.

## Check the edits and answer the questions in the report

Unless limited to reporting, the copyeditor directly edits what the rules settle from the text alone and reports everything else. Inspect every edit made, or every proposed edit when the user asked only for a report. Revert or discard any edit that changes your intended meaning or that no rule requires.

Whenever an edit altered your intended meaning, check whether the original wording invites that misreading. If so, reword it. When the user asked only for a report, report that rewording along with the remaining valid proposed edits instead of editing the text.

The report also lists questions that could not be answered from the text alone. Answer each question using outside context, such as the document's purpose, what its reader already knows, or the grounds for a claim. If you did not write or edit the text and cannot answer a question, pass it to the user. When the answer shows no defect, leave the text unchanged. Otherwise, fix the text, or when the user asked only for a report, report the fix.

After making fixes or rewordings, whenever delegation is practical, delegate a follow-up copyedit of the changed parts to a new agent. Choose that agent as described under "When a copyedit is required, delegate it to another agent". When delegation is impractical, check the changed parts against `fal-docs-style` yourself. A pure revert of a copyeditor edit needs no follow-up check, and neither does a fix that is only reported.

Review the follow-up copyedit's edits and questions in the same way. Check any resulting fixes against `fal-docs-style` yourself without delegating another copyedit, so the process terminates.
