---
name: fal-retrospect
description: Review failures from a past session and propose measures to prevent recurrence. Use only when explicitly requested by the user.
---

# Retrospective on a past session

This retrospective serves two goals:

- Understand what the user wanted to accomplish in a past session and what difficulties they encountered
- Propose concrete measures that reduce those difficulties in future sessions

Throughout this skill, "the problem" refers jointly to what the user wanted in the past session and the difficulties they faced.

Present proposals with clear evidence and reasoning so the user can evaluate and decide on them. A retrospective has no predetermined answer, and seeing your analysis often clarifies the user's own view. Rather than trying to be completely accurate in the first turn, make any misunderstanding immediately visible and easy for the user to correct early.

Write all replies, working records, and reports in the user's language.

## Keep records in files

Expect the context of a retrospective to undergo multiple compactions. Compaction summaries omit details without showing what is missing. Therefore, save everything needed in files, and work from those files rather than from memory or summaries.

Store working files in one directory that persists across reboots and is outside Git or ignored by Git, so private transcripts are never committed accidentally.

Write each of the following to disk as soon as you have it:

- Verbatim user messages from this retrospective, starting with the initial request
- The extracted conversation from the past session
- Every version of your understanding of the problem from the initial draft onward, recording what changed, why, and what the user confirmed or corrected
- Exact locations in the extracted conversation file for the situations supporting each point of your understanding
- Facts gathered from the past agent's internal thinking and logs of tool operations
- Observed facts that conflict with or fall outside your current understanding of the problem
- Every candidate measure considered, with its evidence, counterarguments, trial results, and why it was adopted or set aside
- The exact versions of the materials used in each review or trial, or references that let you retrieve those versions
- Any step you could not complete and what blocked it
- Remaining work
- The filesystem path to this skill

If compaction occurs before an item is saved, recover it from its primary source (such as this session's transcript) rather than the summary.

Include the path to the directory holding these files in your chat replies so that compaction summaries are more likely to retain it. After any compaction, reread both this skill and your saved records before continuing. You do not need to reread the entire conversation from the past session each time.

## Read the conversation from the past session

Locate the transcript or export for the session named by the user. If you cannot find it, ask the user for its path or an export. If the choice of session is open, prefer sessions with unaddressed difficulties not yet covered by a retrospective. See "State only your understanding of the problem in the first reply" for when a measure counts as taken.

Write the user's messages and agent replies verbatim and in order to a file, including queued mid-turn prompts and answers to questions. Then read that file from start to finish.

For Claude Code sessions, run the bundled extractor script as follows to capture all those message types.

```sh
python3 <directory of this skill>/scripts/claude-session-text.py <session name or ID> > <output file>
```

One session can span multiple transcripts with the same name, whereas an ID selects only one file. List all matching transcripts first with `--list <name or ID>` or `--list --project <session working directory>`. The listing prints each transcript's ID, UTC start time, initial working directory, and custom names, or a generated title when unnamed.

To extract the session, pass the session name or generated title. If it also matches other sessions, pass explicit transcript IDs instead. If `--list --project` for the session's directory omits the session or the script prints a warning, extract missing content directly from `~/.claude/projects`.

Read the past agent's thinking and logs of tool operations only for the periods in which the conversation leaves causes unclear. Doing so keeps large tool payloads from filling your context. For Claude Code sessions, extract those periods with `--details`, `--since`, and `--until`. Raw transcripts contain entries that the script never prints (such as hook output). The script also skips subagent transcripts, which are in the session's `subagents` directory.

## State only your understanding of the problem in the first reply

After reading the conversation, state these five points in your own words with citations to specific messages:

- What the user wanted to accomplish
- The difficulties encountered, viewed as a coherent whole
- Unstated points inferred from the record, explicitly marked as inferences
- Plausible alternative ways to interpret the problem
- Points you have low confidence in

State what the difficulties share precisely enough to explain each incident. Neither a generic truism writable without reading the session nor a list of incidents alone meets that requirement. Mark this shared pattern as an inference describing commonality rather than root cause. If no shared pattern emerges, state that plainly rather than inventing vague phrasing.

Before sending the first reply, check the past conversation and earlier retrospectives to see which difficulties already received a process measure or prior retrospective. A process measure (such as a changed rule, setting, or standing note) addresses the workflow itself, unlike a one-off fix to an output.

Center your understanding on difficulties without a prior measure or retrospective, plus any difficulty that recurred despite an earlier measure. Mention the other difficulties only briefly. State which measure was taken, or state that an earlier retrospective covered them and whether its measure was adopted.

Omit failure counts, categories, causes, and candidate measures from this first reply. Starting from categorized failure lists biases later work toward piecemeal patches for each category while missing what happened as a whole. Even if the user asked for an exhaustive failure list, state your understanding first and compile the list afterward to test coverage.

After presenting your understanding, stop and wait for the user's reply. The sole exception is an explicit instruction to proceed without waiting, in which case record your understanding without replying and continue.

## Return to what happened in the past session

Seek shared causes of recurring difficulties because separate fixes for individual incidents can leave a shared cause unresolved.

Your written summary of the problem is never a self-sufficient specification, because restatements fail in two opposite ways:

- Becoming so abstract that they could apply to any session, allowing measures that match the summary words while changing nothing in practice
- Focusing so narrowly on one vivid incident that sibling incidents sharing the same root cause go unaddressed

Even if the user agrees with your summary, compare it with the past incidents to identify omissions.

While working, it is easy to stop addressing the actual problem without noticing. Examples of how that happens include the following:

- Context compaction preserving your abstract summary while dropping the raw incidents
- Iterative revisions narrowing focus exclusively onto the user's latest follow-up question
- Effort already spent on one candidate measure making its refinement feel like the goal

When any such situation arises, or whenever the user doubts your direction, reread the raw incidents in the conversation file rather than your notes. Question the direction of the entire proposal, not just individual details.

Test both your understanding and every candidate measure against those concrete past situations. Discard any measure that would have altered none of the actual situations, regardless of effort already spent. If a measure changes only one situation, rework it around shared patterns. Keep a measure for a single incident only when that difficulty is severe on its own.

State openly in the report anything the user wanted or struggled with that the proposal no longer covers.

## Consider measures

Consider several ways to address the difficulty. Include simplifying existing rules or procedures and leaving things unchanged. Look for alternatives that address different plausible causes or change the conditions that allowed the problem to recur. Compare them on the same past incidents, including what each would leave for the user to do and what it would cost to maintain.

Recommend adding a rule or procedure only if you can explain why alternatives that add neither are insufficient. If a similar rule or procedure already failed, first explain why it failed. If the reason remains unclear, choose an alternative that adds neither or withhold the recommendation.

## Check the proposal before asking the user to decide

Before presenting the first proposal, follow the review and trial procedures in this section. Apply the same checks to any new recommendation. After edits, compare the proposal with the version you checked and repeat any review or trial whose findings may no longer apply.

### Seek counterarguments

Unless starting another agent is impossible, have a fresh agent argue against each candidate measure for the main proposal. This requirement also applies to any measures you plan to recommend from the independent proposal. Do not tell that agent which measures you favor. Pass that agent only these seven inputs:

- The candidate measure and the part of the problem it targets. For a document change, include the entire revised document and either the original or a diff.
- Your current understanding of the problem
- Any differences between your current understanding and the version last confirmed by the user
- Points in your understanding that originated as your own inferences
- Exact locations in the conversation file for the situations supporting your understanding
- Verbatim user messages from this retrospective
- Primary source material underlying the measure, such as the extracted conversation file from the past session

For a document change, ask the same agent to review the wording and organization of the entire revised document. Also ask that agent to identify any unnecessary work the document leaves for readers or maintainers.

Evaluate each objection and revise the measure when warranted. If an objection challenges your understanding of the problem, revisit the incidents and either revise your understanding or explain why the evidence supports it.

### Test the proposed change

Before a trial, identify what would count as an improvement for the user in a specific past incident. If the outcome depends on how someone follows revised instructions, try them in the intended setting. For other measures, if the existing evidence leaves the likely benefit unclear, run a trial. Skip trials the user has ruled out.

For agent instructions, give separate fresh agents the same task and the information available at the time of the incident. Give each agent only one version of the instructions, original or revised, and withhold your preferred outcome.

If you cannot run a required trial in the intended setting, record the obstacle. If you can still answer a relevant question in another setting, use that setting. Base your decision on what the available evidence supports in the intended setting.

Compare the actual results against the improvement you expected. Also look for unexpected changes. A partial or indirect benefit can matter even when the original failure recurs. For example, an agent might still give a wrong first answer. Even so, it might consider an option the user previously had to suggest, or it might explain an uncertainty the user had to investigate.

Assess how each observed difference affects the user's work, what remains difficult, and what got worse. If you tested several changes together, limit your conclusions to the combination.

### Decide what to recommend

Judge the expected benefit of a measure separately from whether you have explored the alternatives thoroughly enough. Reconsider your explanation of the problem in light of the remaining difficulties and the strongest objections. If a plausible alternative or an unexamined assumption could change your recommendation, investigate it before deciding.

Compare the measure with the strongest alternative and explain whether the expected benefit warrants the cost. If the evidence gives no reason to expect improvement, revise the measure or withhold the recommendation. If the user requests further tests, update the proposal and recommendation to reflect the results.

## Compare the proposal with an independent one

Progressive narrowing is hard to notice from inside your own chain of work. If you revised or tested extensively without showing the user, build a second proposal for comparison. Before presenting a revision that changes which difficulty is central or which difficulties receive measures, do the same.

Derive the second proposal independently across the whole problem, even if the user's latest remark concerned one part. By default, base it only on the verbatim user messages from this retrospective. When those messages do not describe the problem (such as when they only confirm your summary), also include the past session's verbatim user messages. Exclude your working notes, compaction summaries, and trial results.

To check whether your focus has narrowed, compare the proposals on two dimensions:

- Which difficulty each treats as central
- Which difficulties each addresses with a measure

Follow "Decide what to recommend" to evaluate any new measures from the independent proposal that could change your recommendation. Apply the same checks to any measures you recommend, regardless of which proposal they came from.

If both proposals agree on both dimensions, present only the main proposal as revised in light of that evaluation. If they differ on either dimension, include both in the report and apply each to the same past situation without creating an untested combination. Explain which proposal you recommend, if any, and why.

## Write the report

Before drafting, check the user's original request line by line to ensure that every question is answered. Write self-contained prose intelligible in one reading to an outsider. Avoid session shorthand and skill-specific jargon. Describe past situations concretely rather than citing timestamps or file locations alone.

Familiarity hides gaps where your text merely reminds you of what happened rather than stating it. Before delivering any first or revised proposal, test the first text the user will read (reply or report) on a fresh agent. Skip this check only when starting another agent is impossible. Give that agent no background. Ask it to identify every passage whose meaning it cannot determine and to restate these four points:

- What the user wanted, and what difficulties the user encountered
- How the proposed measures address those difficulties
- What remains unsolved
- What the user is asked to decide

If your reply comes first, pass the report file only after the fresh agent restates the reply. Then ask it to identify unclear passages in the report. Compare the restatement against raw incidents from the past session. If the restatement matches your prose yet misses what actually happened, fix your understanding or measures before rewriting. Revise any passage the agent could not understand or restate accurately.

Open the report with the following elements, in order:

- Your holistic understanding of what the user wanted and struggled with
- How the measures in the main proposal address the difficulties, including each measure's relative importance
- The same account for the independent proposal whenever the two diverge on central difficulty or coverage
- Any other user goals or requests a proposal leaves unaddressed and why
- Every inference underlying your recommendation or any proposal, including inferences confirmed by the user, marked as having begun as your inference
- The specific decisions requested from the user

When explaining how the measures address the difficulties, cover the following points:

- For each difficulty, describe what happened, explain what the incidents reveal about its cause, and give the measure. When relevant user messages are available, quote them. Identify any uncertainty about the cause. Group difficulties that share a cause. Explain any difficulty left without a measure and flag any measure kept for a single severe incident.
- For each measure or combination, state the scope of any review by the agent you asked for counterarguments. Also summarize what you observed in any trials. Explain how the evidence and its limits affect your choice among the strongest alternatives, including any decision to withhold a recommendation.

Follow the opening section with the supporting record:

- Walkthroughs of past incidents under the proposal. Quote the relevant messages directly and distinguish observed results from predictions and examples you wrote yourself.
- The complete text of each proposed document revision or a link to it
- How and why your understanding of the problem changed partway through, if it changed
- Observed facts that remain unexplained by your understanding
- Counterarguments raised by the agent that argued against the proposal, and your judgment on each
- Alternative measures considered and why they were rejected
- Which checks you could not perform or the user excluded, why, and what the available evidence supports. If you used a different setting, explain which findings apply to the intended use and why.
- What each included proposal cannot prevent, along with the boundaries of what you tested and left untested

Open any reply presenting a first or revised proposal with a summary of the report's opening points in the same order. Include the scope of the review, the trial findings that affected your judgment, and why you favor one option or recommend none. Flag any differences in which difficulties the proposals address. Also identify any assumptions the user may need to correct. Leave the details to the report.

Record unrelated issues found along the way in a separate file and cite only its path in the report. Two exceptions must be described directly in the report: states contradicting an earlier user decision and rules you broke during this retrospective.
