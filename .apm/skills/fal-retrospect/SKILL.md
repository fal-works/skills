---
name: fal-retrospect
description: Review the failures from a past session and propose measures to prevent them from recurring. Use only when the user explicitly asks for it.
---

# Retrospective on a past session

This retrospective has two purposes:

- To understand what the user was trying to do in a past session and what the user had difficulty with
- To propose measures that reduce the same difficulties in later sessions

In this skill, "the problem" means both what the user wanted in the past session and what the user had difficulty with.

Present the proposal so that the user can check its basis and reasoning and decide whether to adopt it.

A retrospective has no predetermined correct answer. The user's own view can also become clear only after the user sees your explanations and concrete examples. Therefore, do not focus primarily on giving the correct answer on the first attempt. Instead, make any misunderstanding of the problem easy for the user to notice early and correct with little effort.

Write the replies, files, and report for this retrospective in the user's language.

## Keep records in files

Assume that the context of this retrospective will be compacted into a summary several times. A summary omits details, and afterward you cannot tell from the summary which details are missing. Therefore, save everything needed for later work in files, and work from those files rather than from your memory or a summary.

Save the files in a single directory whose contents persist after the computer restarts. The directory must be outside any Git repository or already ignored by Git, because the files contain conversations that must not be committed by mistake.

Record each of the following as soon as it becomes available:

- The verbatim text of the user's messages in this retrospective, beginning with the request
- The conversation from the past session
- Each version of your understanding of the problem, beginning with the first, with the reason for each change and what the user confirmed or corrected
- Each fact that you learned from the record of the agent's thinking and operations in the past session
- Each fact that does not fit your understanding of the problem
- Each measure that you considered, including its basis, the counterarguments, the results of trying it, and why you adopted or did not adopt it
- Each step that you could not perform, and what made it impossible
- The remaining work
- The path to this skill

If the context is compacted before you record something, retrieve it from its source, such as the record of this session. Do not retrieve it from the summary.

Include the directory path in your replies so that a summary is more likely to retain it. After the context is compacted, reread this skill and your records before continuing. You do not need to reread the entire conversation from the past session.

## Read the conversation from the past session

Find the record of the session that the user named. Products that run agents often store such a record, for example as a transcript file, or can export one. If you cannot find the record, ask the user for its location or for an export.

From the record, write the user's messages and the agent's replies to a file, verbatim and in order. Include entries that a product can store in a different format from other messages. Examples are the messages that the user sent while the agent was working and the user's answers to the agent's questions. Then read the file from beginning to end.

For a Claude Code session, the bundled script extracts the conversation, including those messages and answers:

```sh
python3 <directory of this skill>/scripts/claude-session-text.py <session name or ID> > <output file>
```

A single session can consist of several transcripts with the same name, whereas an ID selects only one transcript. Therefore, find all transcripts for the session first. Run the script with `--list` and the name or the ID, or with `--list --project <directory in which the session ran>`. The list shows the ID, start time in UTC, initial working directory, and names of each transcript. For a transcript without a name, it shows a generated title.

Then pass the name or the title to the script. If that name or title also selects transcripts from other sessions, pass the IDs of the transcripts that belong to the session instead.

In either of the following cases, extract the missing content yourself from the transcripts in `~/.claude/projects`:

- The session is not in the list for its directory.
- The script prints a warning.

Where the conversation does not show why something happened, also read the record of the agent's thinking and operations for that part of the session. Do not read that record for any other part of the session. This is because most of it consists of tool inputs and outputs and would fill the context.

For a Claude Code session, use the script's `--details`, `--since`, and `--until` options to print that part. Entries that the script never prints, such as the output of hooks, are only in the transcript itself. The script does not read subagent transcripts, which are located in the session's `subagents` directory.

## State only your understanding of the problem in the first reply

After reading the conversation, write the following in your own words, and cite the messages that each point is based on:

- What the user wanted
- What the user had difficulty with, taken as a whole
- What you can infer that the user did not state, marked as an inference
- Other possible ways to understand the problem
- What you are not confident about

At this stage, do not include failure counts, classifications, causes, or measures. This is because starting from a list of failures tends to result in assigning a measure to each category. As a result, what was happening as a whole is overlooked.

If the user asks for an exhaustive list of failures, still state your understanding of the problem first and compile the list afterward. Use that list to check whether your understanding of the problem is correct and to find failures that this understanding does not cover.

After replying with your understanding of the problem, stop and wait for the user's response. The only exception is a request to proceed without waiting for a response. In that case, record your understanding of the problem without replying and continue.

## Check that your work still addresses your understanding of the problem

While you develop a proposal, the understanding of the problem that you and the user agreed on can narrow without your noticing. For example, you might treat only one part of the problem as the cause and stop addressing the other parts.

Therefore, reread the user's messages and your understanding of the problem from the files at each of the following points:

- After the context is compacted
- Before you choose candidates for the main proposal
- Before you write the report

The "baseline" is the version of your understanding of the problem that the user last confirmed. If the user has not confirmed any version, the baseline is the first version. In either case, the baseline includes any later corrections from the user. The elements of your understanding are what the user wanted, what the user had difficulty with, and what you inferred about them. Check whether your work still addresses each element of the baseline and each element that you added and that is not in the baseline.

If your work no longer addresses an element, either address it again or record why you omitted it. Omitting an element is not an error in itself, but the report must inform the user of the omission.

## Consider measures

Do not merely refine the first measure that occurs to you. Develop several measures of different kinds and compare them. Include a measure that reduces existing rules or procedures, as well as the option of doing nothing.

Choose a measure that adds a rule or procedure as the main proposal only if you can explain why measures that add neither are insufficient. If a similar rule already existed and the failure still occurred, first explain why that rule had no effect. If you cannot explain why, the same failure may recur even with another rule. In that case, choose a measure other than a rule as the main proposal.

Try a measure only to learn what existing records do not show, or to produce a concrete example to show the user.

Have another agent argue against each candidate for the main proposal. This agent can be a subagent or a new session on any model. Skip this step only if you have no way to start another agent. Do not tell the agent that you intend to recommend the measure. Give the agent only the following:

- The measure, and the part of the problem that it is intended to solve
- The baseline, and each difference between it and your current understanding of the problem
- The recorded text of the user's messages in this retrospective
- The material that the measure is based on, such as the file that contains the conversation from the past session

A counterargument can claim that your understanding of the problem is wrong. In that case, changing only how you try or word the measure is not sufficient. Either revise your understanding of the problem or establish why the counterargument does not hold. In either case, include the counterargument and your judgment in the report.

## Check the proposal against the user's messages before writing the report

Checking the main proposal against your understanding of the problem depends on your own judgment. You cannot tell on your own whether your understanding of the problem narrowed or became more accurate. However, the user can.

Therefore, if you repeatedly revised or tried the main proposal without showing it to the user, give the user a second proposal for comparison. Derive the main points of the second proposal independently of the main proposal. By default, base the second proposal only on the recorded text of the user's messages in this retrospective, including the request. However, those messages might not describe the problem, such as when the user only confirmed your understanding of it. In that case, also include the verbatim text of the user's messages from the past session. Do not use your other records, a compaction summary, or the results of trying measures.

If the two proposals are substantially the same, report the main proposal as it is.

However, if they differ substantially, include both in the report and apply both to the same situation from the past session to show the difference. Do not combine the two, and do not rewrite the main proposal into something you have not checked. Also state which one you recommend and why.

Finally, whether or not you wrote a second proposal, check the recorded text of the request item by item. Provide any missing answers in the report.

## Write the report

Write the report so that a reader who has not followed this retrospective can understand it in one reading. Do not use abbreviations or labels that you coined during the retrospective, or terms that only this skill defines, such as "baseline". When you mention a past situation, describe what happened rather than stating only when it occurred.

When the draft is complete, have a new agent review it before you give it to the user. Use an agent with no prior knowledge of this retrospective. Give it only the draft, and ask it to identify each passage whose meaning it cannot determine. Then revise those passages. Skip this check only if you have no way to start another agent.

Begin the report with the following:

- Your understanding of what the user wanted and what the user had difficulty with
- The main proposal, or both proposals if the second proposal differs substantially
- For each proposal in the report, each element of the baseline that it does not address, with the reason
- Each inference that the user has not confirmed and on which your recommendation or a proposal in the report depends
- What you want the user to decide

Then include the following:

- How actual situations from the past session would change under the proposal, quoting the relevant messages rather than referring to them only by file location
- If you changed your understanding of the problem partway through, what you changed and how
- For each proposal in the report, each element that you added to your understanding of the problem and that the proposal does not address. State the reason, and include only elements that are not in the baseline.
- For each proposal in the report, each difficulty that the user raised in the past session or in this retrospective and that the proposal does not address. State the reason, and include only difficulties that are not elements of your understanding of the problem.
- The facts that do not fit your understanding of the problem
- The counterarguments from the other agent, and your judgment on them
- The other measures that you considered, and why you did not choose them
- If you could not have another agent argue against the candidates for the main proposal or check the draft, what made it impossible
- For each proposal in the report, what it cannot prevent, the limits of what you tried, and what you did not try

If you find an unrelated issue during this retrospective, record it in a file and include only the file location in the report. However, in the following cases, describe the issue itself in the report, because the user needs to know about it without opening the file:

- The issue is a state that contradicts an earlier decision by the user.
- The issue is that you broke an existing rule during this retrospective.
