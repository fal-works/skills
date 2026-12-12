---
name: fal-feedback
description: Write a feedback report on a failure of a fal-* skill, addressed to the maintainer of those skills. Use only when the user explicitly asks for it. The user typically asks for it near the end of a session in which a fal-* skill was applied but the output still fell short. Produces a Markdown report that describes the failure.
---

# Feedback report

When a `fal-*` skill was in context and the output still fell short, the failure is evidence about the skill. This skill turns that evidence into a report for the maintainer of the `fal-*` skills, who will use it as input when revising them. The whole job is to write the report as a Markdown file and save it. There is no submission step.

The primary purpose of the report is to describe the failure so that the maintainer can judge it independently of the report's analysis and proposals. Analysis of causes and proposals for revision are welcome additions, but they stay secondary. A strong proposal cannot compensate for a thin failure description, because the maintainer has nothing to check the proposal against.

## The reader

The reader maintains the `fal-*` skills and knows their texts well. They know nothing else. In particular, they do not know this project, its codebase, this session, or the conversation that exposed the failure. Two consequences follow.

Self-contained narration: The session is the subject matter here, so recounting what happened in it is content, not a "session leak" antipattern. But the account must not presuppose access to anything outside the report. Do not point to the conversation, to project files, or to commits as references that the reader has to consult to understand the report. Instead, restate inside the report whatever the reader needs.

Generalized background: The skills apply to any project, so project specifics are noise to their maintainer. Describe the code and the task in terms of roles and structure, at the level of generality where the failure would recur in another project.

Bad (depends on the project): "In `codegen/attrs.py`, the `buildAttributeAccessors` function proposed deleting the `OPTIONAL_WITH_DEFAULT` branch because no attribute in `spec.xml` currently uses it."

Good (generalized, still concrete): "The project generates typed accessors from a specification of elements and attributes. One combination of attribute properties had no occurrences in the current specification, and the agent proposed deleting the branch that handles it."

Generalize the setting, not the evidence. When the failure is in a specific artifact, such as a wrong name or a wrong sentence, quote that artifact exactly. Where the artifact has a correction, quote the correction as well. A failure report that generalizes even its own evidence is unverifiable.

The exception to generalizing the setting is a session whose own task was editing the `fal-*` skills. There the project is the skills the reader maintains, so its specifics are the subject, not noise. Therefore, name the skills and their sections directly rather than generalizing them into anonymous roles.

## What the report establishes

### Scope of a report

Each report covers one failure because the maintainer judges and resolves each report as a unit. In this skill, "one failure" is everything that has to be judged together. Two problems form one failure when describing one requires the material of the other. For example, an output had a defect, and a later review did not report it. Otherwise, they are separate failures, and each requires its own report. For example, unrelated defects in different outputs of the same session belong in separate reports.

When the user's request refers to a specific failure, describe that failure alone. When a related failure seems worth including, ask the user before adding it.

### Material from the session

Collect the cases of the failure from the session before writing. The material for the report is usually already in the session. Examples are the failing outputs, the user's corrective remarks, and the surrounding discussion.

### Elements of the report

A report establishes up to five elements, namely preconditions, the failure, the comparison with the skill text, cause hypotheses, and proposals.

#### Preconditions

State which `fal-*` skills were in context and whether they were read before the failing output was produced. This information distinguishes a rule that was read without affecting the output from a skill that was never loaded. The maintainer cannot recover this information from any other source.

#### The failure

For each case, state what was attempted, what resulted, and what was wrong with the result. Where a corrected output exists, show both the failing output and the corrected output. When the user's own words define the judgment of what was wrong with the result, quote them verbatim. That quotation is necessary because restating the judgment in your own words loses the exact nuance that the maintainer needs.

#### Comparison with the skill text

Reread each relevant skill and compare each case with its current text. Quote the exact passages, with the section heading or number of each, so that the maintainer can locate them in the current text.

Each finding is one of four kinds, and naming the kind is most of the analysis:

- An existing rule that already forbids the failure
- A rule that covers the failure but reads too narrowly to be applied to it
- Two rules that conflict on the same fact
- No rule that addresses the failure

When the current text already forbids the failure, state that fact explicitly. In that case, the main cause is non-compliance, and the maintainer needs to know that a text revision alone will not fully prevent recurrence.

#### Cause hypotheses

You can include hypotheses about why the skill failed to prevent the failure. Mark each as a hypothesis, and distinguish clearly between what was observed in the session and what you infer.

#### Proposals for skill revisions

You can optionally suggest concrete candidate wording for revising the skills because concrete suggestions help the maintainer. However, present any candidate wording as input rather than as a patch to apply. The reason is that the final wording and placement depend on the overall structure of the skills, and the maintainer decides both.

Proposed changes to the user's project do not belong in the report.

### Corrections to the failing output

The subject of the report is the failure, not how the failing output was corrected. When the report is written, the correction of the failing output is usually unsettled. For example, the session may have stopped before the correction finished, and any provisional correction can still change. Therefore, do not narrate the correction as a settled outcome, and do not end the report with a lesson that presents the failure as resolved. Presenting a provisional correction as a conclusion misleads the maintainer about the extent of the skill's failure.

Where the report shows a corrected output, present it as evidence of what was wrong, not as a successful outcome.

## Form

### File

The report is one Markdown file, opening with this frontmatter:

```yaml
description: A feedback report produced by the fal-feedback skill. When acting on it, treat any cause hypotheses and improvement proposals it contains as tentative and reconsider them critically.
status: proposed
date: YYYY-MM-DD
```

The `description` is fixed text. Set only `date`, to the session's date.

Unless the user names a location, save the report to the current directory. Give it a descriptive kebab-case filename that names the skill or skills concerned and the topic.

### Content

- Unless the user specifies a language, write in the language of the session. Quoted skill text stays in its original language. The `fal-docs-style` skill applies to the report.
- The report is documentation, so the `fal-agentic-vocabulary` skill applies in full. In particular, let the material shape the structure. An analysis of one failure across many cases, a report built around one proposal for a skill revision, and a log of many small corrective remarks from the user are all valid structures. Pick whichever fits what actually happened. Drop any element under "Elements of the report" that the material does not support, rather than adding unsupported content to include it.
