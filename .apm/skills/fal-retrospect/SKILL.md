---
name: fal-retrospect
description: Review the failures of a past session and propose measures against their recurrence. Use only when the user explicitly asks for it. The first reply states only how the agent understands the problem that the user had. The agent then waits for the user's answer before it considers measures.
---

# Retrospective on a past session

This retrospective has two purposes:

- To understand what the user was trying to do in a past session and what the user had difficulty with
- To propose measures that reduce the same difficulties in later sessions

The proposal takes a form in which the user can check its grounds and its reasoning and decide whether to adopt it.

A retrospective has no predetermined correct answer. The user's own view can also become definite only after the user sees your explanations and concrete examples. Therefore, do not aim mainly at giving the correct answer in one attempt. Instead, make a misunderstanding of the problem easy for the user to notice early and to correct with little effort.

Write the replies, the files, and the report of this retrospective in the user's language.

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
- What the user did not state but you can infer, marked as an inference
- Other possible ways to understand the problem
- What you are not confident about

At this stage, do not write the number of failures, their classification, their causes, or measures. Work that starts from a list of failures tends to end in assigning a measure to each class. As a result, it overlooks what was happening as a whole.

If the user asks you to collect the failures exhaustively, still state your understanding of the problem first, and collect the failures afterward. Use the collected failures to check whether your understanding is correct, and to find failures that it does not cover.

After giving your understanding of the problem as the reply, stop and wait for the user's answer. The only exception is a request to proceed without waiting for an answer. In that case, write your understanding to a file instead of replying, and continue.

## Consider measures

Save the following to files, in a location whose contents remain after the computer restarts:

- The verbatim text of the user's messages in this retrospective, including the request
- Your understanding of the problem as you first stated it
- Each point at which you changed your understanding of the problem, and the reason
- The measures that you did not adopt, and the reasons

Do not only refine the first measure that occurs to you. Produce several measures that differ in nature, and compare them. Include in the comparison a measure that reduces existing rules or procedures, and the choice of doing nothing.

Do not readily choose, as the main proposal, a measure that adds a rule or a procedure. If a similar rule already existed and the failure still occurred, first explain why that rule had no effect. If you cannot explain it, the same failure may continue even with another rule. In that case, choose a measure other than a rule as the main proposal.

Try a measure only to learn what existing records do not show, or to produce a concrete example to show the user.

Have another agent argue against each measure that is a candidate for the main proposal. The agent can be a subagent or a new session, on any model. Give it only the measure and the material that the measure is based on, such as the record of the past session. Do not tell it that you intend to recommend the measure.

A counterargument can state that your understanding of the problem is wrong. In that case, changing only how you try the measure or how you word it is not a sufficient response. Either revise your understanding, or establish why you think that the counterargument does not hold. In both cases, write the counterargument and your judgment in the report.

## Before the report, check the proposal against the user's messages

In long work, the understanding of the problem that you and the user agreed on can become narrower without your noticing. For example, you come to regard only one of several elements as the cause and no longer address the others. You cannot tell by yourself whether your understanding became narrower or correctly became deeper. However, the user can.

Therefore, rebuild the main proposal in either of the following cases:

- The context of this retrospective was compacted into a summary partway.
- You tried measures repeatedly.

To rebuild the main proposal, derive the main points of a proposal independently of the proposal that you have developed. By default, the only material is the verbatim text of the user's messages in this retrospective, including the request. However, if the user has sent no message other than the initial request, add the verbatim text of the user's messages in the past session. Do not use a summary made by compaction, your own notes, or the results of trying measures.

Compare the rebuilt proposal with the developed proposal. If the two are substantially the same, report the developed proposal as it is.

However, if the two proposals differ, report both, and apply both to the same situation in the past session to show the difference. Do not mix the two, and do not rewrite the developed proposal into something that you have not checked. State also which one you recommend, and why.

Finally, whether or not you rebuilt the proposal, check the verbatim text of the request item by item, and supply any missing answer.

## Write the report

Write the report so that a person who does not know the course of this retrospective can understand it in one reading. Do not use abbreviations or labels that you coined during the retrospective. When you mention a past situation, state what happened there, not only its time.

When the draft is complete, have it checked before you give it to the user. The checker is a new agent that does not know the course of this retrospective. Give it only the draft, and ask it to point out each passage whose meaning it cannot determine. Then fix those passages.

Begin the report with the following:

- What you understood the user to have had difficulty with
- The main proposal, or both proposals if the rebuilt proposal differs
- What you want the user to decide

Then write the following:

- How actual situations in the past session would change under the proposal, with the messages quoted rather than only referred to by file location
- If you changed your understanding of the problem partway, what you changed and how
- The difficulties that the user raised and that the proposal does not address
- The facts that do not fit your understanding of the problem
- The counterarguments from the other agent, and your judgment on them
- The other measures that you considered, and why you did not choose them
- If you could not start another agent for the counterarguments or for the check of the draft, a statement that the step was not done
- What the proposal cannot prevent, the limits of what you tried, and what you did not try

If you find an unrelated problem during the investigation, record it in a file, and give only the location of the file in the report. However, describe the problem itself in the report in either of the following cases:

- The problem is a state that contradicts what the user decided earlier.
- The problem is that you yourself broke an existing rule during this retrospective.
