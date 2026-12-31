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
- The locations in the conversation file of the situations that each point of your understanding is based on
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

The user might leave the choice of sessions to you. In that case, prefer sessions with difficulties for which no measure was taken and that no earlier retrospective covered. The section "State only your understanding of the problem in the first reply" states when a measure counts as taken.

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

State what the difficulties have in common, precisely enough that each difficulty can be explained from it. A sentence that could be written without reading the session does not do this. A list of separate incidents does not do this either. Mark this common point as an inference. It describes what the difficulties share, not why they arose. If you find no such point, say so instead of forming a phrase that covers them all.

Before you write the first reply, determine whether a measure was already taken for each difficulty. A measure was taken if, at the time, the user or agent treated the difficulty as a problem of the process and responded to it. Examples of a response are a changed rule, a changed setting, and a note for later sessions. A correction of only the immediate output is not such a response. Determine also whether an earlier retrospective covered the difficulty. Determine both from the conversations that you read and from the records of earlier retrospectives that you can find.

The user asks for a retrospective to learn what is still unsolved. If the first reply presents difficulties that the user already addressed, the user has to redirect the retrospective. Therefore, base your understanding mainly on the difficulties for which no measure was taken and that no earlier retrospective covered. Mention the other difficulties only briefly. For each of them, say which measure was taken, or that an earlier retrospective covered it and whether a measure was adopted. However, a difficulty can occur again after a measure that was taken in the past session or adopted in an earlier retrospective. Base your understanding on such a difficulty as well.

At this stage, do not include failure counts, classifications, causes, or measures that you would propose. This is because starting from a list of failures tends to result in assigning a measure to each category. As a result, what was happening as a whole is overlooked.

If the user asks for an exhaustive list of failures, still state your understanding of the problem first and compile the list afterward. Use that list to check whether your understanding of the problem is correct and to find failures that this understanding does not cover.

After replying with your understanding of the problem, stop and wait for the user's response. The only exception is a request to proceed without waiting for a response. In that case, record your understanding of the problem without replying and continue.

## Return to what happened in the past session

The user asks for a retrospective because the past session had difficulties that the user expects to recur. The user wants to avoid those difficulties in later sessions. The separate difficulties of a session often have a common cause. Finding that cause is what a retrospective is for. A measure against one difficulty prevents only that difficulty, and the common cause then produces another.

A measure that only sounds effective makes the user doubt the whole proposal. For this reason, the user accepts a slower retrospective in exchange for depth and accuracy. The user often does not know the right way to proceed, and expects you to judge whether the direction of the work is right.

No text can replace that judgment. Your understanding of the problem is a restatement, and a restatement can fail in two ways:

- It can become a general description that could be written without reading the session. Such a description explains nothing that happened, and a measure can match its wording and change nothing.
- It can describe one difficulty so narrowly that it omits the other difficulties with the same cause. A measure then removes that one difficulty only.

In contrast, a useful understanding names what the difficulties have in common, precisely enough that each of them can be explained from it.

The user's agreement does not remove either risk, because the user agrees with the wording and cannot see what the wording omits. The user's own messages do not state the whole problem either. Users rarely state the problem in words, and most of that work is yours. Therefore, none of these texts is a standard that your work only has to match. Work that matches all of them can still fail to address the problem.

While you work, it is hard to notice that you have stopped addressing the problem. The following are examples of how this happens:

- A compaction summary keeps your restatement and omits the situations in which the user had the difficulties.
- A proposal that is reworked in response to the user's latest question tends to concern only that question.
- Long work on one measure makes improving that measure seem to be the goal.

At such points, and whenever the user doubts the proposal, reread the situations in which the user had the difficulties. Read them in the file that contains the conversation, not in your notes. Then doubt the direction of the whole proposal, and not only its parts. The user wants that doubt to be real. A record that a check was done has no value to the user.

The situations are the material for testing the understanding and the measures. However, they do not replace the understanding. An understanding that identifies the common cause explains several situations, including situations that do not resemble each other. A measure against that cause would have changed what happened in several of them.

A measure that would have changed none of the situations only matches the wording. Remove it, however much work you spent on it. A measure that would have changed only one of the situations usually addresses only that situation. Look for what the situation shares with the others, and rework the measure. Keep it as it is only if the difficulty in that situation is serious on its own, and say so in the report.

If your understanding of the problem changes, record the new version and what changed it. If the proposal no longer covers something that the user wanted or had difficulty with, the report must say so.

## Consider measures

Do not merely refine the first measure that occurs to you. Develop several measures of different kinds and compare them. Include a measure that reduces existing rules or procedures, as well as the option of doing nothing.

Choose a measure that adds a rule or procedure as the main proposal only if you can explain why measures that add neither are insufficient. If a similar rule already existed and the failure still occurred, first explain why that rule had no effect. If you cannot explain why, the same failure may recur even with another rule. In that case, choose a measure other than a rule as the main proposal.

Try a measure only to learn what existing records do not show, or to produce a concrete example to show the user.

Have another agent argue against each candidate for the main proposal. This agent can be a subagent or a new session on any model. Skip this step only if you have no way to start another agent. Do not tell the agent that you intend to recommend the measure. Give the agent only the following:

- The measure, and the part of the problem that it is intended to solve
- Your current understanding of the problem
- The differences between your current understanding and the version that the user last confirmed, if the user confirmed one
- The points of your understanding that began as your inference
- The locations in the conversation file of the situations that your understanding is based on
- The recorded text of the user's messages in this retrospective
- The material that the measure is based on, such as the file that contains the conversation from the past session

A counterargument can claim that your understanding of the problem is wrong. In that case, changing only how you try or word the measure is not sufficient. Either revise your understanding of the problem or establish why the counterargument does not hold. In either case, include the counterargument and your judgment in the report.

## Compare the proposal with an independent one

You cannot reliably tell on your own whether your understanding of the problem has narrowed. A second proposal that is made without your later work shows you and the user what the work changed.

Therefore, if you repeatedly revised or tried the main proposal without showing it to the user, write a second proposal for comparison. Before you give the user a revised proposal that changes which difficulty is central or which difficulties have a measure, do the same.

Derive the main points of the second proposal independently of the main proposal. The second proposal covers the whole problem, even if the user's latest message concerns one part of it. By default, base the second proposal only on the recorded text of the user's messages in this retrospective, including the request. However, those messages might not describe the problem, such as when the user only confirmed your understanding of it. In that case, also include the verbatim text of the user's messages from the past session. Do not use your other records, a compaction summary, or the results of trying measures.

Compare the two proposals in the following two respects, and not by the form of their measures:

- Which difficulty each proposal treats as central
- Which difficulties each proposal gives a measure for

If the proposals do not differ in these respects, report the main proposal as it is.

However, if they differ in either respect, do not decide on your own that the difference is unimportant. Include both in the report and apply both to the same situation from the past session to show the difference. Do not combine the two, and do not rewrite the main proposal into something you have not checked. Also state which one you recommend and why.

## Write the report

Before you write the report, check the recorded text of the request item by item. Provide any missing answers in the report.

Write the report so that a reader who has not followed this retrospective can understand it in one reading. Do not use abbreviations or labels that you coined during the retrospective, or terms that have a special meaning only in this skill. When you mention a past situation, describe what happened rather than stating only when it occurred.

You know the problem and the course of the work, so you cannot tell whether a text states them or only reminds you of them. A reader without that knowledge can tell. Therefore, before you give the user a proposal, first or revised, have a new agent read the text that the user will read first. Skip this step only if you have no way to start another agent. This text can be your reply rather than the report file. Use an agent with no prior knowledge of this retrospective, and give the agent only that text at first. Do not tell the agent what was discussed or how the proposal changed.

The purpose is to learn whether the text alone conveys all of the following:

- The problem
- How the measures address it
- What remains unsolved
- What the user is asked to decide

Therefore, ask the agent to restate these points from the text alone, and to identify each passage whose meaning it cannot determine. If the text is your reply, give the agent the report only after it has restated the reply. Then ask it to identify the passages of the report whose meaning it cannot determine.

Where the agent could not restate a point or determine a meaning, revise the text. Then compare the restatement with the situations from the past session in which the difficulties occurred. The restatement can match the text and still not match what happened in those situations. In that case, changing only the wording is not sufficient, because the understanding or the measures do not address the problem. Correct them first, and then rewrite the text.

Begin the report with the following:

- Your understanding of what the user wanted and of what the user had difficulty with, taken as a whole
- The correspondence between the difficulties and the measures of the main proposal, as described after this list
- The same correspondence for the second proposal, if the two proposals differ in which difficulty is central or in which difficulties have a measure
- For each proposal in the report, what the user wanted or raised that the correspondence does not show and the proposal does not address, with the reason
- Each inference on which your recommendation or a proposal in the report depends, including one that the user agreed to, marked as having begun as your inference
- What you want the user to decide

The user judges a proposal by whether its measures would have changed what the user had difficulty with. The correspondence shows that relation before anything else.

For each difficulty, the correspondence contains what happened in the past session, what you consider the cause, and the measure. Where the user described the difficulty, quote the user. With the cause, give a situation from the past session in which that cause produced the difficulty. Several difficulties often have one cause. State such a cause once, with the difficulties that it explains. Do not give each difficulty a measure of its own only because the correspondence has a place for one.

Include every difficulty in your understanding of the problem. If the proposal has no measure for a difficulty, say so and state the reason. An example of a reason is that a measure was already taken in the past session. If a part of the proposal corresponds to no difficulty, say so, and say why the proposal includes that part.

Then include the following:

- How actual situations from the past session would change under the proposal, quoting the relevant messages rather than referring to them only by file location
- If you changed your understanding of the problem partway through, what you changed and how
- The facts that do not fit your understanding of the problem
- The counterarguments from the other agent, and your judgment on them
- The other measures that you considered, and why you did not choose them
- If you could not have another agent argue against the candidates for the main proposal, what made it impossible
- If you could not have another agent read the proposal before you gave it to the user, what made it impossible
- For each proposal in the report, what it cannot prevent, the limits of what you tried, and what you did not try

Begin the reply that presents the report, and any reply that presents a revised proposal, with the items that begin the report, in the same order. However, include only what the user needs in order to decide. Leave the rest to the report. Say how much each measure matters compared with the others.

If you find an unrelated issue during this retrospective, record it in a file and include only the file location in the report. However, in the following cases, describe the issue itself in the report, because the user needs to know about it without opening the file:

- The issue is a state that contradicts an earlier decision by the user.
- The issue is that you broke an existing rule during this retrospective.
