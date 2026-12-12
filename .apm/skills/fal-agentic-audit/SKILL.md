---
name: fal-agentic-audit
description: How the writer of a finished change has it audited against the fal-agentic-vocabulary concepts, covering documentation, comments, and code structure. States what to pass to the auditor and what to do with its report.
---

# Agentic audit

This skill states how the writer of a finished change has it audited against the concepts of the `fal-agentic-vocabulary` skill. The audit covers code structure, code comments, doc comments, and Markdown documents. The `fal-agentic-auditor` skill states the procedure of the audit, and the auditor reads it together with the vocabulary skill. This skill covers what the writer passes to the auditor and what the writer does with its report and with later edits.

## Delegate the audit to a fresh context

An auditor that has access to the session in which the change was made has the writer's knowledge rather than the reader's. When practical, therefore, delegate the audit to a new agent that has no access to that session. The agent can be a subagent or a new session, and it can run on another model or in another application. This skill calls such an agent a "fresh context," an audit by it a "fresh audit," and its auditor the "fresh auditor." When delegating is not practical, run the audit in the current session by the procedure of the `fal-agentic-auditor` skill.

The instructions of the user, or the configuration of the user or of the project, can assign the audit to a particular agent. In that case, delegate the audit to a new instance of that agent. The assignment can call the task by another name, such as "review." Where no agent is assigned, choose any new agent that is available and has no access to the session in which the change was made. Where the assigned agent is not available, delegate as though no agent were assigned, and tell the user which agent was used instead.

Have the fresh context apply the `fal-agentic-auditor` skill, which the auditor reads together with the `fal-agentic-vocabulary` skill. Where the fresh context does not have these skills, pass it their files, including their reference files.

The fresh context still needs a description of the change itself. The description states which files and regions the change touched, and what the change did to them. The auditor determines the focus of the audit from that description. A diff is sufficient.

For an artifact that the change touched or that the user names, the repository can fail to show who reads it and what that reader uses it for. In that case, pass these as well. That reader knows both, so this information does not give the auditor the writer's knowledge.

Where the request of the user sets any of the following for the audit, pass it as well:

- The files that the user names, which are in the scope of the audit.
- A defect that the user points to, which is the starting point of the audit.
- The exclusion of edits, such as by a request for a report only, which limits the audit to reporting. The words "audit" and "review" alone do not exclude edits.

The reasons, the discussion, the rejected alternatives, and the wording of the instructions do not belong in the description of the change. Neither does background given for judging accuracy, such as a decision that the change follows. With that background, the auditor judges the text against the writer's account rather than against what the text describes, such as the code. Passing any of this information restores the writer's knowledge that the fresh context exists to exclude.

## Review with the session context

Some antipatterns concern the session, such as "session leak" and "salience leak." Only an auditor who has access to the session context can recognize an instruction restated or the case that the session raised. A fresh auditor has a counterpart of each: the question of why the artifact says this at all. It arises at a reference that nothing resolves, an element that nothing in scope motivates, and emphasis that the material itself does not explain.

Neither auditor detects every leak. Therefore, someone who has access to the session context judges the scope by these antipatterns and reviews what the fresh audit reports. A fresh audit that reports no such finding has not shown that the scope is free of them.

The fresh auditor also lacks the reason for the change. Someone who knows that reason, usually the writer, therefore judges the extent of the change against it. For each unit that the change edited, they check that the reason applies to the unit, given what the unit is for. They also check whether the reason applies to units that the change left unedited.

Whoever reviews what the fresh audit reports is subject to the defensive bias toward keeping the work as it was written. For them, a reported finding is a hypothesis to check. A finding whose explanation is wrong can still indicate a real problem. A reason for rejecting a finding is itself a claim, and it is verified before the finding is rejected. The verification also checks that the reason, if true, shows that the failure does not occur. A fact that the definition of the failure includes, such as that a statement restates what the user said, is not such a reason.

A fix that the fresh auditor made or proposed is a hypothesis separate from its finding. The fresh auditor wrote it without knowing what the writer meant, so the reviewer compares what the fix states with that meaning before accepting it. The same applies to wording that the reviewer takes from the report. Such wording is new text in the change, and it can have the failures of any change.

An edit made after the fresh audit is a change that no fresh audit has judged. This holds for an edit in answer to the report, to the user, or to another review. Where the edit changes what the text states, or changes structure, it undergoes a fresh audit where practical, as the original change did. A fix made in answer to a copyedit is an exception, which the "Copyedit after the audit" section states. What the edit changes decides whether it needs a fresh audit, not its size or its form, because one added sentence can add a rule.

An edit that changes only the wording does not need a fresh audit. Whoever made it checks the edit itself, together with the text around it and any judgment that it invalidates.

## Copyedit after the audit

The audit does not check the text against the rules of the `fal-docs-style` skill. This is because copyediting is a separate pass that the writer delegates as the `fal-docs-style-copyedit` skill describes. Where the same change is also copyedited, the copyedit follows the audit, because the audit can change structure. Fixes made in answer to the copyedit do not need another fresh audit, and `fal-docs-style-copyedit` states how they are checked.
