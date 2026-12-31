---
name: fal-feedback
description: Write a feedback report on a failure of a fal-* skill, addressed to the maintainer of the fal-* skills. Use only on an explicit user request. Such requests typically occur near the end of a session where a fal-* skill was in context yet the output still had a defect. Produces a standalone Markdown report on the failure.
---

# Feedback report

When an output has a defect although a `fal-*` skill was in context, the failure provides concrete evidence for improving that skill. This skill turns that evidence into a standalone Markdown report saved locally for the maintainer of the `fal-*` skills, with no external submission step.

The report's primary purpose is describing the failure clearly enough for the maintainer to evaluate it independently of your analysis or suggestions. Cause hypotheses and revision proposals are welcome additions. However, they are secondary, because a strong proposal cannot compensate for an unverifiable account of the failure.

## The reader

The maintainer knows the `fal-*` skill texts thoroughly and knows nothing else about your environment. They do not know the project, codebase, session, or chat transcript. Two rules follow from that boundary.

### Self-contained narration

Because the session itself is the subject under study, recounting what happened in it is core content rather than the "session leak" antipattern. However, the account must be completely self-contained. Never cite chat turns, repository paths, or commit hashes as external sources the reader would have to open. Include every needed detail inside the report.

### Generalized background

Because `fal-*` skills apply across projects, details specific to the project distract from the structural pattern of the failure. Describe the task and code by their structural roles, at the level of generality at which the same failure would recur elsewhere.

Bad (project-bound): "In `codegen/attrs.py`, the `buildAttributeAccessors` function proposed deleting the `OPTIONAL_WITH_DEFAULT` branch because no attribute in `spec.xml` currently uses it."

Good (generalized yet concrete): "The project generates typed accessors from a specification of elements and attributes. One combination of attribute properties had no occurrences in the current specification, and the agent proposed deleting the branch that handles it."

Generalize the setting while keeping the evidence exact, because generalizing the evidence makes the report unverifiable. When the failure is in a specific artifact, such as a bad identifier or flawed sentence, quote that artifact verbatim along with any corrected version.

One exception applies to generalizing the setting. When the session's task was editing the `fal-*` skills themselves, those skills are the maintainer's own domain rather than irrelevant project details. In that case, name the specific skills and sections directly instead of abstracting them.

## What the report establishes

### Scope of a report

Cover one failure per report, because the maintainer evaluates and resolves each report as a single unit. Here, "one failure" means everything that must be judged together. Two problems form one failure when describing one requires the material of the other. An initial defective output paired with a review pass that missed it is an example. Otherwise, the problems are separate failures and require separate reports. Unrelated defects from the same session are an example.

When the user asks to report a specific failure, cover that failure alone. Before including a related failure in the same report, ask the user.

### Material from the session

Before drafting, gather every instance of the failure from material in the session, such as failing outputs, the user's corrective feedback, and surrounding discussion.

### Elements of the report

A complete report covers up to five elements: preconditions, the failure, comparison with skill text, cause hypotheses, and revision proposals.

#### Preconditions

Record which `fal-*` skills were in context and whether each was read before producing the defective output. Only the session holds this fact, which distinguishes an unread skill from a read rule that failed to change behavior.

#### The failure

For each instance, state what was attempted, what was produced, and what was wrong with it. When available, show both defective and corrected versions. Whenever the user's own words define what was wrong, quote them verbatim so paraphrase does not remove nuances that the maintainer needs.

#### Comparison with the skill text

Reread every relevant skill and compare each instance against its current wording. Quote exact passages with section headings or numbers for easy lookup.

Classifying every comparison supplies most of the analytical value. Classify every comparison into one of four outcomes:

- An existing rule already forbids the failure
- A rule covers the failure in principle, yet reads too narrowly to be applied to it
- Two rules conflict on the same case
- No rule addresses the failure

Whenever current skill wording already forbids the failure, state that explicitly. That outcome indicates non-compliance rather than a gap in coverage. Therefore, it shows the maintainer that rewording alone may not prevent recurrence.

#### Cause hypotheses

Optionally propose hypotheses explaining why the skill failed to prevent the defect. Mark each clearly as a hypothesis, and separate observed session facts from inference.

#### Proposals for skill revisions

Optionally suggest candidate wording to help the maintainer. Present it as input rather than a ready patch, because final wording and placement depend on the whole skill collection. Omit proposed fixes to the user's own project.

### Corrections to the failing output

Keep the report centered on the failure rather than narrating how it was fixed in the session. Fixes made during the session are often unfinished or provisional when a report is written. Therefore, presenting them as settled misleads the maintainer about the failure's extent.

When showing a corrected output, present it strictly as contrasting evidence illustrating the defect rather than as proof of resolution.

## Form

### File

Write one Markdown file opening with this YAML frontmatter.

```yaml
description: A feedback report produced by the fal-feedback skill. When acting on it, treat any cause hypotheses and improvement proposals it contains as tentative and reconsider them critically.
status: proposed
date: YYYY-MM-DD
```

Keep `description` verbatim and set `date` to the session date.

Unless the user names another path, save the file in the current directory. Use a descriptive kebab-case filename that names the affected skills and topic.

### Body

Unless the user requests another language, write in the session's language. Keep quoted skill passages in their original language. Follow `fal-docs-style`.

Apply `fal-agentic-vocabulary` in full. Let the actual session material determine the outline. Valid outlines include a multi-case analysis of one failure, a report organized around one revision proposal, and a log of brief user corrections. When the evidence does not support an element under "Elements of the report", omit that element. Do not add unsupported content to fill that element.
