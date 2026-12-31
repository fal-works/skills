# Cues and judgment notes for documents

This file supplies audit cues and judgment notes for Markdown documents and other durable prose, used as `fal-agentic-auditor` describes.

## Cues

Each cue marks where to suspect an antipattern or test a principle, ending with the specific concepts to check. Confirm suspected failures against the definitions, tests, and overapplication notes in `fal-agentic-vocabulary`, supplemented by any matching entry under "Judgment notes." When a cue instructs the auditor to read, search, or compare, performing that check is part of detecting the cue.

### Phrasing

- Negation or contrast phrasing such as "not X," "rather than," "instead of," or "this does not mean." Suspect "unsolicited clarification," "session leak," and "unsolicited history."
- Preemptive defenses against doubt or criticism, such as "this is intentional." Suspect "unsolicited clarification" and "session leak."
- Caveats, concessions, or edge-case qualifiers attached to a statement. Suspect "unsolicited clarification."
- Prohibitions. Suspect "unsolicited clarification" and "context-bound statement."
- Explicit out-of-scope disclaimers. Suspect "unsolicited clarification" and "context-bound statement."
- Historical narration of changes, such as "previously," "renamed from Z," or "now uses X instead of Y." Suspect "unsolicited history."
- Version-relative qualifiers such as "the new pipeline," "the refactored module," or "the current approach." Suspect "version-bound description."
- Prose explaining how to read the document rather than explaining its subject. Suspect "wrong-layer patch."
- Justifications appealing to the current state of the subject or the current outline of the document. Suspect "snapshot reasoning" and "unwarranted condition."
- Stated conditions for adopting or rejecting choices, such as "only where," "unless," or "whenever X, Y is unnecessary." Suspect "unwarranted condition."
- Claims of equivalence such as "the same as," "likewise," or "a kind of." Suspect "false analogy."
- Conclusions citing a rule or prior decision without stating the reason behind it. Suspect "false analogy."
- Notes marking a question as undecided, deferred, or left for later. Suspect "untracked question," "offloaded decision," and "off-purpose content."
- Direct questions posed to the reader, or option lists presented without choosing one. Suspect "offloaded decision" and "untracked question."

### Enumerations, references, and terms

- Explicit lists or inline series (such as "A, B, or C" or "A, B, and C") not marked as examples. Ask whether other valid items belong and whether routine subject changes will make the list incomplete. Suspect "unabstracted detail" and "staleness surface."
- Hardcoded specifics such as counts, file paths, line numbers, versions, or dates. Suspect "staleness surface."
- The same point stated twice, whether verbatim or in fresh words. Suspect "redundant statement."
- Facts stated once in their proper place and repeated elsewhere. Suspect "redundant statement" and "misplacement."
- Unresolvable references such as "as discussed," "as agreed," or broken pointers into reorganized documents. Suspect "vestige" and "session leak."
- Terms in backticks that the repository neither declares nor defines. Search the repository first. Suspect "unmarked coinage."
- Multi-word compound labels that the repository does not define. Search the repository first. Suspect "unmarked coinage."
- Passages defining local terms, whether in a glossary or inline (such as "below, this is called X"). Apply the Defined terms principle.

### Structure

- Paragraphs exceeding the six-sentence limit of `fal-docs-style`, or list items making multiple points. Suspect "overlong block."
- Paragraphs or list items reaching roughly 500 or more Latin-script characters, or fewer in denser scripts. Suspect "overlong block."
- Section headings requiring "and" to cover their contents. Suspect "split focus."
- Documents written to serve two genres at once, such as a tutorial combined with a reference manual. Suspect "split focus."
- Material belonging to another genre, such as changelog entries embedded inside a README. Suspect "off-purpose content" and "misplacement."
- Worked examples or item-by-item walkthroughs placed inside an overview document that already has a detail layer. Suspect "misplacement" and "unabstracted detail."
- Sections grown by appending clauses or sentences one requirement at a time. Suspect "under-scoped change."
- External-facing documents naming private types or internal mechanisms invisible to their audience. Suspect "exposed internals."
- Shared concepts explained in one consumer's vocabulary. Suspect "caller-bound framing."
- General capabilities documented as the step-by-step workflow of one use case. Suspect "caller-bound framing."

### Units questioned or compared

No surface phrase flags the cues in this section. Detect them by actively questioning and comparing units as specified.

- Sibling sections: read peer sections first and check whether one is noticeably longer than the rest. Suspect "unabstracted detail," "sibling mismatch," "salience leak," and "over-documentation."
- Items in a list: compare item lengths for one several times longer than its neighbors. Suspect "sibling mismatch."
- Sibling sections or documents: read peers first and compare density, tone, vocabulary, human language, and layout. Suspect "sibling mismatch."
- Edited sections or items: check whether peer units retain an older form that the edit superseded. Suspect "sibling mismatch" and "under-scoped change."
- Points within a section: compare the space, emphasis, and specificity of examples each point receives (such as an exception outgrowing its rule) against the section. Suspect "salience leak."
- Claims in the text: ask what in scope motivates each claim, watching for user instructions restated as domain facts. Suspect "session leak."
- Claims about classes, frequencies, causation, nonexistence, reader or process behavior, or safeguards: check that available evidence supports their scope and certainty. Also check that inferences are marked. Suspect "overclaim."
- Unqualified rules, decisions, or verdicts: check whether outside readers can determine their scope from the document alone, considering any stated reason. Suspect "context-bound statement."
- Passages with non-obvious readings: check whether nearby text settles the intended meaning. Suspect "context-bound statement."
- Every document and section: identify what its reader uses it to do and check whether every passage serves that use. Suspect "off-purpose content."
- Every fact inside a section: check what subject it describes and whether the section heading covers it. Suspect "misplacement" and "under-scoped change."
- Every section and heading pair: ask whether the body prose would exist at all if the heading did not demand text. Suspect "wrong-layer patch."
- Added or modified sections: search beyond the file under edit for other repository documents covering overlapping material. Suspect "unintegrated addition."
- Classifications and terms: search beyond the file under edit for an existing classification or vocabulary covering the same concepts. Suspect "unintegrated addition."
- Design descriptions: compare what they describe against the current design or implementation. Suspect "vestige."
- Component or concept names: compare them against current identifiers in code and current design documents. Suspect "vestige."
- Criteria borrowed from elsewhere: compare the target artifact against the artifact for which the criterion was originally established. Suspect "false analogy."
- Plans and proposals: check what premises, scope limits, or trade-offs they treat as settled and whether disputable choices are presented as decisions. Suspect "silent decision."
- Proposals asking the user to approve separate items one by one: check for unstated shared premises and items that require no user judgment. Suspect "silent decision" and "offloaded decision."
- Every factual claim about what another file, symbol, or passage states, contains, or omits: inspect the target across its full scope to verify accuracy. Suspect "silent contradiction."
- Every passage in a section or document: ask which would be cut first to shorten it, stopping when further cuts impair the reader's task. Suspect "over-documentation."

## Judgment notes

Apply the definitions in `fal-agentic-vocabulary` first. These notes cover medium-specific cases, priorities between principles, non-obvious fixes, and how to act when evidence is incomplete.

### The "redundant statement" antipattern

When deleting a duplicate passage leaves readers at that place needing the fact, replace the duplicate with a cross-reference to the canonical location.

### The "unsolicited clarification" antipattern

Standalone negative sentences or prohibitions are worth their cost only when their practical benefit to the reader is substantial. Keep qualifiers whose removal falsifies a claim, or narrow the claim directly to its true scope.

### The "wrong-layer patch" antipattern

Filling a heading mandated by an established shared template counts as conforming rather than patching.

### The "overclaim" antipattern

When in-scope material establishes what the grounds actually support, tighten the wording directly. Otherwise leave the passage untouched and report it, since guessing a weaker claim risks understating facts the writer verified.

### The "false analogy" antipattern

When the reason behind the cited rule or precedent is unknown, leave the passage untouched and report it.

### The "silent decision" antipattern

In documents written for audiences other than the user, nothing in the file shows whether a disputable choice was already surfaced in chat. Report the choice for review with session context.

### The "untracked question" antipattern

Because an inline note may be the only record of an open question, do not delete it without migrating it. When the repository has no place where open questions are tracked, leave the note intact and report the question.

### The "silent contradiction" antipattern

Whenever the described artifact rather than the document might be wrong, leave both untouched and report the conflict.

### The "session leak" antipattern

When a leaked passage reflects a surprising property of the subject that fresh readers need, state that property directly rather than deleting the passage.

### The "context-bound statement" antipattern

When a statement's original context is unknown, leave the text unchanged rather than guessing a rewrite. Report both the passage and how an outside reader interprets it.

### Principle of Defined terms

Judging a definition overly broad or narrow requires an anchor such as a specification, the document's purpose, or consistent usage across the text. Report unsettled boundaries or mismatches between a definition and usage without editing when it is unclear which side is right.
