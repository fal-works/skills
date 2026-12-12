---
name: fal-docs-style-copyedit
description: How the writer of Japanese or English text has it copyedited against the fal-docs-style rules. States when a copyedit is required, what to pass to the copyeditor, and what to do with its report.
---

# Docs style copyedit

This skill states how the writer of a text has it copyedited against the rules of the `fal-docs-style` skill. The `fal-docs-style-copyeditor` skill states the procedure of the copyedit, and the copyeditor reads it together with `fal-docs-style`. This skill covers when a copyedit is required, what the writer passes to the copyeditor, and what the writer does with its report.

## Delegate a copyedit to another agent when it is required

A copyedit is required when the user asks for it, or when the configuration of the user or of the project requires it. It is also required when the user invokes this skill with no other request, after the agent has written or edited text in the session. In that case, its scope is the text that the agent wrote or edited in the session so far. Only the part of that text that can still be changed is in scope. Text in files is an example.

The text looks natural in the context in which it was written, because the writer chose each word there. The writer therefore can fail to notice wording that is unclear to a reader without that context. For this reason, delegate the copyedit to a new agent that has no access to the current session. The agent can be a subagent or a new session, and it can run on another model or in another application.

The instructions of the user, or the configuration of the user or of the project, can assign the copyedit to a particular agent. In that case, delegate the copyedit to a new instance of that agent. The assignment can call the task by another name, such as "proofreading". Where no agent is assigned, choose any new agent that is available and has no access to the current session. Where the assigned agent is not available, delegate as though no agent were assigned, and tell the user which agent was used instead.

Have the agent apply the `fal-docs-style-copyeditor` skill, which the copyeditor reads together with `fal-docs-style`. Where the agent does not have these skills, pass it their files, including their reference files. Where no agent is available for the copyedit, copyedit the text yourself by the procedure of `fal-docs-style-copyeditor`. In that case, tell the user that the copyedit was not delegated.

## Pass the text without the context of its writing

Pass the text to be copyedited as files with the regions to examine, as a diff, or directly where it is not in a file. Do not pass the reasons for the text, the discussion that led to it, or the instructions on content that shaped it. These would give the copyeditor the context in which the text was written.

Where the user or the project has set a style rule that takes precedence over the rules of `fal-docs-style`, pass that rule with the text. Pass also any instruction of the user on wording. Pass also the kind of text and its reader, such as a commit message for later developers or a chat reply to the user. Where the user has asked only for a report, tell the copyeditor not to edit the text.

## Check the edits and answer the questions in the report

The copyeditor edits what the rules settle from the text alone, and reports the rest. Read each edit, or each proposed edit where the copyeditor was told not to edit. Where an edit changes what the writer meant, or no rule requires it, undo or discard it. Where an edit changed what the writer meant, also check whether the original needs rewording, because the edit shows a reading that the original allows. Where it does, reword it, or, where the user asked only for a report, report the rewording. Where the user asked only for a report, put the remaining proposed edits in the report to the user.

The copyeditor's report also gives questions that the text alone did not answer. Answer each question from what the text does not show. Examples are the purpose of the document, what its reader already knows, and the grounds for a claim. Where the text is not one that you wrote or edited and you cannot answer a question, pass it to the user. If the answer shows no problem, leave the text unchanged. Otherwise, fix it, or, where the user asked only for a report, report the fix instead.

After the fixes and rewordings, where practical, delegate a follow-up copyedit of the parts that they changed to a new agent. Choose the agent as the section "Delegate a copyedit to another agent when it is required" states. Where delegating is not practical, check those parts yourself against the rules of `fal-docs-style`. A fix that only undoes an edit of the copyeditor, and a fix that is only reported, need neither. Check the edits and answer the questions of the follow-up copyedit in the same way. Then check the fixes that follow from it yourself against the rules of `fal-docs-style`, and do not delegate another copyedit for them. Without this limit, a copyedit could lead to fixes that require another, without end.
