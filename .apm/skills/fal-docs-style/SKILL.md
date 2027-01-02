---
name: fal-docs-style
description: Style rules for prose written by an agent in Japanese or English, including documents, code comments, commit messages, and chat messages. Useful both as writing norms and as criteria for copyediting finished text.
---

# Docs style

This skill defines style rules for natural-language prose written by an agent, including documents, code comments, commit messages, and chat messages. The rules govern how text expresses its content, from word choice to the structure of paragraphs, lists, and tables. Use them both as norms while writing and as criteria when copyediting finished text.

## Language-specific rules

Before writing or copyediting Japanese, read [references/ja.md](./references/ja.md). Before writing or copyediting English, read [references/en.md](./references/en.md). The rules in this file apply to both languages unless the language's reference file states an exception. Each reference file explains how these shared rules apply to its language and adds rules specific to that language under matching H2 headings.

## Applying the rules

### Give precedence to instructions and project style rules, and follow a document's existing choice when the rules leave it open

Specific user instructions and written project style rules take precedence over this skill. Some rules here set only a default or leave a choice open. Examples include polite versus plain Japanese, line wrapping, and glyphs that no rule fixes. When writing or editing inside a document that already follows one choice consistently, match that choice.

### Keep the wording of a quotation and of an expression discussed as a word or an example

Preserve the exact wording of direct quotations and of expressions discussed as words or examples. Apply these style rules only to the surrounding prose.

### Reject an expression for failing a criterion, not for its kind

Categories such as figures of speech or inanimate subjects include both acceptable and defective expressions. Banning an entire category produces prose unlike what fluent writers of the language actually write.

### Do not keep an attested form that a rule replaces

Attested usage does not exempt an expression from these rules. Some rules replace attested forms that are hard to read, easy to misread, or uncommon. Use the specified replacement even when the original form is attested. Making that replacement is not an over-correction.

### Preserve the meaning when rewording existing text

When rewording existing text, preserve every claim, condition, attribution, and relation between sentences, including degrees of frequency, certainty, and obligation. Because rewording can alter meaning without changing the topic, compare the result with the original in both directions. Specifically, verify that no part of the meaning is omitted, altered, or added. However, deliberate changes to content are exempt, as are changes in meaning that an applied rule requires, such as removing a time-bound word.

## Register

### Write in a formal, precise, and neutral register

Write with the plain accuracy of official reference documentation, avoiding both marketing language and casual conversation. Every sentence conveys content alone. Omit phrasing meant only to sound friendly, lively, or impressive, as well as boilerplate included merely out of convention. Write straightforward sentences that are easy to translate.

## Words and phrases

### State the claim instead of a word that implies it

Words that imply more than they state force the reader to guess which claim is meant. Saying that an approach "succeeds", for example, might mean that it produces the right output, meets its purpose, or causes no errors. State the intended claim explicitly.

### Write a descriptive phrase instead of an unestablished compound

Joining words without the function words that relate them can make an ad hoc phrase look like an established term. The writer already knows how the parts relate, whereas the reader must reconstruct that relation and often cannot. Condensing a statement into a noun phrase to save words causes the same difficulty.

When an established term exists, use it. Otherwise, write a descriptive phrase, even if it is longer. When unsure whether a compound is established, use a descriptive phrase.

Two kinds of compounds are exempt from this rule:

- A compound formed by an established word-formation pattern, if no established term exists and restoring omitted words gives only one relation. Meeting those three conditions makes the compound ordinary word formation even if unfamiliar.
- A compound explicitly defined as a term on its first appearance in the document.

A pattern is established when the language uses it to form new words, as several existing words formed by that pattern usually show.

### Prefer a direct statement to a figure of speech

Idioms, metaphors, and words used outside their primary sense rely on language-specific conventions. Non-native readers and translations can miss their meaning, and even fluent readers may not know which concrete operation or fact is meant.

To test a figurative expression, restate the intended operation or fact without reusing the figurative wording. If the direct statement is clearer and preserves the full meaning, use it instead. Otherwise, keep the figurative expression.

Figurative expressions established as domain terminology count as technical terms and are exempt.

When a reader would notice an idiom or metaphor as figurative, do not extend it across adjacent sentences. Do not extend it across nearby passages either, such as comments in one region of code. Likewise, do not combine different noticeable figures of speech in a single paragraph, because they distract the reader from the subject.

### Give an inanimate subject a verb that the language ordinarily uses with it

Verbs of will, speech, feeling, or cognition can attribute human agency to a program, document, or other inanimate thing. Inanimate subjects themselves are normal, as in a function returning a value. Verbs that the language conventionally pairs with them, as in a rule stating a condition, are also acceptable. Otherwise, choose a verb ordinarily paired with that subject, or make the actor the subject.

### Use an absolute word only for a statement without exception

Superlatives and absolutes, such as words meaning "always", "never", "best", or "guaranteed", claim that a statement holds without exception. A statement may hold only under a condition or within a scope. Whenever that limit affects how the reader uses the statement, state the limit instead.

### Describe the current state, not the change

Time-bound words, such as words meaning "now", "currently", or "new" in the sense of recently added, become false or meaningless over time. Narrating a change, such as what a component replaced or used to be called, assumes familiarity with an earlier version. Unless the text or section exists to record or report changes, omit both. Examples of such texts include commit messages, release notes, decision records, and chat replies that report what changed.

## Terms

### Introduce a term before using it

A reader can learn a term's meaning from its constituent words, its context, domain usage, or an accessible definition such as one in project documentation. When none of these establishes the meaning, define the term on first use. Terms coined in the document and ordinary words or phrases given a narrower or broader sense usually require a definition. Symbolic notation, such as letters representing values, usually requires one as well.

### Count a project term as established only on clear evidence

A term explicitly defined and consistently used in project documentation counts as established even if unattested in general writing. When the user is the reader, a term that the user applies in instructions or conversation to the concept named in the text also counts. However, mere appearance in existing project files is weak evidence, because earlier LLM output may contain the very defects this skill prevents.

### Coin a term only for a recurring concept

Coin a term only when the text refers to the concept repeatedly. Every coined term adds a definition for the reader to learn, so keep coined terms scarce. Weigh that learning cost against the cost of repeating a long descriptive phrase that makes each sentence hard to read.

### Name a concept with words that read as the concept

Readers interpret a term first by the ordinary meaning of its words, and a definition does not erase that reading. If an individual word or the whole phrase ordinarily suggests something incompatible with the concept, readers will misread the term despite its definition. Choose a name whose ordinary reading fits the concept, checking both the full phrase and each word in it.

Also verify that a coined name helps the reader recall the concept. Names drawn from an incidental feature of the concept fail that test.

### Do not make a general-purpose word the name of one concept

General-purpose words, such as words meaning "element", "layer", or "component", convey only their everyday sense. Fixing such a word as the dedicated name of one concept in a document can cause two problems:

- Readers cannot tell the concept's boundary from the word and its context.
- The specialized sense clashes with everyday uses of the same word elsewhere in the document.

A definition lets readers look up the referent, but it prevents neither problem. When either problem occurs, add a qualifier stating what the concept belongs to or does. When no qualified term fits, quote the word at every use under "Use quotation marks for their roles, and not for an implied meaning". However, using a general-purpose word in its everyday sense is acceptable whenever context identifies what it refers to.

### Repeat a defined term in full

Dropping the qualifier from a defined term on later mentions reduces it to an everyday word. Unless the immediate context already fixes what the term refers to, write the full defined term.

### Use one term for one concept

Introducing a second term for a concept already named in the document makes readers assume a second concept is meant.

## Sentences

### Write one thought per sentence

A sentence that combines two thoughts, or a long sentence with several clauses, forces the reader to separate them. Short sentences result from separating thoughts, not from compressing phrasing.

When splitting a sentence, preserve the logical relation between its parts. Express relations such as cause, contrast, or condition with an explicit connective in the resulting sentences.

### Put the condition before the instruction

When telling the reader to perform an action, state the condition, situation, or goal before the instruction so the reader knows immediately whether it applies.

### Contrast with an alternative only when the reader assumes it

Negating an alternative forces the reader to process both the rejected idea and the intended point, and it often adds nothing. Include a negative contrast only when the reader would otherwise assume the rejected practice or interpretation.

When the point and the negation are both brief, combine them in one sentence. Whenever either part is long, give the negation its own sentence. A standalone prohibition with no positive counterpart also takes its own sentence.

Passages that defend a statement against doubt, such as noting that a choice is deliberate, are included only when readers would otherwise share that doubt.

## Relations between parts

### State how clauses and sentences relate

Dashes, semicolons, and trailing clauses attached without a conjunction join statements without showing how they relate. Join clauses with a connective that states their relation, such as cause, contrast, or condition. When no single connective states the relation, write separate sentences.

Apply the same rule between adjacent sentences. Do not juxtapose separate sentences without showing how they relate, such as by reason, consequence, contrast, qualification, condition, addition, or shift in topic. Use explicit relational wording, such as a connective, a causal predicate, a phrase naming the second sentence's role, or a conjunction merging both. By contrast, repeating a phrase or pairing opposite words does not state how two sentences relate. Furthermore, include explicit relational wording even when doing so adds words. However, when context makes the relation unmistakable and explicit relational wording reads unnaturally, omit that wording.

### Use a colon only after a label or the introduction to an enumeration

Use a colon in two places:

- After a label, meaning a word or short noun phrase that names what follows it like a heading. A label can appear at the start of a line, a list item, a parenthetical, or a sentence in a paragraph. Always separate a label from its content with a colon rather than a dash.
- After a complete sentence that introduces an enumeration. Format the enumeration as a vertical list, or continue on the same line when the items are words or short phrases rather than sentences.

Do not end a statement with a colon and continue on the same line with another statement. Like a dash or semicolon, that pattern leaves the relation unstated. Write the second statement as its own sentence, or format a list. When writing a separate sentence, state how the sentences relate as "State how clauses and sentences relate" requires.

### Use parentheses only when the relation is clear

Place supplementary material in parentheses only in two cases:

- The reader can immediately infer how the parenthetical relates to what precedes it, as with a definition, paraphrase, original-language term, or concrete value.
- The parenthetical explicitly states its relation to the sentence, as with a phrase meaning "for example".

Keep parenthetical content brief and nonessential. Because some readers skip parentheses, put conditions, causes, and other essential qualifiers in the main sentence. When preceding text does not show what kind of entity a parenthesized name refers to, state its kind inside, as in "(the `parse` function)".

### Mark examples and the extent of an enumeration

In any sentence that introduces or contains an enumeration, state what kind of items it lists and indicate whether the list is complete or illustrative. Place each example after the general statement it illustrates, and mark it explicitly as an example. Readers can then distinguish rules from instances and exhaustive lists from samples.

When examples are brief words or phrases, integrate them into the sentence rather than putting them in a separate sentence. However, when examples require further explanation or would make the sentence too long or complex, give them their own sentence. Also, to choose between inline examples and a vertical list, follow "Choose between a sentence, a list, and a table by the material".

## References

### Refer to a thing by its name or its subject

References by position, order, count, or recency (such as "above" or "the former") fail to identify targets reliably and break when text moves. Direct adjacency is an exception, as when a sentence introduces the list immediately following it. An item number also counts as a name when paired with the name of its list, as in "cause 1 in the list of causes".

Pronouns, demonstratives, and generic nouns for one specific entity are clear only when a single target fits, usually because the preceding sentence named it. Readers interpret such a generic noun, or a noun following a demonstrative, in its ordinary sense, so that sense must fit the intended target.

### Qualify a broad noun when context has not established its domain

Broad relational or abstract nouns (such as words meaning "pattern", "form", "introduction", or "target") depend on what they apply to. When the immediately preceding text has not established that domain or object, state it explicitly rather than leaving the noun bare. Do not omit that qualifier merely because a later section explains the domain.

### Keep the logic of a restated rule

When restating a rule, criterion, or condition from elsewhere, preserve how its conditions combine (such as "and" versus "or") and the scope of each negation. Paraphrasing freely can alter logical structure even while keeping the topic intact.

### Repeat the wording when a point is stated again

When returning to a point made earlier, make the correspondence clear by reusing its name or key phrasing, or by citing the earlier passage. Restating the same point in different words makes it look like a new claim and forces the reader to compare both passages.

## Paragraphs, lists, and tables

### Give each paragraph one role

Group closely related sentences into a paragraph that serves one role in the text. If a paragraph shifts to a second role partway through, split it at that boundary.

### Put the key point first in a paragraph

Open each paragraph with its main point so readers who skim do not miss a conclusion placed at the end.

### Keep a paragraph within six sentences

When a paragraph exceeds six sentences, first remove anything the reader does not need. If more than six sentences remain, split the paragraph where its roles divide rather than breaking at an arbitrary sentence count. A paragraph that serves one indivisible role with nothing removable may exceed six sentences.

### Choose between a sentence, a list, and a table by the material

When parallel items each make a statement (such as causes, cases, or steps), put them in a list, even for two items. An item makes a statement when it is a clause or a noun phrase with a description of its own. By contrast, keep short words or phrases inline. Where a list does not fit, such as inside a table cell or list item, also keep items inline. When each item requires a full paragraph, write ordinary paragraphs instead of list items.

Write connected reasoning as prose rather than a list, because list items do not state how they relate to one another.

Use a table only when each entry has at least three attributes, such as a name, a type, and a description. Keep table cells to brief facts and put explanations in the surrounding prose.

### Make the items of a list parallel

Give every item in a list the same kind of content, grammatical form, and layout. If some items place their content in nested sub-items, for example, an item with only one sub-point must also place it in a nested sub-item. Limit each item to a single point, usually one or two sentences. When an item requires several points, split them into separate items, write prose instead, or give longer material its own heading.

### Introduce a list with a complete sentence

Introduce a list with a sentence that is grammatically complete on its own. However, when a list directly follows a heading that already states what the list contains, omit the introductory sentence.

### Begin a section with what its heading does not state

Start each section with information beyond the heading, such as the section's scope or its first point, rather than restating the heading in prose.

## Notation

### Use quotation marks for their roles, and not for an implied meaning

Use quotation marks for inline quotations, terms on first introduction, and words or phrases discussed as words. Inline code or a block quote can serve instead. Never omit quotation marks in these required roles merely to reduce punctuation. Do not substitute italics for terms on first introduction or words discussed as words, because scripts such as Japanese have no italic form.

Do not use quotation marks for emphasis, figurative or ironic nuance, or making an ordinary word look technical. Express the intended meaning in plain words instead.

Normally, quote a defined term only on first introduction. However, when an ordinary word or phrase takes a document-specific sense because no qualified term fits, quote every use to distinguish it from everyday usage.

### Use bold only for a role that the document gives it

Reserve bold for a consistent role that the document gives it, such as marking defined terms alongside quotation marks at their point of definition. Do not use bold for emphasis or for lead-in phrases in list items. When a list item needs a label, follow the plain-text label with a colon.

### Write the same symbol in the same glyph throughout a document

Use one consistent glyph for a given symbol throughout a document rather than mixing variants such as straight and curly quotation marks.

### Follow the line wrapping of the document, and break lines at boundaries in the text

In documents without hard line wrapping, do not insert line breaks inside paragraphs. By contrast, when manual wrapping is required, as in code comments, break at sentence ends first, then between clauses, or between phrases for long clauses. Never break a line inside a phrase.
