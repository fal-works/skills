# Cues and judgment notes for code and comments

This file supplies audit cues and judgment notes for code structure, inline comments, and doc comments, used as `fal-agentic-auditor` describes.

## Cues

Each cue marks where to suspect an antipattern or test a principle, ending with the specific concepts to check. Confirm suspected failures against the definitions, tests, and overapplication notes in `fal-agentic-vocabulary`, supplemented by any matching entry under "Judgment notes." When a cue instructs the auditor to read, search, or compare, performing that check is part of detecting the cue.

### Comment phrasing

- Negation or contrast phrasing such as "not X," "rather than," or "instead of." Suspect "unsolicited clarification," "session leak," and "unsolicited history."
- Defensive remarks preempting doubt or criticism, such as `// This is intentional` or `// Not a bug`. Suspect "unsolicited clarification" and "session leak."
- Caveats or concessions attached to a statement. Suspect "unsolicited clarification."
- Prohibitions in comments. Suspect "unsolicited clarification" and "context-bound statement."
- Notes listing cases the code does not handle. Suspect "unsolicited clarification" and "context-bound statement."
- Historical narration of what changed, such as `// renamed from Z` or `// previously returned Y`. Suspect "unsolicited history."
- Version-relative qualifiers such as "the refactored path." Suspect "version-bound description."
- Comments that paraphrase the adjacent identifier, signature, or code lines. Suspect "redundant statement."
- Comments explaining how to read the code rather than why the code is written that way. Suspect "wrong-layer patch."
- Comments naming current callers or caller assumptions, such as "Used by X" or "Assumes callers validated input." Suspect "caller-bound framing" and "snapshot reasoning."
- Doc comments framed in one caller's domain, workflow, or vocabulary. Suspect "caller-bound framing."
- Justifications appealing to current call sites, currently observed inputs, or today's file layout. Suspect "snapshot reasoning" and "unwarranted condition."
- Conditions stated for adopting or deferring a design choice, such as "extract once a second caller exists" or "skip check because X validates." Suspect "unwarranted condition."
- Claims of equivalence such as "same as X" or "as in X." Suspect "false analogy."
- Unresolved questions or deferred choices left in comments, such as a TODO asking which behavior is wanted. Suspect "untracked question," "offloaded decision," and "off-purpose content."
- Comments on nullable or optional fields asserting conditional presence, such as "never null when X." Suspect "wrong-layer patch."
- Public doc comments mentioning private types, internal mechanisms, or hidden steps. Suspect "exposed internals" and "unabstracted detail."
- Declaration-level doc comments detailing one individual member, such as a struct doc explaining a single field's edge cases. Suspect "unabstracted detail."

### Enumerations, references, and terms in comments

- Explicit lists or inline series (such as "A, B, or C" or "A, B, and C") not marked as examples. Ask whether other valid cases belong and whether routine code edits will make the list stale. Suspect "unabstracted detail" and "staleness surface."
- Hardcoded specifics in prose, such as counts, file paths, line numbers, versions, or dates. Suspect "staleness surface."
- The same point stated twice, whether verbatim or paraphrased. Suspect "redundant statement."
- Unresolvable conversational references such as "as discussed" or "as agreed." Suspect "vestige" and "session leak."
- Positional code references such as "the call above." Suspect "staleness surface."
- Terms in backticks that name no symbol. Search the repository first. Suspect "unmarked coinage."
- Multi-word compound labels that match no declaration. Search the repository first. Suspect "unmarked coinage."
- Comments stipulating local terminology, such as "below, the post-flush state is called settled." Apply the Defined terms principle.

### Names

- Version-relative identifiers such as `newParser`, `parserV2`, or `legacyHandler`. Suspect "version-bound description" and "needless backward compatibility."
- Multi-noun identifiers that require rereading to untangle how their words relate. Judge the underlying concept first under the Structural naming principle.
- Unqualified generic identifiers such as `budget` for a retry budget or a type named `Handler`. Check the concept's definition and the boundary's promise before treating the name as merely broad, applying the Structural naming principle.
- Clusters of near-identical names in one scope. Suspect "wrong-layer patch," the first cause under the Structural naming principle.
- Qualifiers added solely to keep two colliding names apart. Suspect "wrong-layer patch," the first cause under the Structural naming principle.
- Identifiers named after their current caller. Suspect "caller-bound framing," the second cause under the Structural naming principle.
- Public identifiers named after private data representations or internal mechanics. Suspect "exposed internals," the second cause under the Structural naming principle.
- Identifiers containing "and," or needing "and" to name their role. Suspect "split focus."

### Structure

- Functions or blocks too long to grasp in a single reading. Suspect "overlong block."
- Function bodies mixing high-level orchestration with low-level data manipulation. Suspect "split focus."
- Callers accessing another module's private state or helpers. Suspect "misplacement."
- Boolean flags or special-case branches inserted into an unchanged structure by the current edit. Suspect "under-scoped change."
- Purely additive diffs that leave every preexisting construct untouched. Suspect "under-scoped change."
- Separate entry points or thin wrappers proliferating per call site. Suspect "under-scoped change."
- Superseded interfaces kept beside replacements, such as aliases, deprecated wrappers, unused parameters kept for callers, or old and new paths both kept behind a flag. Suspect "needless backward compatibility."
- Null checks or guards. Suspect "vestige" and "wrong-layer patch."
- Branches that silently return fallback defaults, substitute empty values or null, or suppress errors. Suspect "silent fallback."

### Units questioned or compared

No surface phrase flags the cues in this section. Detect them by actively questioning and comparing units as specified.

- Peer units in a scope: read siblings first and check for deviations in naming, parameter order, file layout, or human language. Suspect "sibling mismatch."
- Edited units: check whether sibling units retain an older pattern that the edit superseded. Suspect "sibling mismatch" and "under-scoped change."
- Cases in a region: compare the dedicated code and commentary for each case (such as helpers, parameters, branches, or notes). Check how each case compares with neighboring cases and with the region as a whole. Suspect "salience leak."
- Helpers, types, parameters, and claims: ask what inside the current scope requires or supports each one, especially where nothing uses it. Suspect "session leak" and "vestige."
- Comments claiming class properties, frequencies, causes, nonexistence, or load- and user-dependent effects: check that in-scope evidence supports their scope and certainty. Also check that inferences are marked. Suspect "overclaim."
- Unqualified rules or verdicts in comments: check whether readers can tell their scope from the code and surrounding comments, considering any stated reason. Suspect "context-bound statement."
- Comments with non-obvious readings: check whether adjacent code or nearby comments settle the intended meaning. Suspect "context-bound statement."
- Every function or block: judge from the state it reads and mutates whether its host module owns that subject. Suspect "misplacement."
- Constants, branches, or tables: check whether they duplicate a definition maintained elsewhere. Suspect "staleness surface" and "misplacement."
- Runtime validations or assertions: ask which party guarantees or imposes the constraint and whether enforcement is in that party's code. Suspect "misplacement" and "under-scoped change."
- Every function, block, type, or module: ask what each internal part does and how the parts cohere. Suspect "split focus" and "misplacement."
- Newly added functions, types, or modules: search beyond the edited module for existing elements with overlapping responsibilities or case lists. Suspect "unintegrated addition" and "under-scoped change."
- Narrow subtypes: search the codebase for an existing general type that they specialize independently. Suspect "unintegrated addition."
- Guards, locks, retries, or caches: compare them with similar-looking code nearby to verify that the reason for the construct applies here. Suspect "false analogy."
- Engineering choices in the change (such as new dependencies, unrequested behavior changes, or narrowed scope): check whether the user might dispute them. Suspect "silent decision."
- Every declaration name: ask without inspecting call sites whether an outside reader can tell what it names. Suspect "caller-bound framing" and "wrong-layer patch."
- Every comment claiming what code does, guarantees, or never does: read the target code across the full claimed scope to verify accuracy. Suspect "silent contradiction."
- Every comment and sub-clause in focus: test whether it is worth its cost. Suspect "over-documentation."

## Judgment notes

Apply the definitions in `fal-agentic-vocabulary` first. These notes cover medium-specific cases, priorities between principles, non-obvious fixes, and how to act when evidence is incomplete.

### The "redundant statement" antipattern

A brief doc summary echoing parts of an identifier is worth its cost when it states intent or scope that the identifier leaves open.

### The "unsolicited clarification" antipattern

Standalone negative sentences or prohibitions are worth their cost only when they prevent a costly, plausible mistake. Keep qualifiers whose removal falsifies a claim, or narrow the claim directly to its true scope.

### The "staleness surface" antipattern

When duplicated definitions must remain, derive the secondary value from the source or make divergence fail visibly (as with an exhaustive match at compile time).

### The "needless backward compatibility" antipattern

When the request did not ask to preserve a superseded interface alongside its replacement, remove the old interface and migrate its callers. When it cannot be confirmed whether keeping the old interface was required, leave it in place and report it.

### The "overclaim" antipattern

When in-scope code and evidence establish the exact supported boundary, tighten the comment's claim directly. Otherwise report the comment untouched, since guessing a weaker claim risks understating what the writer actually verified.

### The "false analogy" antipattern

When the rationale behind the original construct or rule cannot be determined from the repository, leave the code untouched and report the questionable parallel.

### The "silent decision" antipattern

Code alone never shows whether a disputable choice was presented to the user. Report the choice for review with session context rather than adding an explanatory code comment.

### The "untracked question" antipattern

Because an inline TODO may be the sole record of an unresolved question, never delete it without migrating it. When the repository has no place where open questions are tracked, leave the comment intact and surface the question in the report.

### The "silent contradiction" antipattern

Whenever the code rather than the comment might be wrong, leave both untouched and report the discrepancy.

### The "caller-bound framing" antipattern

A minimal note such as "Used by X" may stay while structural decoupling is deferred. Elaborating on caller behavior or passed values breaches the contract boundary.

### The "session leak" antipattern

When a leaked element or comment indicates a surprising property that outside readers need to know, replace it with a direct statement of that property.

### The "salience leak" antipattern

Dedicated branches or helpers that are built for a single case and absent from sibling cases can often be merged into the general path.

### The "context-bound statement" antipattern

When a comment's original context is unknown, leave it unchanged rather than guessing a rewrite. Report both the comment and the meaning taken from the code and comment.

### The "version-bound description" antipattern

When stripping a version qualifier such as `new` or `v2` causes a name collision, two constructs compete for one name. Decide which construct owns the concept. The superseded one usually falls under the "vestige" antipattern and can be deleted.

### The "unmarked coinage" antipattern

Recurring coined labels in comments usually signal a concept missing its own declaration. Evaluate the concept under the Structural naming principle before replacing the label.

### Principle of Defined terms

Judging a definition overly broad or narrow requires an objective benchmark such as the code described or a governing specification. Report unsettled boundaries or conflicts between a definition and usage without editing when it is unclear which side is right.
