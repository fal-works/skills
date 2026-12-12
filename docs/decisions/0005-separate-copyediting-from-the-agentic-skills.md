---
status: accepted
created: 2026-12-11
updated: 2026-12-12
---

# Separate copyediting from the agentic skills

## Context and Problem Statement

The rules for the wording of prose were spread over several places. The `fal-agentic-vocabulary` skill named violations of some rules as antipatterns. The cues for documents, comments, and identifiers in `fal-agentic-audit` identified those antipatterns. The `fal-write-ja` and `fal-improve-ja` skills contained the rules and the procedure for Japanese. English had no rules of its own.

For many of these rules, the text alone settles the judgment. Examples are the rules on joining clauses and on referring to another part of the text. `fal-agentic-vocabulary` is written for judgments that need context beyond the text, such as the purpose of a document or the grounds for a claim. It gives such a judgment a name and a definition and leaves the outcome to the case. Written in the same form, a rule that the text settles reads as a judgment of the same kind.

`fal-agentic-audit` suits reviewing a finished change as a whole, starting from its structure. Its scope is too broad for revising only the wording of a text whose structure is already decided.

Where do the rules that the text alone settles belong? How is the guidance divided between the writer and the agent that checks the text?

## Considered Options

* Two new skills: `fal-docs-style` with the rules and the delegation of a copyedit, and `fal-docs-style-copyeditor` with the copyediting procedure and examples of failures
* One new skill, with the procedure and the examples in reference files that the writer is told not to read
* The rules kept in the agentic skills, as named antipatterns and audit cues, with a separate skill for each language

## Decision Outcome

Chosen option: "Two new skills", because the writer reads the rules without examples of failures. A copyeditor can also be invoked by naming one skill.

The boundary between the new skills and the agentic skills is whether the text alone settles the judgment. A judgment from the text alone uses its sentences, its paragraphs and their layout, the terms that it defines or uses, and the conventions of its language. A judgment that also needs context outside the text remains in the agentic skills. Examples of such context are the purpose of the text, names defined outside it, and the writer's grounds for a claim. One concern can have a part on each side. The copyeditor edits what the rules settle from the text alone and reports the other cases as questions. The writer answers each question from context outside the text.

`fal-write-ja` and `fal-improve-ja` are merged into the new skills and removed. `fal-write-ja` required a proofread after any substantial writing. `fal-docs-style` instead requires a copyedit when the user asks for one. It also requires one when the user invokes the skill with no other request after the agent writes or edits text in the session. Each user or project sets other triggers, such as substantial writing, in its own configuration.

`fal-agentic-vocabulary` no longer contains antipatterns whose judgment the text alone settles, and `fal-agentic-audit` no longer has cues for them. The identifier cues of `fal-agentic-audit` remain and refer to the Structural naming principle, because naming an identifier needs the namespace of the code. The new skills do not use the antipattern names of `fal-agentic-vocabulary`. The dependency is therefore one-way, from the agentic skills to `fal-docs-style`.

ADR 0006 places the instructions for delegating a copyedit in `fal-docs-style-copyedit` instead of `fal-docs-style`.

### Consequences

* Good, because each rule on wording belongs to one skill, and the shared rules apply to Japanese and to English with the same criterion. The reference file for Japanese restates some shared criteria in Japanese, so that a writer of Japanese reads them in Japanese.
* Good, because a copyedit can run independently, at the stage where only the wording is revised.
* Good, because the writer does not read examples of failures, which tend to induce the failures that they show.
* Neutral, because a copyedit and an audit of the same change are separate passes, so a change that needs both needs at least two fresh contexts.
* Bad, because a user who knew the removed antipattern names, such as the "unclear reference" antipattern, no longer finds them in the vocabulary. The headings of `fal-docs-style` state the corresponding rules instead.
