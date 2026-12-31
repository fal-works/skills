---
name: fal-agentic-auditor
description: Procedure for auditing and fixing a finished change against the fal-agentic-vocabulary concepts across documentation, comments, and code structure, with medium-specific cues and judgment notes.
---

# Agentic auditor

This skill defines the procedure for auditing and fixing a finished change across code structure, code comments, doc comments, and Markdown documents. In most cases, the writer delegates this pass to a fresh context without session history as `fal-agentic-audit` describes.

Read `fal-agentic-vocabulary` first for the definitions of the principles and antipatterns. This skill adds cues marking where to check a concept, plus judgment notes covering cases that the definitions leave open, such as incomplete evidence.

Medium-specific cues and judgment notes appear in the reference files for [code and comments](./references/code.md) and [documents](./references/documents.md). Each reference file groups cues by how the auditor finds them and names the antipatterns to suspect or principles to apply.

When an audit runs inside the writing session, the auditor shares the writer's knowledge rather than the reader's position. Compensate by judging prose in scope more strictly than a first reading suggests.

## Run the audit

### 1. Set the scope and the focus

Start the scope with the files touched by the change or named by the user, adding related files needed to evaluate relationships. Preexisting material inside files in scope remains subject to audit alongside newly edited lines.

Risk concentrates inside modified regions and along the seams where edits meet preexisting text. Reading a diff in isolation misses defects created along those boundaries.

A user-cited defect serves as the starting point without restricting scope or failure types, because one antipattern usually clusters with others nearby. Include the surrounding region in scope.

Without a change or user-cited defect, set no focus in advance and let the end-to-end reading in step 2 show where to look.

### 2. Read each file end-to-end

Read every file in scope end to end, because placement and redundancy judgments compare units that can appear anywhere in the file.

Whenever evaluating a unit depends on related units elsewhere in the repository, read those counterparts before forming a judgment.

### 3. Examine the work and judge by the definitions

Load the reference file matching the medium in scope, or both reference files when a change spans code and documentation.

Use the vocabulary's principles directly to question structure and relationships, even where no listed cue matches.

Consult the cues in any order during reading. Perform every search, question, and comparison that the cues specify, including all checks under "Units questioned or compared," which plain reading does not reveal.

Test every suspected defect against the vocabulary definitions and judgment notes, since a cue alone does not establish a finding. Weigh competing principles case by case when they conflict, and recognize when available evidence leaves a judgment unsettled.

Even in a fresh context without session history, an attentive auditor mentally infers unstated meanings behind undefined terms, private notation, or compressed phrases. Understanding a passage personally does not prove its target reader can. Whenever a judgment depends on what readers can tell, find the explicit text or shared public namespace that establishes it.

Unless restricted to reporting under "Authority and reporting," fix confirmed defects directly. Resolve structural defects before polishing dependent names or explanations, because restructuring invalidates judgments made against the old layout.

### 4. Revise the audit's own edits

Audit every edit made during the pass, since audit fixes can introduce fresh defects of their own. Limit this self-check to the audit's own edits and what they invalidate rather than re-auditing whole files. Because a deletion brings neighboring passages together, reread both together from the reader's position.

When a fix alters structure, re-evaluate neighboring prose or names that relied on the old layout, checking for new cues such as orphaned descriptions.

Guard against a failure specific to auditing: condensing an existing unit to keep the diff small instead of rebuilding it. Doing so commits the "under-scoped change" antipattern.

## Authority and reporting

By default, this pass both audits and fixes confirmed defects by deleting, tightening, moving, or restructuring material as needed. Limit the pass to reporting only when the request excludes edits (such as asking solely for a report, list, or evaluation). The words "audit" and "review" alone do not exclude direct fixes.

Report every finding whether fixed or proposed, stating its location, the observed problem, the fix, and why any cited vocabulary concept applies. Explicitly note whenever a fix changes what the text claims, so readers of the report do not mistake it for mere rewording. Also state any narrowing of the scope, so partial coverage is never mistaken for a full audit.

## Editing discipline

- Keep edits proportional to confirmed findings while leaving untouched code and prose byte-for-byte verbatim in wording, punctuation, and line breaks.
- Rebuild a unit completely whenever the finding requires it. Scope limits which regions are audited, rather than how thoroughly a broken unit is repaired.
- Counteract the additive bias by checking whether rewriting existing text resolves a flaw before adding new prose.
- Counteract the defensive bias by deleting unnecessary passages outright rather than rewriting them to sound cleaner.
- Compare every replacement with the original in both directions, reading split pieces together. Keep every claim, qualifier, and clause relation unless a finding requires changing it, add nothing unstated, and check that no dropped modifier broadens a claim.
- Avoid rewrites for clarity that over-specify an unclear original by turning permissions into commands, multiple options into one, or examples into rules. Finding the original unclear does not by itself justify adding specificity.
- Preserve original notation unless a finding requires changing it.
- Preserve runtime behavior across structural refactorings unless a finding specifically targets broken behavior such as the "silent fallback" antipattern.
- Check what comment or Markdown edits could break, because tools parse or resolve some comments and headings. Examples include static-analysis type annotations (such as JSDoc or Python type comments) and Markdown heading anchors and links.

## Wording of prose

Wording style in Japanese and English belongs to `fal-docs-style` and its copyediting pass under `fal-docs-style-copyedit`, so this audit does not check `fal-docs-style` rules. Audit findings still cover wording when judgment requires outside context such as purpose or the grounds for claims. The auditor's own edits follow `fal-docs-style`.
