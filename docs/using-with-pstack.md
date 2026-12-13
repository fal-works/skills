# Using these skills with pstack

This document gives example instructions for a file of instructions to a coding agent, such as `CLAUDE.md` or `AGENTS.md`. They are for a user who uses the skills of this package (the `fal-*` skills) together with the skills of [pstack](https://github.com/cursor/plugins/tree/main/pstack), such as `poteto-mode`. The example divides the roles of the two sets of skills. Where they give different instructions about the products of the work, including how those products are checked, the example gives precedence to the `fal-*` skills.

Paste the example into a file of instructions to a coding agent, and adjust the example to your setup.

```markdown
## Using pstack together with `fal-*` skills

pstack is a plugin that provides skills. Its `poteto-mode` skill, which the command `/pstack:poteto-mode` runs, directs you to other pstack skills, such as `unslop`, `technical-writing`, and the `principle-*` skills.

### Roles and precedence

pstack and the `fal-*` skills mainly concern different subjects, but they overlap. pstack mainly concerns the process of the work, including which playbook to follow, how to delegate, how to verify a result, and when to proceed without asking. In contrast, the `fal-*` skills mainly concern the standard for the products of the work, such as prose, code structure, and commits. They also set how those products are audited and copyedited. However, pstack also gives rules for the products of the work. For example, `unslop` gives rules for prose, and the `principle-*` skills give rules for code structure.

Where pstack and the `fal-*` skills give different instructions about the products of the work or auditing and copyediting those products, follow the `fal-*` skills. This is because the user chose the `fal-*` skills as the standard for the products of the work.

### Audits, copyedits, and checks by pstack skills

A check that a pstack skill, such as `no-comments` or `interrogate`, runs on a product of the work gives findings. Judge each finding by the `fal-*` skills, even where the pstack skill tells you to defer to the check. Such a check also does not replace an audit or a copyedit that the `fal-*` skills describe.

An audit or a copyedit is delegated so that the agent performing it reads the product without the context in which the product was written. When you delegate one, therefore, pass only what `fal-agentic-audit` or `fal-docs-style-copyedit` states, and start a general-purpose agent. Following the rules of `poteto-mode` for starting an agent would pass that context, so those rules do not apply to this delegation. However, they still apply to the other agents that `poteto-mode` starts.

A worker of `poteto-mode` is told to add no check beyond the bar that its kickoff states. Therefore, when you start a worker that writes prose or changes a skill, state in its kickoff the audits and copyedits that it must complete.

### Naming the principles that you applied

`poteto-mode` asks you to name each principle that you applied when making a decision. Include the principles of `fal-agentic-vocabulary`, the vocabulary that the user shares with you, in addition to the `principle-*` skills of pstack. However, some `principle-*` skills of pstack use a word or a phrase from the names of the principles of `fal-agentic-vocabulary` with another meaning. An example is "structural fix". Therefore, when you name a principle, make clear whether it comes from `fal-agentic-vocabulary` or from pstack.
```
