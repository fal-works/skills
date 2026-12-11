# fal-works agent skills

A general-purpose [APM](https://microsoft.github.io/apm/) package for software development and documentation.

## Contents

- [fal-agentic-vocabulary](.apm/skills/fal-agentic-vocabulary/SKILL.md): Named principles and antipatterns for the artifacts of agent work, such as documentation, comments, code, and software design decisions.
- [fal-agentic-audit](.apm/skills/fal-agentic-audit/SKILL.md): Audit-and-fix pass for a finished change, covering documentation, comments, and code structure. Companion to fal-agentic-vocabulary.
- [fal-docs-style](.apm/skills/fal-docs-style/SKILL.md): Style rules for the prose that an agent writes in Japanese or English, used while writing and as the criteria of a copyedit. Also states how to delegate the copyedit.
- [fal-docs-style-copyeditor](.apm/skills/fal-docs-style-copyeditor/SKILL.md): Copyediting procedure and examples for checking finished text against fal-docs-style.
- [fal-compose-commits](.apm/skills/fal-compose-commits/SKILL.md): Principles for dividing changes into commits and writing commit messages.
- [fal-itemized-human-review](.apm/skills/fal-itemized-human-review/SKILL.md): Temporary HTML page on which the user reviews a text artifact item by item, with a decision and a note for each item.
- [fal-whiteboard](.apm/skills/fal-whiteboard/SKILL.md): Discussion with the user on one draw.io diagram used as a shared whiteboard, with a script that checks the board and exports it to PNG. The script requires WSL and draw.io Desktop for Windows.
- [fal-feedback](.apm/skills/fal-feedback/SKILL.md): Report a failure of another `fal-*` skill, for use as input when revising it.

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

The audit skills are an example. If you want finished work to be audited, state when. For example:

```markdown
Before reporting a change as complete, apply the `fal-agentic-audit` skill to it.
After the audit of a change that includes a substantial amount of prose, delegate a copyedit as the `fal-docs-style` skill describes.
```

## Design documents

- [docs/decisions](docs/decisions/): ADRs that record structural decisions about this skill collection.
- [docs/agentic-vocabulary](docs/agentic-vocabulary/): The model that `fal-agentic-vocabulary` and `fal-agentic-audit` are based on, and the rules for editing those skills.
