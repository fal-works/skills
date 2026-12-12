---
status: accepted
created: 2026-12-12
updated: 2026-12-12
---

# Split each check into a skill for the writer and a skill for the checker

## Context and Problem Statement

The audit and the copyedit are the two checks of finished work in this collection. In each check, the writer delegates the check to an agent in a fresh context, and that agent follows a procedure.

`fal-agentic-audit` contained both the procedure of the audit and the writer's part, such as what to pass to the auditor and how to review its report. A writer that needed only its own part had to load the whole procedure. Writers also delegated the audit without loading the skill, so they did not read their own part.

`fal-docs-style` contained the rules for the wording of prose and the writer's part of the copyedit. A user who wanted only the rules could not invoke the skill without the instructions on the copyedit. In particular, invoking the skill with no other request after writing required a copyedit.

How is the guidance for each check divided between the writer and the agent that performs the check?

## Considered Options

* For each check, one skill with the norms, one skill with the writer's part, and one skill with the procedure
* The writer's part placed in the skill with the norms, as `fal-docs-style` did
* The writer's part kept in the skill with the procedure, as `fal-agentic-audit` did

## Decision Outcome

Chosen option: "For each check, one skill with the norms, one skill with the writer's part, and one skill with the procedure", because each reader then loads only what applies to it.

| Check | Norms | Writer's part | Procedure |
|---|---|---|---|
| Audit | `fal-agentic-vocabulary` | `fal-agentic-audit` | `fal-agentic-auditor` |
| Copyedit | `fal-docs-style` | `fal-docs-style-copyedit` | `fal-docs-style-copyeditor` |

The writer loads the norms and the writer's part. The checker loads the norms and the procedure. The checker does not load the writer's part.

The reference files with the cues of the audit move to `fal-agentic-auditor`. The copyedit that `fal-docs-style` required when invoked with no other request is now required when `fal-docs-style-copyedit` is invoked with no other request.

This decision keeps the decision of ADR 0004, because the audit is still in skills apart from the vocabulary. It changes the division in ADR 0005, which placed the delegation of the copyedit in `fal-docs-style`.

### Consequences

* Good, because the skill with the writer's part is small, so a configuration can load it from the start of a session at little cost.
* Good, because `fal-docs-style` can be invoked for the rules alone.
* Good, because the user still invokes a check by naming one skill, `fal-agentic-audit` or `fal-docs-style-copyedit`.
* Neutral, because each check now has three skills, and the names of the writer's skill and the checker's skill differ only in their endings.
* Bad, because the writer's skill restates what the checker's procedure starts from, such as a defect that the user points to. A change to the procedure can therefore require a change to the writer's skill. A single skill read by both did not need this restatement.
