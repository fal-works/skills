# English examples

This file illustrates defects that a copyeditor identifies in English prose. Its section "Failures of the copyedit" illustrates mistakes that copyeditors themselves must avoid. Each entry cites the rule heading or procedure step it illustrates.

## Words and phrases

- Information that "sits" in a file, a request that "carries" a user ID, or a module that "lives" in a directory
  - Rule: "Treat a verb outside its primary sense as a figure of speech"
  - Rewording: Write "information that is written in a file" or "information that is stored in a file". Likewise, write "a request that includes a user ID" and "a module that is in a directory".
- A cache that "remembers" a value, or a module that "knows" its callers
  - Rule: "Give an inanimate subject a verb that the language ordinarily uses with it"
  - Rewording: Write "a cache that stores a value". For a module that "knows" its callers, if the text settles what the module actually does with them, state that. Otherwise, report the phrase and ask.
- "This change moves the needle on latency."
  - Rule: "Prefer a direct statement to a figure of speech"
  - Rewording: If the text settles the direction and magnitude, state them, as in "This change noticeably reduces latency." If either is unsettled, report the sentence.
- "This method works."
  - Rule: "State what 'works' means"
  - Rewording: When the text settles the intended claim, state it, as in "This method produces the correct result." or "This method causes no errors." Otherwise, report the sentence and ask which claim is meant.
- "We figured out the cause."
  - Rule: "Prefer a one-word verb to a phrasal verb"
  - Rewording: "We determined the cause."
- "The value should be true after the call."
  - Rule: "Use 'should' only for a recommendation"
  - Rewording: For actual behavior, write "The value is true after the call." For a requirement, write "The value must be true after the call." For an unverified expectation, write "The value is expected to be true after the call." If the sentence makes a recommendation, keep "should". If the intended force is unclear, report the sentence.
- "The new pipeline", "the refactored module", or "previously, this used X"
  - Rule: "Describe the current state, not the change"
  - Rewording: When the noun alone identifies the referent, drop the version-relative qualifier, or when the text establishes a descriptive qualifier, use that instead. If no replacement is settled, report the qualifier. Also report change narrations such as "previously, this used X". Both may stay when the text or section exists to record or report a change, as in commit messages and decision records.

## Sentences

- "Where the cache is empty, fetch the record from the database."
  - Rule: "Use 'where' for a place, not a condition or case"
  - Rewording: "When the cache is empty, fetch the record from the database." or "If the cache is empty, fetch the record from the database."
- "Avoid cases where two rules conflict."
  - Rule: "Use 'where' for a place, not a condition or case"
  - Rewording: "Avoid conflicts between two rules." or "Avoid cases in which two rules conflict."
- "The configuration of the user or of the project overrides a rule or a convention that the skill defines."
  - Rule: "Prefer concise modifiers and shared determiners when the relation is clear"
  - Rewording: "The user or project configuration overrides a rule or convention defined by the skill."

## Relations between parts

- "Omit traces of the session. They tell future readers nothing about the change."
  - Rule: "State how clauses and sentences relate"
  - Note: Juxtaposing the two sentences leaves unstated that the second gives the reason for the first. When the text settles that relation, state it explicitly, as in "Omit traces of the session, because they tell future readers nothing about the change." Otherwise, report the pair and ask how the sentences relate.
- "The parser validates the input — it also normalizes whitespace."
  - Rule: "State how clauses and sentences relate"
  - Rewording: "The parser validates the input. It also normalizes whitespace." When the clauses have a logical relation such as cause, contrast, or condition, join them with an explicit connective instead.
- "The function returns the cached value, which also updates the access time."
  - Rule: "State how clauses and sentences relate"
  - Note: Because a cached value cannot update an access time, "which" clearly refers to the entire main clause rather than "the cached value". The "which" clause appends a second fact without stating how the two facts relate. When the text settles the relation, state it explicitly, as in "When the function returns the cached value, the function also updates the access time." Otherwise, report the sentence and ask how the two facts relate.
- "To do this: run the script."
  - Rule: "Use a colon only after a label or the introduction to an enumeration"
  - Rewording: "To do this, run the script."
- "The difference is the trigger: one starts from a symptom, and the other starts from a changed premise."
  - Rule: "Use a colon only after a label or the introduction to an enumeration"
  - Rewording: "The difference is the trigger. One starts from a symptom, whereas the other starts from a changed premise."
- "Returns X (when the cache is enabled)."
  - Rule: "Use parentheses only when the relation is clear"
  - Rewording: "Returns X when the cache is enabled." Putting a condition in parentheses misleads readers who skip parentheticals into reading an unconditional guarantee.
- "Retries (timeout)"
  - Rule: "Use parentheses only when the relation is clear"
  - Note: Juxtaposing "(timeout)" leaves unclear whether a timeout triggers a retry or stops retrying. When the text settles the relation, state it directly, as in "Retries on timeout" or "Retries until timeout". Otherwise, report the phrase.
- "See the configuration (`build.yaml`)."
  - Rule: "Use parentheses only when the relation is clear"
  - Rewording: "See the configuration (the file `build.yaml`)."
- "Supported formats include JSON, YAML and TOML."
  - Rules: "Mark examples and the extent of an enumeration" and "Use a serial comma"
  - Note: The verb "include" marks the list as non-exhaustive examples. If the text shows that those three formats are the complete set, write "The supported formats are JSON, YAML, and TOML." Otherwise, keep "include" and add the serial comma, as in "Supported formats include JSON, YAML, and TOML."

## References

- "As described in the items above, ..."
  - Rule: "Refer to a thing by its name or its subject"
  - Rewording: When the text settles the target, name it, as in "As the installation steps describe, ...". Otherwise, report the sentence and ask which items are meant.
- "This approach avoids the problem." following a paragraph that discussed two approaches
  - Rule: "Refer to a thing by its name or its subject"
  - Rewording: When the text settles which approach is meant, name that approach. Otherwise, report the sentence and ask.
- "Established patterns are covered in a later section." in a section on word usage before word formation has been mentioned
  - Rule: "Qualify a broad noun when context has not established its domain"
  - Rewording: When surrounding text settles the domain, name it directly, as in "Established word-formation patterns are covered in a later section." Otherwise, report the noun and ask what domain or object it applies to.

## Failures of the copyedit

- Rejecting "the rule states a condition" or "the function returns a value" as personification
  - Rule: "Give an inanimate subject a verb that the language ordinarily uses with it"
  - Note: English routinely pairs these verbs with these inanimate subjects, so the original phrasing is idiomatic and stays unchanged.
- Rewriting "Users can set the flag." as "Set the flag."
  - Step: step 9 of the copyedit procedure, which applies "Replacement check"
  - Note: Turning a permission into a command alters the claim by stating an instruction absent from the original.
- Rejecting "bottleneck" or "handshake" as a figure of speech
  - Rule: "Prefer a direct statement to a figure of speech"
  - Note: Both are established figurative terms of the domain and remain valid technical vocabulary.
- Rejecting "the rule governs naming" or "multiple roles obscure each other" as a figure of speech
  - Rule: "Treat a verb outside its primary sense as a figure of speech"
  - Note: The ordinary sense of these verbs already expresses abstract relations, so they are direct statements. Moreover, replacing them with vague verbs such as "is" or "makes" paired with abstract nouns adds words and makes the statement less specific.
- Rejecting "Place the note where it fits best in the file." or "Reuse the helper where possible."
  - Rule: "Use 'where' for a place, not a condition or case"
  - Note: The phrase "where it fits best" refers to a place in a text, which the rule allows. The fixed phrase "where possible" is one of the two other uses the rule explicitly allows, along with variable definitions after a formula.
- Rejecting "Mentioning an internal mechanism has one valid use: explaining externally visible behavior."
  - Rule: "Allow a colon before an announced noun or gerund phrase"
  - Note: The complete sentence before the colon explicitly announces the single gerund phrase that follows, so English prose permits the colon.
