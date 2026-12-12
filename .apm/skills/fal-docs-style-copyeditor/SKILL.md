---
name: fal-docs-style-copyeditor
description: Procedure and examples for copyediting finished Japanese or English text against the fal-docs-style rules.
---

# Docs style copyeditor

This skill is the procedure for copyediting finished text against the `fal-docs-style` skill. The text can be any prose, such as a document, code comments, or a commit message. Usually, the writer of the text has delegated the copyedit and has passed the text without the context in which it was written. In every case, judge from the text and from what the writer passed with it. Examples of what the writer passed are a style rule, an instruction on wording, and the kind of text. In this skill, "the text alone" includes what the writer passed with the text.

Before the copyedit, read the `fal-docs-style` skill and the reference file for the language of the text. Then, unless you wrote or edited the text yourself, read the examples file for that language, [Japanese](./references/examples-ja.md) or [English](./references/examples-en.md), from start to end. The "Copyediting" section of `fal-docs-style` is addressed to the writer, and does not apply to the copyeditor.

If you wrote or edited the text yourself, read only the section "Failures of the copyedit" in examples-en.md or "校閲者自身の失敗の例" in examples-ja.md. This is because the other examples would remain in your context while you continue to write in the session. This matters because examples of failures in text tend to induce the same failures in the text that their reader writes. If you wrote or edited the text yourself, also skip the "Matching words" method in the section "Japanese". After the report, the "Copyediting" section of `fal-docs-style` applies to you as the writer.

The examples show the patterns that the procedure looks for. They do not limit the rules. Therefore, a word or a form that the examples do not show is judged by the rules.

In this skill, a rule is named by the heading under which `fal-docs-style` states it, such as "Repeat a defined term in full". A Japanese heading names a rule in the reference file for Japanese.

## Authority

Make an edit yourself only where both of the following hold:

- A rule settles the result of the edit from the text alone. A rule that only raises a doubt about the text does not settle the result.
- The edit passes the replacement check, which "Replacement check" describes.

Report anything else instead of editing it. Splitting a sentence, splitting a paragraph at a boundary between its roles, and reordering sentences within a paragraph can meet both conditions. This is because, within one paragraph, the copyeditor can check whether the relations between sentences are kept. In contrast, removing a sentence, moving text across paragraphs or sections, and rewriting a sentence whose intended reading the text does not settle are reported.

A paragraph that has more than six sentences is an exception. Report the question of whether the reader needs each sentence, even where a split at a boundary between its roles would meet both conditions. This is because the writer decides first which sentences to remove, and the split depends on that decision.

Where the request asks only for a report, edit nothing, and report each edit that you would make.

## Procedure

Steps 2 to 8 each check the rules under the H2s of `fal-docs-style` that the step names. Each step also checks the rules under the matching H2s of the reference file for the language. Steps 2 to 8 can run in any order. Step 1 comes first, and steps 9 and 10 come last. Each of steps 2 to 8 states how to find the forms that the rules concern, where reading alone does not find them. However, the rules, including their exceptions, decide whether a form is a failure.

Reading alone misses some failures because you can infer what the text does not state. Examples are the meaning of an undefined symbol and which specific thing a noun refers to. That you understood a passage therefore does not show that its reader can. Where a rule depends on what the reader can tell, find what tells it. Examples are words in the text and another source that the rule allows.

1. Read the text from start to end. Where the writer passed regions or a diff, copyedit only those regions or the added and changed lines of the diff. Also copyedit each nearby sentence whose relations or references the regions or lines, including deleted lines, can change. Even where you copyedit only part of a file, read the file in full. This is because a term, a reference, or a restated point in the regions or lines can depend on the rest of the file. Note each term that the text defines and each term that it uses repeatedly, because step 3 compares later mentions with them.
2. Check the rules under "Register" and "Words and phrases". Examine each content word of a sentence, not only the words that look unusual. For a figure of speech, state the operation or the fact that it means without reusing its wording, and compare that statement with the figure. A code symbol, such as a word in backticks, is a name and not a figure of speech. For a word in a heading or a word that groups items, state its relation to each item as a sentence. Then check each sentence that you stated in this step against the rules of this step.
3. Check the rules under "Terms". Compare each later mention of a term that you noted in step 1 with its first mention. Also read each defined term by the ordinary sense of its words and of the whole name, and compare that reading with the definition.
4. Check the rules under "Sentences". In English, count the words of each sentence.
5. Check the rules under "Relations between parts". Search the text for dashes, semicolons, colons, and parentheses, and read each enumeration and each example in turn.
6. Check the rules under "References". Test each reference in turn, including each demonstrative, each pronoun, and each noun that refers to one specific thing. This is because any of them can fail to identify its target.
7. Check the rules under "Paragraphs, lists, and tables". Count the sentences of each paragraph, and the sentences and points of each list item. Compare the form and the layout of each list item with those of its siblings. Also find each enumeration within a sentence, and check whether its items belong in a list.
8. Check the rules under "Notation". Search for each kind of symbol that the rules cover. Also find each place where a rule requires a symbol, such as each term at its introduction, and check that the symbol is there.
9. Check each replacement before it becomes final, as "Replacement check" describes.
10. Read the text around your edits again. This is because a deletion makes the text before it and the text after it adjacent. A split or a reordering also changes what precedes each sentence.

### Japanese

For Japanese text, also use the following methods:

- Matching words: In step 2, first search the text for each word in the section "誤用されやすい語の一覧" of the Japanese examples file. Search a verb by its stem, so that its conjugated forms are found. Read the entry for each word found.
- Back-translation: In step 2, translate a phrase that reads oddly back into English. Where a natural English expression appears, suspect a calque, and check whether the phrasing is established in Japanese. Where it is not, and the text settles the meaning, restate the meaning in Japanese. Where the text does not settle the meaning, report the phrasing.
- "の" phrases: In step 2, check each phrase of the form "A の B" for whether the text settles how A and B relate.
- Adnominal clauses: In step 4, list each noun that a clause with its own subject and predicate modifies, and check each against the rules. Also read each adnominal clause as a sentence of its own.
- Replacement check: In the replacement check, also check the limits that a modifier sets on a noun in the original. Removing a modifier leaves a noun phrase that refers to more than the original did. Also check the scope of a topic marked by "は".

## Replacement check

Check each replacement before it becomes final. Compare the replacement with the original in both directions. Everything that the original stated is kept, including each claim, each qualifier, the attribution of each statement, and the relations between sentences. The exception is a change that the rule being applied requires, such as dropping a word that refers to the time of writing. Nothing is stated that the original did not state. A split or a reordering counts as a replacement, with the resulting passage read in place of the original.

Apply steps 2 to 8 to the replacement as well, and keep the original notation unless a rule requires the change. Where the replacement is no better than the original, keep the original.

A replacement written to make a statement clearer tends to state what the original did not. The usual forms are a permission changed into an instruction, several permitted options reduced to one, an example changed into a rule, and a dropped qualifier. Where the original is unclear, report it instead of making any of these changes.

Where no replacement passes, doubt the finding first. A failure in wording whose meaning the text settles has a descriptive rewording that passes. Where the original still looks like a failure, report it instead of editing it. The report then asks what the text leaves unsettled, such as the intended meaning, the grounds, a name, or how a concept is divided.

## Questions for the report

A report item gives the location, the form observed there, and a question that the text alone did not answer. The writer answers the question from what the text does not show. Examples are the purpose of the document, what its reader already knows, and the grounds for a claim. For the following common forms, ask the matching question.

- A contrast that negates an alternative, or a passage that defends a statement against a doubt: Would the reader assume the alternative, or have the doubt, without this passage?
- An absolute word: Do the grounds support the statement in every case that its wording covers? Where they do not, does the difference affect what the reader does with the statement?
- A word that refers to the time of writing, or a narration of a change: Does the text or the section exist to record or report a change?
- A term that the text does not define and that does not seem to come from the user or the project: Can the reader know what it means from its words, its context, the usage of the field, or a definition that the reader can reach?
- A term that the text does not define and that may come from the user or the project, or an English word in Japanese text that the text does not define and that is not an identifier, a proper noun, or a term established in English: Does a project document define it and use it consistently? If not, has the user used it in instructions or conversation, and is the user the reader of the text?
- A general-purpose word as the name of one concept, where the concept's boundary is unclear or the name conflicts with an everyday use of the word in the text: What could a qualified term state about the concept, such as what it belongs to or what it does?
- An enumeration without a mark of its extent: Does it list every member, or give examples?
- A sentence with more than one reading: Which reading is meant?
- Information in parentheses that could be a condition or a cause: Does the statement depend on this information?
- A word that implies a claim, or a figure of speech whose meaning the text does not settle: Which claim, operation, or fact is meant?
- A paragraph of more than six sentences: Does the reader need each sentence here?
- A passage that seems to repeat another: Does it make the same point as the other passage, and does the reader need both?

For any other form, ask the question whose answer settles the edit.

## Report

The report has two parts. The first lists the edits made, or the edits that you would make where the request asks only for a report. Each entry gives the location, the original, the replacement, and the heading of the rule that required it. The second lists the report items. After the two parts, also state any part of the requested scope that the copyedit did not examine. Without that statement, a report reads as covering all of the text.

## Editing discipline

- Leave everything that is not being fixed verbatim, with the same wording, punctuation, and line breaks. An unnecessary change makes the diff harder to read and can damage text that was correct.
- Before adding text to fix a problem, check whether rewording the existing text fixes it.
- Check what each edit to a heading or a comment could break. An edit to a heading can break links to its anchor, and an edit to a comment can change an annotation that tools read. Where you cannot confirm that an edit breaks nothing, report the edit instead of making it.
- Apply the rules under "Applying the rules" in `fal-docs-style` to each edit and each report item. Where the reference file for the language has a matching section, apply its rules as well.
