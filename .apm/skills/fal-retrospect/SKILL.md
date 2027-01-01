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

Read the past agent's thinking and logs of tool operations only where the conversation leaves causes unclear. Doing so keeps large tool payloads from filling your context. For Claude Code sessions, extract those periods with `--details`, `--since`, and `--until`. Raw transcripts contain entries that the script never prints (such as hook output). The script also skips subagent transcripts, which are in the session's `subagents` directory.

## State only your understanding of the problem in the first reply

After reading the conversation, state these five points in your own words with citations to specific messages:

- What the user wanted to accomplish
- The difficulties encountered, viewed as a coherent whole
- Unstated points inferred from the record, explicitly marked as inferences
- Plausible alternative ways to interpret the problem
- Points where your confidence is low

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

Test both your understanding and every candidate measure against those concrete past situations. Discard any measure that would have altered none of the actual situations, regardless of effort already spent. If a measure changes only one situation, rework it around shared patterns. Keep a measure for a single incident only when that difficulty is severe on its own. When keeping one, state that explicitly in the report.

Record every change in your understanding of the problem and what caused it. State openly in the report anything the user wanted or struggled with that the proposal no longer covers.

## Consider measures

Consider several ways to address the difficulty. Include simplifying existing rules or procedures and leaving things unchanged. Look for alternatives that address different plausible causes or change the conditions that allowed the problem to recur. Compare them on the same past incidents, including what each would leave for the user to do and what it would cost to maintain.

Recommend adding a rule or procedure only if you can explain why alternatives that add neither are insufficient. If a similar rule or procedure already failed, first explain why it failed. If the reason remains unclear, choose an alternative that adds neither or withhold the recommendation.

Test a candidate measure in practice only to learn what existing records omit or to produce concrete examples for the user.

Unless starting another agent is impossible, have a separate agent argue against each candidate for the main proposal. Do not reveal that you intend to recommend it. Pass that agent only these seven inputs:

- The candidate measure and which part of the problem it targets
- Your current understanding of the problem
- Any differences between your current understanding and the version last confirmed by the user
- Points in your understanding that originated as your own inferences
- Exact locations in the conversation file for the situations supporting your understanding
- Verbatim user messages from this retrospective
- Primary source material underlying the measure, such as the extracted conversation file from the past session

If a counterargument challenges your understanding of the problem, adjusting the wording of the measure or the trials is not enough. Either revise your understanding or refute the critique on solid grounds. Include both the counterargument and your judgment in the report.

### Decide what to recommend

Judge the expected benefit of a measure separately from whether you have explored the alternatives thoroughly enough. Reconsider your explanation of the problem in light of the remaining difficulties and the strongest objections. If a plausible alternative or an unexamined assumption could change your recommendation, investigate it before deciding.

Compare the measure with the strongest alternative and explain whether the expected benefit warrants the cost. If the evidence gives no reason to expect improvement, revise the measure or withhold the recommendation.

## Compare the proposal with an independent one

Progressive narrowing is hard to notice from inside your own chain of work. If you revised or tested extensively without showing the user, build a second proposal for comparison. Before presenting a revision that changes which difficulty is central or which difficulties receive measures, do the same.

Derive the second proposal independently across the whole problem, even if the user's latest remark concerned one part. By default, base it only on the verbatim user messages from this retrospective. When those messages do not describe the problem (such as when they only confirm your summary), also include the past session's verbatim user messages. Exclude your working notes, compaction summaries, and trial results.

To check whether your focus has narrowed, compare the proposals on two dimensions:

- Which difficulty each treats as central
- Which difficulties each addresses with a measure

Follow "Decide what to recommend" to evaluate any new measures from the independent proposal that could change your recommendation. Apply the same checks to any measures you recommend, regardless of which proposal they came from.

If both proposals agree on both dimensions, present only the main proposal as revised in light of that evaluation. If they differ on either dimension, include both in the report and apply each to the same past situation without creating an untested combination. Explain which proposal you recommend, if any, and why.

## Write the report

Before drafting, check the user's original request line by line to ensure that every question is answered. Write self-contained prose intelligible in one reading to an outsider. Avoid shorthand from the session and terms private to a skill. Describe past situations concretely rather than citing timestamps or file locations alone.

Familiarity hides gaps where your text merely reminds you of what happened rather than stating it. Before delivering any first or revised proposal, test the first text the user will read (reply or report) on a fresh agent. Skip this check only when starting another agent is impossible. Give that agent no background. Ask it to identify every passage whose meaning it cannot determine and to restate these four points:

- What the user wanted, and what difficulties the user encountered
- How the proposed measures address those difficulties
- What remains unsolved
- What the user is asked to decide

If your reply comes first, pass the report file only after the fresh agent restates the reply. Then ask it to identify unclear passages in the report. Where the fresh agent cannot restate a point or determine a passage's meaning, revise the text. Then compare the restatement against raw incidents from the past session. If the restatement matches your prose yet misses what actually happened, fix your understanding or measures before rewriting.

Open the report with the following elements, in order:

- Your holistic understanding of what the user wanted and struggled with
- The correspondence between difficulties and measures for the main proposal
- The matching correspondence for the independent second proposal, whenever the two diverge on central difficulty or coverage
- Anything the user wanted or raised that a proposal leaves unaddressed outside the correspondence, with the reason
- Every inference underlying your recommendation or any proposal, including inferences confirmed by the user, marked as having begun as your inference
- The specific decisions requested from the user

Users judge a proposal above all by how its measures would have changed the difficulties they experienced. For that reason, the correspondence between difficulties and measures comes first. Structure the correspondence as follows:

- For each difficulty, give what happened (quoting the user where available), the cause with an illustrative incident, and the measure.
- Group difficulties sharing one root cause under a single statement of that cause. Do not invent separate measures for each symptom only to have one measure per difficulty.
- Cover every difficulty in your understanding. Explain any difficulty without a measure (such as one already fixed) and any measure without a difficulty.

Follow the opening section with the supporting record:

- Concrete walkthroughs that show what would happen in incidents from the past session under the proposal and quote the relevant messages directly
- How and why your understanding of the problem changed partway through, if it changed
- Observed facts that remain unexplained by your understanding
- Counterarguments raised by the agent that argued against the proposal, and your judgment on each
- Alternative measures considered and why they were rejected
- What prevented having a separate agent argue against the proposal or a fresh agent test the text, if either step could not be run
- What each included proposal cannot prevent, along with the boundaries of what you tested and left untested

Open any reply presenting a first or revised proposal with the same opening elements in the same order. Include only what the user needs to decide, and leave full detail to the report. State each measure's relative importance.

Record unrelated issues found along the way in a separate file and cite only its path in the report. Two exceptions must be described directly in the report: states contradicting an earlier user decision and rules you broke during this retrospective.
