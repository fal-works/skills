# English rules

This file explains how the shared rules in `SKILL.md` apply to English and adds rules specific to English. Each H2 section corresponds to the matching H2 section in `SKILL.md`.

## Register

### Do not use contractions

Contractions belong to conversational prose. Write full forms such as "do not" and "it is".

## Words and phrases

### Prefer a one-word verb to a phrasal verb

Replace a phrasal verb with a common one-word verb that means the same thing in context, because one-word verbs are easier to translate. However, when no natural one-word equivalent exists or a phrasal verb is an established domain term, keep the phrasal verb. Examples of such domain terms include "set up", "log in", and "roll back".

### State what "works" means

Using the verb "work" to mean that something functions or succeeds implies an unstated claim. Under "State the claim instead of a word that implies it" in `SKILL.md`, state the intended claim explicitly.

### Use "should" only for a recommendation

Outside a recommendation, "should" leaves unclear whether a sentence states a requirement, an expectation, a permission, or actual behavior. Replace "should" with wording that makes the intended sense explicit, such as the following:

- Requirement: "must" or an imperative.
- Defined behavior or current state: a plain indicative statement, such as "the server sets the value to true".
- Unverified expectation or possibility: "can", "might", or an explicit statement that the outcome is expected.
- Permission: "can".

### Treat a verb outside its primary sense as a figure of speech

Verbs of bodily or physical action or state become figures of speech when applied to abstract subjects or objects. Examples include verbs of posture, living in a place, motion, and physical manipulation, such as "sit", "live", "jump", "bury", and "untangle". Frequent appearance in English technical prose does not make them domain terms. Established figurative domain terms name a specific technical concept or operation, as "bottleneck" and "mount" do.

By contrast, standard verbs whose ordinary sense already expresses abstract relations (such as "govern", "obscure", "narrow", or "distort") are direct statements. Do not replace them with vague verbs such as "is", "has", or "makes" paired with abstract nouns.

## Sentences

### Keep a sentence under 26 words

Sentences of 26 words or more usually contain multiple thoughts or join clauses without stating how they relate. A sentence that lists many short items may exceed 26 words when splitting it adds no clarity.

### Use "that" for a restrictive clause and "which" for a nonrestrictive one

To introduce a clause that restricts what its noun refers to, use "that" with no preceding comma. To introduce a clause that adds nonrestrictive information, use "which" preceded by a comma. After a preposition, as in "the context in which", use "which" even for a restrictive clause because "that" cannot follow a preposition.

### Use "where" for a place, not a condition or case

Use "where" for a location, including a place in a text, codebase, or structure. Introduce a condition, situation, or recurring event with "if", "when", or "whenever" instead, because a conditional "where" sounds legalistic and can suggest a location. In addition, replace other uses that do not refer to a location, including "cases where" and "a situation where". To replace those uses, reword the sentence or use a more exact expression such as "in which". The only other allowed uses are the fixed phrase "where possible" and variable definitions after a formula.

### Prefer concise modifiers and shared determiners when the relation is clear

Prefer standard premodifiers and participial phrases (such as "word choice" or "files touched by the change") to wordier relative or "of" phrases. Apply this preference only when the relation stays unmistakable and the resulting phrase satisfies "Write a descriptive phrase instead of an unestablished compound" in `SKILL.md`.

In coordinated noun phrases such as "a word or phrase", share a single article or preposition across the nouns whenever meaning and parsing stay clear. By contrast, repeat the article or preposition only when omitting it changes meaning, obscures item or modifier boundaries, or mismatches "a" and "an".

## Relations between parts

### Allow a colon before an announced noun or gerund phrase

In English, a colon may also follow a complete sentence that explicitly announces a single noun phrase or gerund phrase. This rule is an English exception to "Use a colon only after a label or the introduction to an enumeration" in `SKILL.md`. An example is "Mentioning an internal mechanism has one valid use: explaining externally visible behavior." However, do not place an independent clause on the same line after such a colon.

## Notation

### Write headings in sentence case

By default, capitalize only the first word of a heading and words normally capitalized in running text, such as proper nouns. Preserve the exact capitalization of case-sensitive identifiers even at the start of a heading.

### Use a serial comma

By default, place a comma before the "and" or "or" preceding the final item in a series of three or more items.

### Use straight quotation marks

By default, use straight double quotation marks, with straight single quotation marks for apostrophes and nested quotations.

### Place a comma or a period inside quotation marks only when it belongs to the quoted matter

By default, place a comma or period inside closing quotation marks only when it belongs to the quoted text. Otherwise, place it outside. Because technical prose most often quotes terms or words discussed as words, punctuation placed inside quotation marks can be misread as part of the string.
