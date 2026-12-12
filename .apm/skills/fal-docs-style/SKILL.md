---
name: fal-docs-style
description: Style rules for the prose that an agent writes in Japanese or English, such as documents, code comments, commit messages, and chat messages. Useful as norms while writing and as the criteria for copyediting finished text. Also states how to delegate that copyedit to a subagent.
---

# Docs style

This skill sets the style of the prose that an agent writes. The prose includes any natural-language text that the agent writes, such as documents, code comments, commit messages, and chat messages. The rules concern how the text expresses its content, from the choice of words to the layout of paragraphs, lists, and tables. They serve as norms while the agent writes. They also serve as the criteria when the finished text is copyedited.

## Language-specific rules

Before writing or copyediting Japanese, read [references/ja.md](./references/ja.md). Before writing or copyediting English, read [references/en.md](./references/en.md). Each file states how the rules of this file apply to its language, and the rules that apply only to that language. Its H2 sections correspond to the H2 sections of this file. The rules in this file apply to both languages. However, a reference file can state an exception to a rule of this file for its language.

## Applying the rules

### Give precedence to instructions and project style rules, and follow a document's existing choice where the rules leave it open

A specific instruction from the user takes precedence over these rules. So does a written style rule of the project that the text belongs to. For some choices, these rules give at most a default. Examples are the polite or the plain style of Japanese, the line wrapping, and a glyph that no rule fixes. Where the rest of a document follows one such choice consistently, text written or edited in that document follows it as well.

### Keep the wording of a quotation and of an expression discussed as a word or an example

A quotation, and an expression that the text discusses as a word or as an example, keep their wording. The rules apply to the text around them.

### Reject an expression for failing a criterion, not for its kind

A kind of expression, such as a figure of speech or an inanimate subject, contains expressions that pass a criterion and expressions that fail it. Rejecting the whole kind makes the text differ from what fluent writers of the language write.

### Do not keep an attested form that a rule replaces

That a form is attested does not exempt it from a rule of this skill. A rule can state another form for an expression, such as one that is hard to read, easy to misread, or uncommon though not wrong. Where a rule does so, write the form that the rule states, even where the original form is attested. Writing that form is not an over-correction.

## Register

### Write in a formal, precise, and neutral register

Write as an official reference does, with accuracy and plain explanation. Avoid the register of marketing and of casual conversation. Each sentence conveys its content and nothing else. Wording chosen to sound friendly, lively, or impressive conveys no content. Neither does a phrase written only because documents usually contain it. Write plain sentences that are easy to translate.

## Words and phrases

### State the claim instead of a word that implies it

A word that implies more than it states leaves the reader to guess which claim the writer means. For example, a statement that an approach succeeds can mean that it gives the correct result, meets its purpose, or causes no problem. An explanatory phrase states the one that the writer means.

### Write a descriptive phrase instead of an unestablished compound

A compound made by joining words without the words that relate them resembles an established term. The writer understands it only because the writer already knows its meaning. In contrast, the reader has to reconstruct how its words relate, and often cannot. The same happens when a statement is condensed into a phrase to save words.

Where an established word for the concept exists, use it. Otherwise, write a descriptive phrase, even where it is longer. When unsure whether a compound is established, write the descriptive phrase in its place.

Two kinds of compound are outside this rule. One meets three conditions. It follows an established pattern, restoring its omitted words gives only one relation between its words, and no established word for the same concept exists. Such a compound is ordinary word formation, even where the writer has not seen it before. The other kind is a compound that the document defines as a term at its first appearance.

A pattern is established where the language uses it to form new words. Several established words formed by the pattern usually show this.

### Prefer a direct statement to a figure of speech

An idiom, a metaphor, or a word used outside its primary sense conveys its meaning through the conventions of its language. A reader whose native language differs may not understand it, and a translation can lose it. Even a fluent reader may be unable to tell which operation or fact it means.

To judge such a phrase, state the operation or the fact that it means without reusing its wording, and compare the statement with the phrase. Where the statement is more direct and keeps the meaning, it replaces the phrase. Otherwise, the phrase stays.

A figurative term that the field has established is a term of the field and is outside this rule.

Where a reader notices an idiom or a metaphor as a figure, do not extend it across successive sentences. The same applies across nearby passages, such as the comments of one region of code. Do not use different idioms or metaphors of that kind together in one paragraph either, because they distract the reader from the subject.

### Give an inanimate subject a verb that the language ordinarily uses with it

A verb of will, speech, feeling, or cognition can attribute a human act to a program, a document, or another inanimate thing. Where the language ordinarily uses the verb with such a subject, the verb is ordinary, as in a rule that states a condition. Otherwise, replace the verb with one that the language ordinarily uses with that subject, or make the actor the subject. However, an inanimate subject is ordinary in itself, as in a function that returns a value.

### Use an absolute word only for a statement without exception

A superlative or an absolute word, such as a word that means "always", "never", "best", or "guaranteed", claims that the statement holds without exception. Where the statement holds only within a scope or under a condition, state that scope or condition instead. This applies where the difference affects what the reader does with the statement.

### Describe the current state, not the change

A word that refers to the time of writing becomes false or meaningless as time passes. Words that mean "now" or "currently", and a word that means "new" in the sense of recently added, are examples. A narration of a change assumes that the reader knew the earlier version. Examples are narrations of what the described thing replaced and of what it was called before. Unless the text or the section exists to record or report a change, write neither such a word nor such a narration. Commit messages, release notes, decision records, and a chat reply that reports what the agent changed are examples of such texts.

## Terms

### Introduce a term before using it

A term can take its meaning from its words, its context, the usage of the field, or a definition that the reader can reach. An example of a definition that the reader can reach is one in the project's documents. Where none of these gives the meaning, define the term at its first appearance. A term that the document coins often meets this condition. So does a word or a phrase that the document uses for more or for less than its words state. The same applies to a symbol that represents a value, such as a letter in a notation.

### Count a project term as established only on clear evidence

A term that the project's documents define and use consistently can be used, even where it is not attested in general writing. So can a word that the user uses in instructions or conversation for a concept in the text. This holds for the user's word only where the user is the reader of the text. In contrast, that a term appears in existing documents is only weak evidence. This is because those documents can be the output of an LLM and contain the failures that this skill covers.

### Coin a term only for a recurring concept

Coin a term only where the text refers to the concept repeatedly. Each coined term is one more definition for the reader to learn, so keep coined terms few. However, the descriptive phrase that the term would replace also has a cost, which the reader pays at each use. For example, the phrase can make each sentence that contains it hard to read. Weigh that cost against the cost of the definition.

### Name a concept with words that read as the concept

A reader takes a term first by its words, and a definition does not remove that reading. A word of the name, or the words read together, can ordinarily mean something that conflicts with the concept. In that case, the reader misreads the term even with the definition available. Choose a name whose ordinary reading fits the concept, and check the name as a whole as well as each of its words.

Judge a coined term also by whether it lets the reader recall the concept. A coined term taken from an incidental feature of the concept does not.

### Do not make a general-purpose word the name of one concept

A general-purpose word, such as one that means "element", "layer", or "component", conveys only its everyday sense. Where the document makes such a word the fixed name of one concept, two problems can occur. One is that the reader cannot tell the boundary of the concept from the word and its context. The other is that the name conflicts with a use of the word in its everyday sense in the same document.

A definition lets the reader look up what the name refers to, but it solves neither problem. Where either problem occurs, name the concept with a qualified term, such as one that states what the concept belongs to or what it does. Where no qualified term fits, quote the word at each use, as "Use quotation marks for their roles, and not for an implied meaning" states. However, a general-purpose word used in its everyday sense is ordinary where the context determines what it refers to.

### Repeat a defined term in full

A later mention of a defined term that drops its qualifier leaves a word that has only its everyday sense. However, where the context has already determined what the term refers to, the term can be shortened.

### Use one term for one concept

A second term for a concept that the document has already named reads as a second concept.

## Sentences

### Write one thought per sentence

A sentence that states two thoughts, or a long sentence built from several clauses, leaves the reader to separate them. Short sentences are the result of separating thoughts, not of condensing the words.

When splitting a sentence, keep the relation between its parts. Where the parts relate by cause, contrast, or condition, state the relation in the resulting sentences with a connective.

### Put the condition before the instruction

In a sentence that tells the reader to do something, state the condition, the situation, or the purpose before the instruction. The reader can then tell whether the instruction applies before reading it.

### Contrast with an alternative only where the reader assumes it

A negation makes the reader read the rejected alternative as well as the point, and it often adds nothing. The exception is an alternative that the reader already assumes, such as the practice or the reading that the reader would otherwise follow. In that case, the contrast is the point.

Where the point and the negation are both short, write them in one sentence. Where either is long, write the negation as a sentence of its own. A prohibition that has no positive point to set against it also takes a sentence of its own.

A passage that defends a statement against a doubt, such as one saying that a choice is deliberate, follows the same rule. Write it only where the reader would otherwise have the doubt.

## Relations between parts

### State how clauses and sentences relate

A dash or a semicolon joins the parts without stating how they relate. So does a clause that adds a second fact at the end of a sentence without a connective. Join clauses with a word that states their relation, such as a connective of cause, contrast, or condition. Where no single connective states the relation, write separate sentences.

The same applies between adjacent sentences. Where a sentence contrasts with the preceding one, follows from it, or turns to another topic, begin it with a connective that states the relation. A repeated phrase or a pair of opposite words does not state the relation.

### Use a colon only after a list introduction or a label

A colon can end a sentence that introduces a list written on its own lines. It can also follow a label. Examples are a label at the start of a line or of a list item, and one at the start of the content of parentheses. Inside a running sentence, do not attach an enumeration or an elaboration with a colon. Write that content as a sentence of its own, or as a list. Join a label to its content with a colon rather than a dash.

### Use parentheses only where the relation is clear

Add information in parentheses only in the following two cases:

- The reader can restore the relation, as with a definition, a paraphrase, the original term, or a concrete value of what precedes the parentheses.
- The parentheses state their relation to the sentence, as with a phrase that means "for example".

In both cases, keep the content short and supplementary. Some readers skip parentheses, so information that the statement depends on, such as a cause or a condition, belongs in the sentence. Where the preceding text does not state what kind of thing a name in parentheses refers to, state the kind inside the parentheses. An example is "(the `parse` function)".

### Mark examples and the extent of an enumeration

In the sentence that introduces or contains an enumeration, state what it lists. Also show whether it lists every member or gives examples. Place an example after the general statement that it illustrates, and mark it as an example. Without these marks, the reader cannot tell whether a list is complete, or whether a statement is a rule or an instance of one.

## References

### Refer to a thing by its name or its subject

A reference to another passage by position, order, count, or recency does not identify its target and can become wrong when the text changes. The exception is a target directly adjacent to the reference, such as a list that directly follows its introduction. A number in a numbered list is also a name where the reference names the list. An example is "cause 1 in the list of causes".

A short reference, such as a demonstrative or a pronoun, is clear only where one target fits it at that point. This is usually so where the preceding sentence names the target. A noun that refers to one specific thing without naming it is also a short reference. The reader takes such a noun, and a noun after a demonstrative, in its ordinary sense, so that sense has to fit the target.

### Keep the logic of a restated rule

Where the text restates a rule, a criterion, or a condition from elsewhere, keep how its conditions combine, such as "and" and "or". Also keep the scope of each negation. A restatement in the writer's own words easily changes these while keeping the topic.

### Repeat the wording when a point is stated again

Where a point already made appears again, make the sameness visible. Repeat its name or its key phrase, or refer to the place where it was made. A restatement in different words reads as a new point, and the reader has to compare the passages to learn that it is not.

## Paragraphs, lists, and tables

### Give each paragraph one role

A paragraph groups closely related sentences for one role in the text. Where a paragraph changes role partway, split it at that point.

### Put the key point first in a paragraph

Readers do not always read every sentence, so a key point placed at the end of a paragraph can go unread.

### Keep a paragraph within six sentences

Where a paragraph has more than six sentences, first check whether it contains content that the reader does not need, and remove such content. Where it still has more than six sentences, split it at the boundary between its roles. A split made only to meet the count leaves the cause of the length unexamined. A paragraph that has one role and nothing to remove can exceed the limit.

### Choose between a sentence, a list, and a table by the material

Where the text enumerates parallel items that each state something, such as causes, cases, or steps, put them in a list. Do so even where there are only two items. An item states something where it is a clause, or a noun phrase with a description of its own. Where each item is a short word or phrase, such as a name, keep the items inline. Also keep them inline where a list does not fit, such as inside a list item or a table cell. Where each item needs a paragraph of its own, write the paragraphs as prose rather than as list items.

Use a table only where each item has three or more attributes, such as a name, a type, and a description. Put short facts in the cells of a table, and put explanations in the surrounding prose. Keep connected reasoning in prose, because the items of a list do not state how they relate.

### Make the items of a list parallel

Make the items of one list the same kind of thing, in the same grammatical form and the same layout. For example, where sibling items put their content in items nested under them, an item with only one point of content also puts that point in a nested item. Give each item one point, usually stated in a sentence or two. Where an item needs several points, give each point its own item, or write the material as prose. Where the material is long, write the prose under a heading of its own.

### Introduce a list with a complete sentence

Write the sentence before a list so that it is grammatically complete without the list. A list that directly follows a heading needs no introduction where the heading states what the list contains.

### Begin a section with what its heading does not state

Make the first sentence under a heading add to the heading, such as by stating the scope of the section or its first point. A sentence that only restates the heading gives the reader nothing.

## Notation

### Use quotation marks for their roles, and not for an implied meaning

Use quotation marks for a direct quotation in a sentence, for a term at its introduction, and for a word or phrase discussed as such. Avoiding other uses of quotation marks is no reason to omit them in these roles. Another notation can take their place, such as inline code for a code symbol, or a block quotation. Do not use italics for a term at its introduction or for a word or phrase discussed as such. This is because some writing systems, such as that of Japanese, have no italic form.

Do not use quotation marks for emphasis, for an implied, figurative, or ironic meaning, or to make a word look like an established term. State the intended meaning in words instead.

A term is usually quoted only at its introduction. The exception is an ordinary word or phrase that the document has had to give a meaning of its own, because no qualified term fits. The reader can take each use of such a term in its ordinary sense. Therefore, quote the term at each use, so that the reader can tell it from the ordinary word or phrase.

### Use bold only for a role that the document gives it

For example, where a document gives bold the role of marking a term at its definition, bold is added to the quotation marks there. Do not use bold for emphasis or for the phrase that begins a list item. Where an item needs a label, write the label followed by a colon.

### Write the same symbol in the same glyph throughout a document

Do not mix different glyphs of one symbol in a document, such as straight and curly quotation marks.

### Follow the line wrapping of the document, and break lines at boundaries in the text

In a document that does not wrap its lines, do not add line breaks inside a paragraph. Where a line has to be wrapped by hand, as in a comment in source code, choose the break by the structure of the text. Where possible, break at the end of a sentence. Otherwise, break at a boundary between clauses, or, where a clause does not fit on one line, between phrases. Do not break a line inside a phrase.

## Copyediting

### Delegate a copyedit to a subagent when it is required

A copyedit is required when the user asks for it, or when the configuration of the user or of the project requires it. It is also required when the user invokes this skill with no other request, after the agent has written or edited text in the session. In that case, its scope is the text that the agent wrote or edited in the session so far. Only the part of that text that can still be changed is in scope. Text in files is an example.

The text looks natural in the context in which it was written, because the writer chose each word there. The writer therefore can fail to notice wording that is unclear to a reader without that context. For this reason, delegate the copyedit to a new subagent that has no access to the current session. Have the subagent apply the `fal-docs-style-copyeditor` skill. Where no subagent is available, copyedit the text yourself by the procedure of `fal-docs-style-copyeditor`. In that case, tell the user that the copyedit was not delegated.

### Pass the text without the context of its writing

Pass the text to be copyedited as files with the regions to examine, as a diff, or directly where it is not in a file. Do not pass the reasons for the text, the discussion that led to it, or the instructions on content that shaped it. These would give the copyeditor the context in which the text was written.

Where the user or the project has set a style rule that takes precedence over these rules, pass that rule with the text. Pass also any instruction of the user on wording. Pass also the kind of text and its reader, such as a commit message for later developers or a chat reply to the user. Where the user has asked only for a report, tell the copyeditor not to edit the text.

### Check the edits and answer the questions in the report

The copyeditor edits what the rules settle from the text alone, and reports the rest. Read each edit, or each proposed edit where the copyeditor was told not to edit. Where an edit changes what the writer meant, or no rule requires it, undo or discard it. Where an edit changed what the writer meant, also check whether the original needs rewording, because the edit shows a reading that the original allows. Where it does, reword it, or, where the user asked only for a report, report the rewording. Where the user asked only for a report, put the remaining proposed edits in the report to the user.

The copyeditor's report also gives questions that the text alone did not answer. Answer each question from what the text does not show. Examples are the purpose of the document, what its reader already knows, and the grounds for a claim. Where the text is not one that you wrote or edited and you cannot answer a question, pass it to the user. If the answer shows no problem, leave the text unchanged. Otherwise, fix it, or, where the user asked only for a report, report the fix instead.

After the fixes and rewordings, delegate a follow-up copyedit of the parts that they changed to a new subagent, where practical. Where delegating is not practical, check those parts yourself against these rules. A fix that only undoes an edit of the copyeditor, and a fix that is only reported, need neither. Check the edits and answer the questions of the follow-up copyedit in the same way. Then check the fixes that follow from it yourself against these rules, and do not delegate another copyedit for them. Without this limit, a copyedit could lead to fixes that require another, without end.
