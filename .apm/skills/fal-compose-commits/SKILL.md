---
name: fal-compose-commits
description: Principles for dividing changes into commits and writing commit messages. Useful when planning commits beforehand, splitting finished work into commits, and writing clear commit messages.
---

# Compose commits

Commit history exists so future readers can understand, review, and revert individual changes and locate the commit that introduced a defect. This skill defines principles for dividing changes into commits and writing commit messages that serve those readers.

Explicit project rules and direct user instructions take precedence over this skill. Judge any case not covered here by what readers of the commit history need.

## Division

### Give each commit one self-contained change

Put one logical change that a reader can understand and revert independently into each commit, together with its required tests and documentation. Because Git reverts commits as a unit, two separable changes combined in one commit cannot be reverted separately. Omitting required tests or documentation from a commit leaves code untested or contradicted by its documentation at that commit.

Use the commit subject as a test. If the subject has to join two separable changes, split the commit.

### Draw the boundaries by the changes, not by the work

Divide commits by logical units of change rather than by the chronological stages of your work. For example, an implementation and updates to tests it broke form one change. If that change is split across two commits, neither commit can be understood or reverted alone.

### Keep each commit from breaking the build or a test

Every commit must build wherever its parent builds, and no test may fail at the commit unless it already fails at the parent. Place each change after the prerequisites it depends on, because broken intermediate commits obstruct history searches such as `git bisect`. This rule governs every commit that remains in history.

Project rules, settings, or the user may specify squashing branch commits on merge. Because only the branch tip remains in history, intermediate commits on a squashed branch serve review alone and are exempt. On such a branch, placing a failing test in a commit before its fix lets reviewers see the test fail first. That placement is also an exception to "Give each commit one self-contained change" and "Draw the boundaries by the changes, not by the work".

### Separate mechanical changes from changes in behavior

Isolate mechanical edits, such as renames, file moves, or formatting changes, in commits separate from behavioral changes. Reviewers check that mechanical commits alter nothing else and inspect behavioral commits for logic. Mixing both in one diff impedes both checks.

### Keep changes outside the work out of the commits

Exclude unrelated modifications in the working tree, such as edits remaining from another task, from every commit.

### Revise a planned division that does not match the changes

Implementation can reveal that a commit plan made beforehand does not match the actual units of change. Redraw the commit boundaries to fit the changes rather than making the changes fit the plan, because commit history outlasts the plan.

### Check each intermediate commit of a division made after the work

When splitting finished work into several commits afterward, verify every intermediate commit against "Keep each commit from breaking the build or a test". Those intermediate states may never have existed during development and therefore remain untested until checked.

## Message

A commit message tells future readers what changed without forcing them to open the diff.

Omit traces of the working session, such as chat URLs, tool attributions, or trailers that credit an agent, because they add nothing about the change. Keep trailers established by the project, such as issue references or `Signed-off-by`.

Write in whichever language dominates recent commit history. If no language dominates or if the repository has no commits yet, ask the user. Earlier messages often violate these principles, and imitating them repeats those defects. Therefore, do not copy other patterns simply because they appear in history.

### Subject

Most readers see only the subject line, as in `git log --oneline`, blame views, or release summaries. Therefore, write the subject line to be scanned on its own. Follow these rules for the subject line:

- Convey the change through the subject line alone.
- Use the grammatical form conventional for commit subjects in that language, such as the imperative mood in English.
- Keep the line within roughly 80 display columns for quick scanning. Count full-width characters, such as those in Japanese, as two columns each.
- Name the concrete target affected, such as an element, field, module, or output.
- State either the action taken or the effect achieved, whichever informs readers more clearly. Examples are the action in `feat: add the subtitle field to the metadata` and the effect in `fix: keep long URLs from shrinking the font size in print`.
- Unless the rest of the subject states how, avoid vague verbs that say nothing alone, such as "improve", "adjust", "tweak", "update", or "handle".
- When renaming, include both old and new names so log searches for either name locate the commit.
- When two changes cannot be separated under the division principles and readers need to know about both, name both changes.

### Body

Every extra line requires more of the reader's attention, so unneeded prose makes a commit message worse. Follow these rules for the body:

- Add a body only for facts that readers of the commit history need and cannot easily see in the diff. Examples are rationale, changed input formats, and altered contracts. Most commits need no body.
- Keep the body within roughly one or two short sentences. A large commit that cannot be split under the division principles can include a few more sentences for facts that its subject cannot convey.
- Do not summarize the diff or list individual file edits.
- Separate the body from the subject with a blank line.

### Accuracy

- Write the message from the diff that the commit contains (such as `git diff --staged`) rather than from memory, plans, or earlier drafts.
- Add a type prefix matching the diff, such as `fix:` or `feat:`. Reserve `refactor` for strictly behavior-preserving edits, excluding changes such as altering outputs, accepted inputs, or errors raised.
- Describe only what this commit accomplishes, without claiming effects completed by later commits or announcing future work.
- Match the exact spelling of code identifiers and terms at that commit so readers can search the codebase for them.
