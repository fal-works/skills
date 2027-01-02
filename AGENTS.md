# Agent instructions

This repository is an [APM](https://microsoft.github.io/apm/) package of agent skills for software development and documentation.

## Rules for every skill

The source of each skill is in `.apm/skills/`. For work on a skill, read the source and edit the source. A session can load a copy of a skill that is installed in the agent's environment. That copy can differ from the source, and a difference between them is not an error.

The skills in this repository apply to work in this repository as they apply to work elsewhere. For example, the `fal-agentic-vocabulary` skill applies to what that work produces, such as a proposal to the user and the text of a skill. Likewise, the `fal-docs-style` skill applies to the wording of what that work produces. Load each skill that applies to the task, and follow it. Where the loaded copy differs from the source, following either of them is sufficient.

A skill's `description` only needs to state what the skill is useful for. Whether the description triggers the skill reliably is not a concern when improving a skill. The conditions for triggering vary by user, model, and project, so each user sets them in their own configuration.

## Copyediting

These instructions require a copyedit of the prose that is written or changed in the files of this repository during a task. Prose includes comments and the `description` of a skill. The agent that commits the prose is responsible for the copyedit, or, where nothing is committed, the agent that reports the task to the user. Before the prose is committed or the task is reported as complete, that agent completes the copyedit and the follow-up that the `fal-docs-style-copyedit` skill describes. A copyeditor's own edits do not require another copyedit.

For prose covered by "Rules in `docs/agentic-vocabulary/`", the responsible agent passes the applicable conventions in `docs/agentic-vocabulary/style.md` to the copyeditor as project style rules.

A task can add a style rule to `fal-docs-style` or `docs/agentic-vocabulary/style.md`, or change what such a rule requires. In that case, the responsible agent finds and fixes existing prose violating that rule. That agent completes these fixes in the same task, before the change to the style rules is committed or the task is reported as complete. This requirement applies across the repository for `fal-docs-style`, whereas for `docs/agentic-vocabulary/style.md` it applies only to prose covered by "Rules in `docs/agentic-vocabulary/`". However, historical records in `docs/archive/` and `docs/decisions/` are exempt.

## Auditing

These instructions also require an audit of each change to a skill in `.apm/skills/`, including its reference files and its `description`. The agent that is responsible for the copyedit under "Copyediting" is responsible for the audit as well. Before the change is committed or the task is reported as complete, that agent has the change audited as the `fal-agentic-audit` skill describes. That agent also completes the review with the session context that the skill describes. As that skill states, the copyedit of the change follows the audit.

## Rules in `docs/agentic-vocabulary/`

The rules in `docs/agentic-vocabulary/` apply to the following work:

- Changing or reviewing the `fal-agentic-vocabulary`, `fal-agentic-audit`, or `fal-agentic-auditor` skill
- Writing or changing a reference, in any other skill, to a name that the `fal-agentic-vocabulary` skill defines, such as the name of a principle or an antipattern

The README of that directory states which documents to read.
