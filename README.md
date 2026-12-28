# fal-works agent skills

A general-purpose [APM](https://microsoft.github.io/apm/) package for software development and documentation.

## Contents

- [fal-agentic-vocabulary](.apm/skills/fal-agentic-vocabulary/SKILL.md): Named principles and antipatterns for the artifacts of agent work, such as documentation, comments, code, and software design decisions.
- [fal-agentic-audit](.apm/skills/fal-agentic-audit/SKILL.md): How the writer of a finished change has it audited against fal-agentic-vocabulary, and what the writer does with the report.
- [fal-agentic-auditor](.apm/skills/fal-agentic-auditor/SKILL.md): Audit-and-fix procedure for a finished change, covering documentation, comments, and code structure, read by the auditor together with fal-agentic-vocabulary.
- [fal-docs-style](.apm/skills/fal-docs-style/SKILL.md): Style rules for the prose that an agent writes in Japanese or English, used while writing and as the criteria of a copyedit.
- [fal-docs-style-copyedit](.apm/skills/fal-docs-style-copyedit/SKILL.md): How the writer of a text has it copyedited against fal-docs-style, and what the writer does with the report.
- [fal-docs-style-copyeditor](.apm/skills/fal-docs-style-copyeditor/SKILL.md): Copyediting procedure and examples for checking finished text against fal-docs-style, read by the copyeditor together with fal-docs-style.
- [fal-compose-commits](.apm/skills/fal-compose-commits/SKILL.md): Principles for dividing changes into commits and writing commit messages.
- [fal-itemized-human-review](.apm/skills/fal-itemized-human-review/SKILL.md): Temporary HTML page on which the user reviews a text artifact item by item, with a decision and a note for each item.
- [fal-whiteboard](.apm/skills/fal-whiteboard/SKILL.md): Discussion with the user on one draw.io diagram used as a shared whiteboard, with a script that checks the board and exports it to PNG. The script requires WSL and draw.io Desktop for Windows.
- [fal-feedback](.apm/skills/fal-feedback/SKILL.md): Report a failure of another `fal-*` skill, for use as input when revising it.
- [fal-retrospect](.apm/skills/fal-retrospect/SKILL.md): Retrospective that examines the failures of a past session and proposes measures against their recurrence. Includes a script that extracts the conversation of a Claude Code session.

## Install

```sh
apm install fal-works/skills
# Add --global for user-scoped install
```

To install a single skill:

```sh
apm install fal-works/skills --path .apm/skills/fal-agentic-vocabulary
```

## Triggering

Each skill's `description` states what the skill is useful for, not when to trigger it. How eagerly a skill should trigger, and in which contexts, varies by user, model, and project. Set those conditions yourself in your `CLAUDE.md` or `AGENTS.md`.

The `fal-agentic-audit` and `fal-docs-style-copyedit` skills are an example. If you want finished work to be audited or copyedited, state when. For example:

```markdown
Before reporting a change as complete, apply the `fal-agentic-audit` skill to it.
After the audit of a change that includes a substantial amount of prose, delegate a copyedit as the `fal-docs-style-copyedit` skill describes.
```

## Using with pstack

[docs/using-with-pstack.md](docs/using-with-pstack.md) gives example instructions for using the skills of this package together with [pstack](https://github.com/cursor/plugins/tree/main/pstack), another set of agent skills. The example instructions are for a file such as `CLAUDE.md` or `AGENTS.md`.

## Design documents

- [docs/decisions](docs/decisions/): ADRs that record structural decisions about this skill collection.
- [docs/agentic-vocabulary](docs/agentic-vocabulary/): The model that the agentic skills are based on, and the rules for editing those skills.
