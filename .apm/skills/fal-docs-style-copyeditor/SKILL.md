---
name: fal-docs-style-copyeditor
description: Procedure and examples for copyediting finished Japanese or English text against the fal-docs-style rules.
---

# Docs style copyeditor

This skill provides the procedure for copyediting finished prose, such as documents, code comments, or commit messages, against `fal-docs-style`. In most cases, the writer delegates the copyedit under `fal-docs-style-copyedit` and provides the text without its writing context.

In every case, judge from the text and what the writer passed alongside it. Examples of what the writer passed include project style rules, wording instructions, and the kind of text and its reader. Using those passed inputs still counts as judging from the text alone, because they contain none of the text's writing context.

Before starting, read `fal-docs-style` and its reference file for the language of the text. Unless you wrote or edited the text yourself, read the full examples file for that language, [Japanese](./references/examples-ja.md) or [English](./references/examples-en.md).

If you wrote or edited the text yourself, read only "Failures of the copyedit" in `examples-en.md` or "校閲者自身の失敗の例" in `examples-ja.md`. Also skip the "Matching words" method under "Japanese". Reading failure examples while continuing to write in the same session keeps defective patterns in context and tends to reproduce them in your own prose. Once you finish the report, follow `fal-docs-style-copyedit` as the writer.

The examples illustrate recurring patterns without restricting the scope of the rules. Judge any word or construction absent from the examples directly by the rules.

Cite each rule by its H3 heading in `fal-docs-style` (`SKILL.md`, `references/en.md`, or `references/ja.md`), such as "Repeat a defined term in full".

## Authority

Edit the text directly only when both conditions hold:

- A rule settles the edit from the text alone. A rule that merely raises a question about the text does not settle the edit.
- The edit passes "Replacement check".

Report everything else without editing. Sentence splits, paragraph splits at boundaries between roles, and sentence reorderings within one paragraph can qualify because intra-paragraph relations are verifiable from the text. By contrast, always report deleting a sentence, moving text across paragraphs or sections, or rewriting an ambiguous sentence whose intended reading is unsettled.

Paragraphs over six sentences are an exception. Always report them and ask whether every sentence is needed, even when a split between roles meets both conditions under "Authority". The writer first decides what to remove, and any split depends on that decision.

When the request asks for a report only, make no edits and report every edit you would otherwise make.

## Procedure

Run step 1 first and steps 9 and 10 last. Steps 2 through 8 may run in any order. Steps 2 through 8 check the rules under the named H2 headings of `fal-docs-style` and the matching H2 headings of the language's reference file. Each step explains how to locate forms that plain reading can miss, while the rules and their exceptions decide whether a form is defective.

Plain reading misses defects because an attentive reader mentally fills in what the prose omits, such as undefined symbols or vague noun referents. Therefore, understanding a passage yourself does not prove that its target reader can. Whenever a rule depends on what the reader can tell, find the explicit words or permitted external source that supplies that information.

When shell or script execution is available, run a mechanical scan before judging by eye, because plain reading routinely miscounts words and overlooks symbols. Extract candidates such as English sentences of 26 words or more, paragraphs over six sentences, and words restricted by passed rules or instructions. Also extract regulated symbols and formatting, such as colons, semicolons, dashes, parentheses, quotation marks, and bold. Then apply the rules and their exceptions in context to decide whether each candidate is defective.

1. Read the text from start to finish. For specific regions or a diff, copyedit only those regions or the diff's added and modified lines. Also copyedit nearby sentences whose relations or references are affected by those regions or by changes in the diff, including deletions. Read the entire file even for a partial copyedit, because defined terms, cross-references, and repeated points inside the target region may depend on surrounding text. Also record every defined term and recurring term for step 3.
2. Check "Register" and "Words and phrases". Inspect every content word rather than only unusual words. Restate each figure of speech as an operation or fact without reusing its words, and compare the two. Treat code identifiers, such as backticked names, as names rather than figures of speech. Express the relation between any heading or grouping word and each grouped item as a sentence, and then check those sentences against this step's rules.
3. Check "Terms". Compare every later mention of each term recorded in step 1 against its first appearance. Also read each defined term according to the ordinary meaning of its individual words and full phrase, and compare that reading against its definition.
4. Check "Sentences". For English text, count the words in every sentence.
5. Check "Relations between parts". Against "State how clauses and sentences relate", inspect adjacent sentences in which the second lacks a connective, causal predicate, or phrase naming its role. Also search for dashes, semicolons, colons (including colons followed on the same line by another statement), and parentheses, and inspect every enumeration and example.
6. Check "References". Test every cross-reference, pronoun, demonstrative, and noun referring to a single specific entity to verify that it identifies an unmistakable target. Also check broad relational or abstract nouns to verify that preceding text or an explicit qualifier states what domain or object they apply to.
7. Check "Paragraphs, lists, and tables". Count the sentences in each paragraph and the sentences and points in each list item. Compare sibling list items for parallel grammar and layout, and check inline enumerations to see whether they belong in a vertical list.
8. Check "Notation". Search for every regulated symbol, and check every position where a rule requires a symbol, such as quotation marks around newly introduced terms.
9. Run "Replacement check" on every edit before finalizing it.
10. Reread the prose around your edits. A deletion makes the text before and after it adjacent, and splits or reorderings change what precedes each sentence.

### Japanese

When copyediting Japanese text, also apply these methods:

- Matching words: In step 2, search for every word under "誤用されやすい語の一覧" in `examples-ja.md`, searching verbs by stem, and read the entry for each match.
- Back-translation: In step 2, translate awkward phrases back into English. When a natural English expression emerges, check whether the Japanese phrase is genuinely established. If an unestablished calque's meaning is settled, rewrite it in natural Japanese. Otherwise, report it.
- "の" phrases: In step 2, inspect every "A の B" phrase to verify that the text makes the relation between A and B unmistakable.
- Adnominal clauses: In step 4, find every noun modified by a clause with its own subject and predicate, and check the sentence rules. Read each adnominal clause as a standalone sentence to test whether every reading holds true.
- Replacement check: During "Replacement check", verify that no modifier limiting a noun's scope was dropped and that the scope of every "は" topic remains intact.

## Replacement check

Compare every replacement against the original in both directions before finalizing it. Preserve every claim, qualifier, attribution, and sentence relation, except what the applied rule removes, such as time-bound words. Add nothing unstated in the original. Treat a split or reordering as a replacement by reading the resulting passage in place of the original.

Apply steps 2 through 8 to the replacement as well. Unless a rule requires changing the original notation, preserve it. If the replacement is no better, keep the original.

Rewrites made for clarity can overstate the original by turning permissions into instructions, reducing options to one, turning examples into rules, or dropping qualifiers. Report unclear originals rather than making any of those changes.

When no replacement passes every check, doubt the finding first, because a wording defect with settled meaning usually admits a valid descriptive rewrite. If the original still looks defective, leave it unedited and ask what the text leaves unsettled, such as intended meaning, grounds, naming, or concept boundaries.

## Questions for the report

Each report item states the location, the observed form, and the question that the text alone could not answer. The writer answers using outside context such as document purpose, reader background, or claim grounds. Use the matching question for these recurring forms:

- Negative contrast or preemptive defense against doubt: Would the reader assume the rejected alternative or have that doubt without this passage?
- Absolute or superlative word: Do the grounds support the claim in every case covered? If not, does the difference affect how the reader uses it?
- Time-bound word or change narration: Does this text or section exist to record or report a change?
- Undefined term unlikely to come from the user or project: Do its words, context, domain usage, or an accessible definition establish its meaning?
- Undefined term possibly from the user or project: Does project documentation define and use it consistently? If not, is the user the reader, and has the user used it for this concept?
- Undefined English word in Japanese that no rule permits from the text alone: Does project documentation define and use it consistently? If not, is the user the reader, and has the user used it for this concept?
- General-purpose word naming one concept with an unclear boundary or conflicting everyday uses: What qualifier could specify what the concept belongs to or does?
- Broad relational or abstract noun whose domain is not yet in context: What domain or object does this noun apply to?
- Unconnected adjacent sentences with an unsettled relation: How does this sentence relate to the preceding sentence (for example, reason, consequence, contrast, or additional point)?
- Unmarked enumeration: Is this list exhaustive or illustrative?
- Ambiguous sentence: Which reading is intended?
- Parenthetical that might state a condition or cause: Does the main claim depend on this information?
- Word implying an unstated claim, or figure of speech with unsettled meaning: Which specific claim, operation, or fact is meant?
- Paragraph exceeding six sentences: Does the reader need every sentence here?
- Apparent duplicate passage: Does this passage make the same point as the other, and does the reader need both?

For any other form, ask the specific question whose answer settles the edit.

## Report

Organize the report in two parts:

1. Direct edits made, or proposed edits in report-only mode, each giving the location, original text, replacement, and the rule heading requiring it.
2. Open questions for the writer.

After both parts, explicitly note any portion of the requested scope that was not examined, so partial coverage cannot be mistaken for a complete copyedit.

## Editing discipline

- Leave unedited text verbatim, keeping its exact wording, punctuation, and line breaks. Unnecessary edits make diffs harder to read and risk damaging accurate prose.
- Before adding new words, try rewording existing text.
- Check what editing a heading or comment might break, such as anchor links or tool-parsed annotations. When safety cannot be confirmed, report the edit instead.
- Apply "Applying the rules" in `fal-docs-style` and any matching section in the language's reference file to every edit and report item.
