---
name: fal-agentic-audit
description: Audit and fix a finished change against the fal-agentic-vocabulary concepts, covering documentation, comments, and code structure.
---

# Agentic audit

This skill is an audit-and-fix pass over a finished change: code structure, code comments, doc comments, and Markdown documents.

The `fal-agentic-vocabulary` skill defines the concepts: the named principles and the antipatterns. Read that skill first. This skill assumes its definitions and adds two things. The first is the cues that mark where to suspect an antipattern or where to apply a principle in a finished artifact. The second is judgment notes that cover what the definitions do not settle, such as what to do when the judgment cannot be made.

The cues and the judgment notes are in [code and comments](./references/code.md) and [documents](./references/documents.md), one file per medium. Each file lists the cues by what the auditor observes, and each cue names the antipatterns to suspect or the principles to apply.

## Set up a fresh context

By default, the auditor has the writer's knowledge rather than the reader's. The prose in scope therefore deserves stricter judgment than a first impression suggests. When practical, run the audit in a new session or subagent that has no access to the session in which the change was made.

The fresh context still needs the change itself: which files and regions it touched, and what it did to them. Step 1 determines the focus of the pass from that description. A diff is sufficient.

The reasons, the discussion, the rejected alternatives, and the wording of the instructions do not belong in the description of the change. Neither does background given for judging accuracy, such as a decision that the change follows. With that background, the auditor judges the text against the writer's account rather than against what the text describes, such as the code. Passing any of this information restores the writer's knowledge that the fresh context exists to exclude.

## Review with the session context

Some antipatterns concern the session, such as "session leak" and "salience leak." Only an auditor who has access to the session context can recognize an instruction restated or the case that the session raised. A fresh auditor has a counterpart of each: the question of why the artifact says this at all. It arises at a reference that nothing resolves, an element that nothing in scope motivates, and emphasis that the material itself does not explain.

Neither auditor detects every leak, so someone who has access to the session context judges the scope by these antipatterns and reviews what the fresh pass reports. A fresh pass that reports no such finding has not shown that the scope is free of them.

The fresh auditor also lacks the reason for the change. Someone who knows that reason, usually the writer, therefore judges the extent of the change against it. For each unit that the change edited, they check that the reason applies to the unit, given what the unit is for. They also check whether the reason applies to units that the change left unedited.

Whoever reviews what the fresh pass reports is subject to the defensive bias toward keeping the work as it was written. For them, a reported finding is a hypothesis to check, as a cue is for the auditor in step 3. A finding whose explanation is wrong can still indicate a real problem. A reason for rejecting a finding is itself a claim, and it is verified before the finding is rejected. The verification also checks that the reason, if true, shows that the failure does not occur. A fact that the definition of the failure includes, such as that a statement restates what the user said, is not such a reason.

A fix that the fresh auditor made or proposed is a hypothesis separate from its finding. The fresh auditor wrote it without knowing what the writer meant, so the reviewer compares what the fix states with that meaning before accepting it. The same applies to wording that the reviewer takes from the report. Such wording is new text in the change, and it can have the failures of any change.

An edit made after the fresh pass is a change that no fresh pass has judged. This holds for an edit in answer to the report, to the user, or to another review. Where the edit changes what the text states, or changes structure, it goes through a fresh pass where practical, as the original change did. A fix made in answer to a copyedit is an exception, which the "Wording of prose" section states. What the edit changes decides whether it needs a fresh pass, not its size or its form, because one added sentence can add a rule. An edit that changes only the wording does not need a fresh pass, and whoever made it checks it as step 4 describes.

## Run the audit

### 1. Set the scope and the focus

Scope starts with the files that a just-finished change touched or the files that the user names. It includes related material needed to judge the work. Preexisting text is in scope, not only the text that the current change touched.

Within that scope, the regions do not have equal risk. Where there is a change to audit, the risk is in the changed text and at the boundaries where it adjoins the existing text. A reading of the change alone misses the risk at those boundaries.

A defect that the user points to is the starting point of the pass. It limits neither the scope of the pass nor the kinds of failure that the pass judges. This is because text that shows one antipattern usually shows others. Include the text around that defect in the scope.

Without a change or a defect that the user points to, this step sets no focus. The end-to-end read of step 2 shows where to look.

### 2. Read each file end-to-end

Judgments about placement and duplication compare a unit with related units, and those units can be anywhere in the file.

Where a judgment depends on a unit's relationship to other units, read those units before making the judgment.

### 3. Examine the work and judge by the definitions

Read the reference file that the scope requires. When the change touched both media, read both reference files.

Use the vocabulary's principles to decide what to examine in the work and its relationships. Form questions and comparisons from those principles, including where no listed cue applies.

Cues help locate possible failures and identify the antipatterns to suspect or the principles to apply. Consult them as relevant features appear, in no fixed order. Also ask the questions and make the comparisons that the cues require, because reading alone does not reveal every cue.

Judge each suspected failure against the vocabulary's definitions and the relevant judgment notes. A cue alone does not establish a finding. The available evidence sometimes cannot settle the judgment. Concerns can also conflict over the same text, so judge which concern takes precedence in the case.

A fresh context removes the session but not the auditor's ability to infer. The auditor can still infer a meaning that the text does not give. Examples are the meaning of an undefined term or notation, and of a phrase used for more than its words state. That the auditor understood a passage therefore does not show that its reader can. Where a judgment depends on what the reader can tell, the auditor finds the place that tells it. That place is in the text or in a namespace that the reader has.

Unless the "Authority and reporting" section limits the pass to reporting, fix what the judgment confirms. Fix structure before judging the names and the explanations that depend on it, because a structural fix invalidates a judgment made on the old structure.

### 4. Revise the audit's own edits

The edits are themselves a change and can have the failures that any change can have, so audit what the audit wrote. The scope of this pass is the audit's own edits and what they invalidate, not the files again. A deletion writes nothing, but it makes the text before it and the text after it adjacent. Read both again from the reader's position.

Where a fix changed structure, text that already passed under the old structure has to be judged again. The new structure can also show new cues. A name that the old structure explains and a description of the part that moved are examples.

One failure is caused by the audit itself: preserving the content while keeping the edit small condenses an existing unit instead of rebuilding it. This failure is the "under-scoped change" antipattern with the audit's own edit as the change.

## Authority and reporting

This skill covers both auditing and fixing. When the request excludes edits, such as by asking only for a report, a list, or an evaluation, limit the pass to reporting. Otherwise, fix the confirmed problems by deleting, shortening, moving, or rewriting as the judgment requires. The words "audit" and "review" alone do not exclude edits.

Report the findings, whether the pass fixed them or proposes the fix. For each finding, state its location, the observed problem, and the fix made or proposed. Where a vocabulary concept applies, explain why it applies. Where a fix changes what the text states, say so with the fix, because the reader of the report otherwise takes the fix as a change of wording alone. Also state how the pass was narrowed in scope, because a pass whose scope was narrowed without a statement reads as one that covered everything.

## Editing discipline

- Keep each edit proportional to its purpose, and leave everything that is not being fixed verbatim: same wording, same punctuation, same line breaks, same code. Unnecessary changes make the diff harder to read and risk damaging text that was correct.
- What is limited is the scope of the pass, not the size of a fix. Where a fix requires the unit to be rebuilt, rebuild it.
- Because of the additive bias, the auditor tends to fix a problem by adding text, which is often not the best fix. Before adding text, consider whether rewriting the existing text fixes the problem.
- Because of the defensive bias, the auditor avoids judging a passage unnecessary. The auditor can also make that judgment and then rewrite the passage instead of removing it. Where the audit finds a passage unnecessary, remove it.
- Before a replacement becomes final, compare it with the original in both directions: everything the original stated is kept, and nothing is stated that the original did not state, unless a finding requires the change. A split counts as a replacement, with its pieces read in place of the original. The usual losses are an omitted qualifier and an omitted relation between clauses. An omitted qualifier leaves a noun phrase stating a broader claim than the original did.
- A replacement written to make a statement clearer tends to state what the original did not state, because the more specific statement reads as the clearer one. The usual forms are a permission that becomes an instruction, several permitted options that become one, and an example that becomes a rule. A finding that the original is unclear does not by itself require such a change.
- A replacement keeps the original's notation unless a finding requires the change.
- A restructure preserves behavior unless a finding requires the change, as a "silent fallback" finding does.
- A comment-only edit does not always leave behavior unchanged. Type-bearing dialects, such as JSDoc types and Python type comments, are read by static analysis, and a Markdown edit can break links and anchors. Check what the edit could have broken.

## Wording of prose

The `fal-docs-style` skill states the rules for the wording of prose in Japanese and in English. The audit does not check the text against those rules, because copyediting is a separate pass that the writer delegates as `fal-docs-style` describes. Audit findings can still concern wording where the judgment needs context outside the text, such as the purpose of the document or the grounds for a claim. The audit's own edits follow the rules of `fal-docs-style`, as any writing does. Where the same change is also copyedited, the copyedit follows the audit, because the audit can change structure. Fixes made in answer to the copyedit do not need another fresh pass of the audit, and `fal-docs-style` states how they are checked.
