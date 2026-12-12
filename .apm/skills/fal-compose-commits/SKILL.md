---
name: fal-compose-commits
description: Principles for composing commits, covering how changes are divided into commits and how each commit message is written. Useful when planning the commits of a change before implementing it, when dividing existing changes into commits, and when writing a commit message.
---

# Compose commits

The history of commits exists so that a later reader can understand each change, review it, revert it, and find the commit that caused a defect. This skill states principles for dividing changes into commits and for writing their messages, so that the history serves that reader.

A rule that the project states explicitly takes precedence over this skill, and so does an instruction from the user. A case that none of the principles covers is judged from what the reader of the history needs.

## Division

### Give each commit one change that stands on its own

A commit holds one change that a reader can understand and revert on its own. The tests and the documentation that the change requires belong in the same commit. A reader reverts a commit as a whole, so one of two changes in a commit cannot be reverted alone. A commit without its tests or documentation leaves the history inconsistent at that point.

The subject tests this principle. When the subject has to join two changes that could be separated, split the commit.

### Draw the boundaries by the changes, not by the work

Commit boundaries follow the units of change, not the stages or the order of the work. For example, an implementation and the fix of the tests that it broke are one change. As two commits, neither makes sense on its own.

### Keep each commit from breaking the build or a test

Each commit builds where its parent builds, and no test fails at the commit unless that test already fails at the parent. A change comes after the changes that it depends on. A commit that breaks the build or a test hinders a search for the commit that caused a defect, as with `git bisect`. This principle therefore applies to the commits that remain in the history.

The project's documents or settings, or the user, can state that the commits of a branch are squashed into one when the branch is merged. Only the state at the end of such a branch remains, and its commits serve only its review. Therefore, they do not have to meet this principle. A test that detects a defect can then be in a commit before the fix. This placement lets the reviewer see the test fail without the fix. This placement is an exception to "Give each commit one change that stands on its own" and "Draw the boundaries by the changes, not by the work".

### Separate mechanical changes from changes in behavior

A mechanical change, such as a rename, a move, or reformatting, is in a commit separate from changes in behavior. A reviewer checks that a mechanical change alters nothing else, and checks the logic of a change in behavior. When the two are mixed in one diff, both checks become harder.

### Keep changes outside the work out of the commits

The working tree can contain changes that are not part of the work, such as changes made for another task. They are not included in any commit.

### Revise a planned division that does not match the changes

When the commits are planned before implementation, the implementation can show that the planned division does not match the units of change. Revise the division to match the changes rather than forcing the changes into the plan, because the plan is a means and the history is what remains.

### Check each intermediate commit of a division made after the work

When changes are divided into several commits after the work, check each intermediate commit against "Keep each commit from breaking the build or a test". The state at such a commit may never have existed during the work, and in that case no one has tested it.

## Message

A commit message tells a later reader what the commit changes, without opening the diff. It leaves out traces of the working context, such as a chat session URL, a note on which tool wrote the message, or a trailer that credits the agent, because they tell that reader nothing about the change. Trailers that the project uses, such as issue references or `Signed-off-by`, stay.

Write the message in the language that dominates the recent history. When no language dominates, or the history has no commits, ask the user. That another feature appears in the existing history, such as a way of wording, is no reason to adopt it. A history often contains messages that break these principles, and copying them spreads the defects.

### Subject

Most readers see only the subject, in `git log --oneline`, a blame view, or a list of changes. The subject is written for that reader.

- The subject alone conveys the change.
- Write it in the form that commit subjects conventionally take in its language, such as the imperative mood in English.
- Keep it within about 80 columns, as a rough limit. A reader scans subjects in a list, and a subject far longer than this is hard to take in at a glance. A full-width character, such as a Japanese one, takes two columns.
- Name the concrete thing that the change affects, such as an element, a field, a module, or an output.
- State either what the commit does to that thing, as in `add the subtitle field to the metadata`, or the effect that the commit achieves, as in `keep long URLs from shrinking the font size in print`. Choose the one that tells the reader more about the change.
- Avoid words that say nothing by themselves, such as "improve", "adjust", "tweak", "update", and "handle", unless the rest of the subject says how.
- For a rename, give both the old and the new name, so that a reader who searches the log for either name finds the commit.
- When two changes cannot be split under the principles of division, and a reader needs to know both, name both in the subject.

### Body

Every sentence of a message costs the reader attention, so a sentence that the reader does not need makes the message worse.

- Write a body only for a fact that the reader of the history needs and cannot easily see in the diff, such as a reason, a changed input format, or a changed contract. Usually a commit needs none.
- Keep the body within one or two short sentences, as a rough limit. A large commit that cannot be split under the principles of division may have a few more, limited to what its subject cannot carry.
- Do not restate the diff or list every change.
- Separate the body from the subject with a blank line.

### Accuracy

- Write the message from the changes that the commit contains, such as the staged diff, not from memory, a plan, or an earlier draft.
- Use a type prefix that matches the diff, such as `fix:` or `feat:`. For example, `refactor` means that the behavior is unchanged, so a change in output, in accepted input, or in the errors thrown is not a refactor.
- Describe what this commit does. Do not claim an effect that a later commit completes, and do not describe future work.
- Keep the terms and the spelling of identifiers as they are in the code at that commit, so that a reader can search the code for them.
