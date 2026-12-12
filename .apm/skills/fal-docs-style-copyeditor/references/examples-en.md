# English examples

This file collects examples of the failures that a copyeditor identifies in English text. Its section "Failures of the copyedit" collects examples of failures of the copyedit itself. Each item names the rule, or the step of the copyedit procedure, that it illustrates.

## Words and phrases

- Information that "sits" in a file, a request that "carries" a user ID, a module that "lives" in a directory
  - Rule: "Treat a verb outside its primary sense as a figure of speech"
  - Rewording: information that is written in a file, a request that includes a user ID, a module that is in a directory.
- A cache that "remembers" a value, a module that "knows" its callers
  - Rule: "Give an inanimate subject a verb that the language ordinarily uses with it"
  - Rewording: a cache that stores a value. For a module that "knows" its callers, where the text settles what the module does with them, state that. Otherwise, report the phrase and ask what the module does with its callers.
- "This change moves the needle on latency."
  - Rule: "Prefer a direct statement to a figure of speech"
  - Rewording: where the text settles the direction and the extent of the effect, state them, as in "This change noticeably reduces latency." Where the text does not settle the direction or the extent of the effect, report the sentence.
- "This method works."
  - Rule: "State what 'works' means"
  - Rewording: where the text settles the intended claim, state it, as in "This method gives the correct result." or "This method causes no problem." Where the text does not settle it, report the sentence and ask which claim is meant.
- "We figured out the cause."
  - Rule: "Prefer a one-word verb to a phrasal verb"
  - Rewording: "We determined the cause."
- "The value should be true after the call."
  - Rule: "Use 'should' only for a recommendation"
  - Rewording: where the text states the behavior, write "The value is true after the call." Where it states a requirement, write "The value must be true after the call." Where it states an expectation that the writer has not verified, write "The value is expected to be true after the call." Where it states a recommendation, leave the sentence unchanged. Where the text does not settle which is meant, report the sentence.
- "The new pipeline", "the refactored module", "previously, this used X"
  - Rule: "Describe the current state, not the change"
  - Rewording: where the noun alone identifies the pipeline or the module, drop the qualifier. Otherwise, where the text states what the pipeline or the module is, name it by that, and drop the qualifier. Where the text does not settle what replaces the qualifier, report the qualifier. Also report a narration of a change, as in "previously, this used X". In a text or a section that exists to record or report a change, the qualifier and the narration can stay. A commit message and a decision record are examples of such texts.

## Relations between parts

- "The parser validates the input — it also normalizes whitespace."
  - Rule: "State how clauses and sentences relate"
  - Rewording: "The parser validates the input. It also normalizes whitespace." Where the clauses have a relation such as cause, contrast, or condition, state it with a connective instead.
- "The function returns the cached value, which also updates the access time."
  - Rule: "State how clauses and sentences relate"
  - Note: "which" can refer to "the cached value" or to the whole preceding clause. A cached value cannot update the access time, so the text settles that "which" refers to the clause. The clause that "which" introduces appends a second fact without stating how the two facts relate. Where the text settles the relation, rewrite the sentence so that it states the relation. An example is "When the function returns the cached value, the function also updates the access time." Where the text does not settle the relation, report the sentence and ask how the two facts relate.
- "To do this: run the script."
  - Rule: "Use a colon only after a label or the introduction to an enumeration"
  - Rewording: "To do this, run the script."
- "Returns X (when the cache is enabled)."
  - Rule: "Use parentheses only where the relation is clear"
  - Rewording: "Returns X when the cache is enabled." The condition is part of the statement, and a reader who skips parentheses would take the statement as unconditional.
- "Retries (timeout)"
  - Rule: "Use parentheses only where the relation is clear"
  - Note: the parentheses do not show whether the timeout causes the retry or ends it. Where the text settles which, state the relation without parentheses, as in "Retries on timeout" or "Retries until timeout". Otherwise, report the phrase.
- "See the configuration (`build.yaml`)."
  - Rule: "Use parentheses only where the relation is clear"
  - Rewording: "See the configuration (the file `build.yaml`)."
- "Supported formats include JSON, YAML and TOML."
  - Rules: "Mark examples and the extent of an enumeration" and "Use a serial comma"
  - Note: "include" marks the items as examples. Where the text shows that the list is complete, write "The supported formats are JSON, YAML, and TOML." Otherwise, add only the serial comma, as in "Supported formats include JSON, YAML, and TOML."

## References

- "As described in the items above, ..."
  - Rule: "Refer to a thing by its name or its subject"
  - Rewording: where the text settles which items are meant, name them, as in "As the installation steps describe, ...". Otherwise, report the sentence and ask which items are meant.
- "This approach avoids the problem." after a paragraph that mentions two approaches
  - Rule: "Refer to a thing by its name or its subject"
  - Rewording: where the text settles which approach is meant, name it. Otherwise, report the sentence and ask which approach is meant.

## Failures of the copyedit

- Rejecting "the rule states a condition" or "the function returns a value" as personification
  - Rule: "Give an inanimate subject a verb that the language ordinarily uses with it"
  - Note: English ordinarily uses these verbs with these subjects, so the original stays.
- Rewriting "Users can set the flag." as "Set the flag."
  - Step: step 9 of the copyedit procedure, which applies "Replacement check"
  - Note: the rewrite turns a permission into an instruction, so it states what the original did not.
- Rejecting "bottleneck" or "handshake" as a figure of speech
  - Rule: "Prefer a direct statement to a figure of speech"
  - Note: each is a figurative term that the field has established, so it can be used.
