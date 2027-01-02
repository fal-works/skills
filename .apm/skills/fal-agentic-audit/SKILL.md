---
name: fal-agentic-audit
description: How the writer of a finished change has it audited against the fal-agentic-vocabulary concepts across documentation, comments, and code structure. Covers what to pass to the auditor and how to handle the report and subsequent edits.
---

# Agentic audit

This skill explains how the writer of a finished change has it audited against `fal-agentic-vocabulary` across code structure, code comments, doc comments, and Markdown documents. The auditor follows `fal-agentic-auditor` together with `fal-agentic-vocabulary`. This skill covers how the writer delegates the audit, what context to pass or withhold, and how to review the resulting report and follow-up edits.

## Delegate the audit to a fresh context

An auditor inside the writing session shares the writer's knowledge rather than the reader's perspective. Whenever practical, delegate the audit to a new agent without session access, whether a subagent or separate session on any model or app. This skill calls that isolated environment a "fresh context," an audit in it a "fresh audit," and the agent running it the "fresh auditor." When delegation is impractical, run the audit in the current session following `fal-agentic-auditor`.

User instructions, user configuration, or project configuration may assign auditing (sometimes under a label such as "review") to a specific agent. When an agent is assigned, delegate to a fresh instance of it. When none is assigned, choose any available new agent without access to the writing session. If the assigned agent is unavailable, fall back to any available fresh agent and inform the user which agent ran instead.

Instruct the fresh auditor to apply `fal-agentic-auditor` together with `fal-agentic-vocabulary`. If the fresh auditor lacks those skills, pass their files along with their reference files.

Provide a factual description of the change stating which files and regions changed and what changed in them, so the auditor can set its focus. Passing a diff suffices.

If the repository does not make clear who reads a touched or user-named artifact and what they use it for, pass both facts as well. Because the target reader already knows their own role and use, sharing those facts does not leak session knowledge that only the writer has.

Also forward any audit parameters set by the user's request:

- Specific files named by the user, which belong to the audit scope.
- Any defect identified by the user, which serves as the starting point of the pass.
- Any restriction against editing, such as a request for a report only. The words "audit" and "review" alone do not forbid direct fixes.

Withhold the reasons behind the change, conversational debate, rejected alternatives, and the wording of user instructions. Also withhold background decisions meant to help judge accuracy. Given such background, an auditor checks the artifact against the writer's account rather than against what the artifact describes, such as the code. Passing any of that material recreates the writer's perspective, which a fresh context exists to exclude.

## Review with the session context

Antipatterns concerning the session, such as "session leak" and "salience leak," require session context to recognize directly. Only someone with that context can recognize a restated prompt or a case debated in the session. By contrast, a fresh auditor sees only external symptoms, such as unexplained references, unmotivated constructs, or disproportionate emphasis. Those symptoms prompt the question of why the artifact says this at all.

Because neither perspective catches every leak alone, someone holding the session context inspects the scope directly for these antipatterns and reviews the fresh audit's findings. A clean report from a fresh audit does not prove that the scope is free of them.

The fresh auditor also lacks the reason for the change itself. Whoever knows that reason (normally the writer) checks that it applies to every modified unit and checks whether untouched units needed the change too.

Whoever reviews the fresh audit's report is subject to the defensive bias toward keeping finished work unchanged. Treat every reported finding as a hypothesis to test, since even a misdiagnosed finding can indicate a real defect nearby. Before dismissing a finding, verify the reason for dismissing it and confirm that the reason disproves the failure. A fact included in the failure's own definition, such as that a leaked statement matches user instructions, does not disprove the failure.

Treat any fix applied or proposed by the fresh auditor as a separate hypothesis from the finding itself. Because the fresh auditor lacked the writer's intent, compare every fix or borrowed wording against the intended meaning first, checking it like any change.

Any edit made after the fresh audit (whether answering the report, user feedback, or another review) has not been checked by a fresh audit. Therefore, whenever the edit alters structure or claims and a fresh audit is practical, run one. This requirement applies regardless of the edit's size, because one added sentence can introduce a rule. Copyedit fixes are the sole exception, governed under "Copyedit after the audit."

Pure rewordings that leave claims and structure unchanged need no fresh audit. However, determine whether an edit is a pure rewording by comparing the edited text with the original. Do not base that determination on the intent behind the edit. Even for a pure rewording, whoever makes it checks the edited passage, the adjacent passages, and any earlier judgment the edit might affect.

## Copyedit after the audit

An agentic audit does not check prose against `fal-docs-style`. That check belongs to a separate copyediting pass delegated under `fal-docs-style-copyedit`. When a change undergoes both passes, run the audit first because structural fixes reshape or delete prose before wording is polished. Edits from the copyedit and fixes answering its report require no repeat fresh audit and are verified as `fal-docs-style-copyedit` specifies.
