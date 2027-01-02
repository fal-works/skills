---
name: fal-agentic-vocabulary
description: Shared vocabulary of named principles and antipatterns for work performed by LLM agents. The vocabulary covers artifacts such as documentation, code comments, software design decisions, conceptual models, and plans. Useful for understanding the user's priorities before substantial writing or design work and for interpreting feedback that names or implies these principles and antipatterns. Also useful for guiding changes that affect structure and for counteracting characteristic biases of LLM output.
---

# Agentic vocabulary

This skill defines a vocabulary for the structural and editorial concerns that recur in work produced by LLM agents. It covers concrete artifacts such as documentation, code comments, and software design decisions, as well as abstract structures such as conceptual models, classifications, and plans. Rather than setting mechanical rules that dictate an outcome, the vocabulary provides terms for judging whether a principle applies to a specific case.

Six default biases of LLM output produce the failures named here, and the vocabulary counteracts each one:

- **Anchoring bias.** Existing visible structure and state constrain the output beyond what is warranted. The writer treats them as fixed and makes new work conform to them.
- **Local bias.** The writer inspects only the unit under edit, ignoring its siblings, its parent structure, and the external reality it has to match.
- **Additive bias.** Generation costs almost nothing, whereas reading and maintenance are expensive. The writer adds material without first selecting, reusing, or reducing.
- **Contextual bias.** The writer composes directly from the working session rather than rebuilding the material for an outside reader. Details prominent in the session appear where readers do not need them, while facts obvious in it go unstated as though readers already knew them.
- **Compression bias.** The writer pursues brevity by condensing phrasing rather than by cutting unnecessary content.
- **Defensive bias.** The writer avoids breaking, deleting, omitting, or admitting error, preferring to add, preserve, accept silently, and hedge preemptively. When a choice has a risk of being wrong, the writer defers it or leaves it to someone else.

Each principle has its own section stating what the principle requires, together with a test when one exists. Each antipattern is defined under the primary principle that prevents it and cited by name elsewhere.

The vocabulary applies throughout an agent's work, whether invoked explicitly or not.

Difficulty during the work is one occasion to consult the vocabulary. When local adjustments fail to resolve a problem, one of the failures named in this skill is usually the cause. Common symptoms include an unsatisfactory name, content that does not fit the structure, or an urge to hedge a claim or keep old material. Consulting the relevant section helps more than continuing local adjustments. A critique that challenges one of the work's premises signals the same need.

Feedback from a user or reviewer is another occasion to consult the vocabulary. A remark may name a concern directly or describe only a symptom, such as a naming complaint indicating the Structural naming principle. Under the Applicability principle, feedback applies wherever its underlying reason holds, and any revision answering feedback is judged by the same principles as new work.

Under the Applicability principle, an antipattern name applies only when the defined failure actually occurs, not merely when a case resembles a mentioned surface form. Because each name captures one aspect of a defect, several antipatterns can apply to the same case.

## What the unit contains

### Principle of Necessity

Necessity requires that anything added be worth its cost. Every addition taxes reader attention now and project maintenance later, so omission is the default. Content is worth its cost only when the reader genuinely needs it and cannot get it from existing material. Being true, relevant, or unstated elsewhere is insufficient. In documentation, worthwhile additions are most often contracts or non-obvious reasons.

The test is to name what the reader needs the content for, given the unit's purpose. Noting that the reader would know less without the passage does not establish a need.

Real brevity comes from cutting material that is not worth its cost, not from compressing the wording of material kept.

A request to make something clearer does not by itself justify adding text. When the point is already present, extra sentences usually obscure rather than clarify it, so rewriting the existing text comes first.

The **"over-documentation"** antipattern is content in a document or comment that is not worth its cost. Two common specializations have names of their own: the "redundant statement" antipattern and the "unsolicited clarification" antipattern.

The **"redundant statement"** antipattern restates information already present in the artifact, creating a copy that becomes inaccurate when the original changes. Two passages are copies when either answers the same question for the same reader, whereas merely sharing a topic does not make them copies.

The **"unsolicited clarification"** antipattern is a passage written to forestall a misreading, objection, or doubt that the reader would not otherwise have. Typical forms include preemptive justifications, negations of alternatives, contrasts with neighboring concepts, out-of-scope disclaimers, caveats, and concessions. Such clarifications introduce the very doubts they are written to prevent.

The **"staleness surface"** antipattern is fragile detail that routine changes can silently falsify. Stating the point one abstraction level higher often conveys what the reader needs while remaining accurate across routine changes.

The **"overlong block"** antipattern is a paragraph, list item, function, or code block that exceeds the length its role warrants. Visible length is only the symptom, caused by unneeded content, multiple roles, or fine detail belonging to a narrower scope. Whether the content is needed is settled before any split, because splitting removable material wastes effort.

Underapplying this principle is the commoner failure, yet overapplication also occurs. Applying the Necessity principle means judging how much to keep rather than stripping text to a bare minimum. Overapplication removes material that is worth its cost, such as the following:

- Statements supplying context the reader genuinely lacks, however brief the remainder would look without them
- Qualifiers whose removal turns a true claim into a false one
- Sentences that introduce no new fact yet state a relation or status the reader needs
- Repeated nouns or function words that settle how a phrase parses

### Principle of Unit focus

Unit focus requires that a unit serve a single role at its level of granularity. Documentation units include sentences, paragraphs, lists, sections, and documents, while code units include functions, types, and modules. Units acquire multiple roles when early structure stays frozen as material accumulates, or when two units are compressed into one for brevity.

The test is to name the unit's role. It passes when one phrase can state that role without an "and" joining two distinct jobs.

Multiple roles inside one unit obscure each other, as when high-level orchestration and low-level data manipulation share a single function body.

Splitting an unfocused unit need not preserve its current boundaries. When interdependent roles cannot be separated in place, recomposing the surrounding region around its true roles redefines the unit boundaries altogether.

The **"split focus"** antipattern is a unit with more than one role or concern. It is independent of size, whereas a single-role unit that simply grows too large exhibits the "overlong block" antipattern.

Overapplying this principle fragments cohesive material and forces the reader to reassemble the pieces. Extracting a trivial helper function, for instance, can require readers to consult a separate definition merely to follow the caller's basic control flow.

## What determines the unit

### Principle of Purpose

Purpose requires that what a unit is for be identified before writing or editing it, and that everything written inside serve that use. That purpose comes from explicit statements or from the kind of unit, never from an inventory of what the unit currently happens to contain. A document's purpose is what its reader uses it for, a module's purpose is its responsibility, and smaller units have purposes of the same kind.

A unit, its parent structure, or the user may state its purpose explicitly. More often nothing states it, and the kind of unit indicates a standard use, since plans, specifications, decision records, and open-question trackers serve distinct uses. Recognizing a standard purpose normally takes a brief judgment needing neither user confirmation nor an explicit statement.

Inferring purpose from whatever is currently in the unit justifies all existing content. Every later addition then enlarges the basis of inference, leaving the inferred purpose unable to exclude anything.

When neither a statement nor the kind of unit identifies what a unit is for, the user makes that design decision on the writer's proposal. Recording that agreed purpose inside the unit gives future writers access to a decision they could not otherwise infer.

The test is to name what the unit is for independently of its current contents, and to state how the content serves that use.

A unit's purpose can also fix the point in time it describes, such as a recorded moment or the state before or after a process. Statements in the unit hold at that time unless they name another time, and later changes or decisions do not alter a recorded moment.

When content is worth its cost under the Necessity principle yet fits no unit, the writer proposes a new unit or structure, or reports it. Feeling tempted to place it into whichever unit happens to be open is the warning signal described under the Redesign principle.

The **"off-purpose content"** antipattern is material that fails to serve its unit's purpose, even when accurate and related to the unit's topic. It commonly appears because that unit happened to be under edit when the thought arose. Because readers do not consult the unit for that use, the material can go unread. When worth its cost, that material belongs in a unit built for it.

### Principle of Placement

Placement requires that a unit appear in the place that covers its subject, stated at the abstraction level of that place. Every unit has a subject, and every place covers a scope. For example, a comment covers its declaration, a section covers its topic, and a module covers its responsibility.

Misplaced units fail in two ways:

- Changes that falsify the unit happen elsewhere without prompting updates.
- Readers either look elsewhere or interpret the unit as a property of the host location.

The test is to name what the unit is about and what the host location covers, verifying that both scope and abstraction level match.

Scope also fixes abstraction level. For example, module headers state module responsibilities, function comments state call contracts, and type comments state roles. Fine detail about a sub-element belongs next to that sub-element, while orientation material belongs where a newcomer looks first.

Document sets split into overview and detail layers already assign each kind of material a place. For instance, worked examples and item-by-item walkthroughs belong in the detail layer rather than the overview.

Code follows the same rule. Logic belongs with its subject, and callers accessing another module's internals reveal a misplaced boundary. Co-located responsibilities invite asking whether they share a true subject or merely a file, because accidental co-location appears deliberate.

The subject of any constraint is the party that guarantees or imposes it. Module-wide guarantees belong on the module's own types, whereas a restriction imposed by one caller belongs in that caller's layer with that caller as subject.

An urge to repeat a caveat in multiple places for safety usually signals either a misplaced caveat or overlapping scopes.

Matching a location's subject still leaves open whether the material serves that location's use, which the Purpose principle governs.

The **"misplacement"** antipattern is a unit placed outside the location that covers its subject at the matching abstraction level.

The **"unabstracted detail"** antipattern specializes the "misplacement" antipattern to mismatches of granularity. The unit's subject belongs to what the place covers, yet the unit states it in finer detail than that place's abstraction level warrants.

### Principle of Structural fix

Structural fix requires that a difficulty be traced to its root cause before being resolved. Trouble writing, naming, or fitting material into a structure usually results from a flaw one level up, as a clumsy API reflects a flawed model.

The test is to ask what would have to change one level up for the local difficulty to disappear. A concrete answer forms a structural hypothesis to verify rather than an automatic conclusion.

The **"wrong-layer patch"** antipattern addresses the visible symptom while leaving its structural cause intact. Examples include padding an empty heading with filler text, adding runtime checks for states types could exclude, and excusing structural flaws in prose.

### Principle of Redesign

Redesign requires that a structure be rebuilt for coherence under changed assumptions rather than patched under old ones. It specializes the Structural fix principle, starting from a changed premise rather than a visible symptom. The rebuilt structure reads as though always built that way.

The test is whether a writer who never saw the earlier version would choose these same boundaries, sections, and types.

A complete redesign accounts for everything it supersedes, including functions replaced, helpers generalized, and special cases absorbed into the general path. Every existing element needs an explicit disposition, since reading old code is not the same as deciding its fate.

During editing, an urge to force new content into an existing structure signals changed assumptions, requiring the affected scope to be rederived from its responsibilities.

The **"under-scoped change"** antipattern lets the old structure dictate the boundary of an edit after premises have changed. Specializing the "wrong-layer patch" antipattern to the part under edit, it inserts flags, conditions, or special cases into an unchanged design.

The **"vestige"** antipattern is a superseded remnant, such as dead code, obsolete structure, or an outdated assumption, that the current design makes unnecessary. Specializing the "under-scoped change" antipattern by its result, it arises when a current or earlier edit omits deletions required by the design. "Vestigial" means superseded rather than merely unexecuted today, since unreached code still belongs when the current design accounts for it.

The **"needless backward compatibility"** antipattern deliberately preserves a superseded interface alongside its replacement when full replacement was called for. Like the "vestige" antipattern, it specializes the "under-scoped change" antipattern. Whereas remnants remain by oversight in the "vestige" antipattern, the writer here assumes uncritically that callers must not be broken. Compatibility is the user's decision, so when the user asks for a replacement without asking to keep the old interface, the old interface is removed.

### Principle of Examined assumptions

Examined assumptions requires that a judgment treat something as given only when a sound reason justifies doing so. What a judgment takes as given is its assumption, across placement, classification, naming, scope, and whether an element belongs at all. Common unexamined assumptions treat the current state as permanent or treat a relevant fact as a decisive condition.

The current state includes current callers, existing wording, and how existing structure divides its subject. Much of that state reflects historical accumulation and is neither guaranteed nor deliberately chosen.

Treating a consideration as a necessary or sufficient condition assumes that it legitimately governs the conclusion. A fact can be accurate and relevant without carrying decisive weight unless the work's purpose, constraints, or established criteria give it that role.

The test is to identify what the judgment takes as given and state why it holds firm. Existing today, appearing in feedback, or being easy to check is no reason. A contract, an invariant, or reader reliance on shared form is.

When structure and content conflict, this test settles which side yields. Justified structure holds firm under the Sibling consistency principle, whereas unjustified structure gives way under the Structural fix principle.

Unexamined assumptions produce visible defects. Examples include the "misplacement" antipattern in placement, the "caller-bound framing" antipattern in naming, and the "under-scoped change" antipattern in edit scope.

The **"snapshot reasoning"** antipattern treats mutable state (such as callers, references, inputs, or outline divisions) as fixed, though current or future edits can change it. In its sharpest form, an edit redesigning an artifact treats that artifact's current shape as an immovable constraint.

The **"unwarranted condition"** antipattern elevates a fact into a necessary or sufficient condition without justification from the work's purpose or constraints. Visible facts about existing structure, such as where information currently appears or whether another item covers a case, often distort judgments this way. Whereas the "snapshot reasoning" antipattern treats a mutable fact as fixed, unwarranted condition treats a fact as a governing condition regardless of its stability.

### Principle of Calibrated claims

Calibrated claims requires that a statement claim no more than the writer's grounds support whenever the difference affects what the reader does with it. Specializing the Examined assumptions principle to statements, it targets claims exceeding the writer's observations, checks, sources, or inferences from them.

A statement claims whatever its reader reasonably takes it to claim from the text alone. Readers normally take an unqualified statement as an established truth across every case its words cover. Yet writers often leave unsettled both how strong a claim their grounds support and how strong a claim their wording makes.

The test is to state the underlying grounds and then read the statement as an established universal claim across its literal scope. It passes when the grounds support that reading, or when readers act identically under the narrower supported claim, as with harmless exceptions to a rule.

Words that bound scope or certainty form part of the claim itself rather than extra caveats added to it.

Statements prone to exceed their grounds include claims about whole classes, frequencies, causes, nonexistence or nonoccurrence, and predicted human or system behavior.

The **"overclaim"** antipattern is a statement taken as broader or more certain than the writer's grounds support, when that difference affects what the reader does. Common forms state partial observations as universal rules, tendencies as invariants, or inferences as verified facts. The remedy is wording calibrated to the grounds (often via one limiting word) or obtaining stronger grounds when the reader's use requires the stronger claim.

Overapplying this principle weakens verified facts or adds uniform hedges to every sentence. Understating established facts withholds knowledge the writer already confirmed, forcing readers to verify it again, while indiscriminate hedging hides which statements have real uncertainty.

### Principle of Applicability

Applicability requires that any established rule, decision, criterion, named concept, or review correction be applied according to the reason for which it was established. Neither the literal phrasing of the rule nor superficial similarity to an earlier case decides coverage.

The test is to state the underlying reason for what was established and verify that the same reason operates in the case at hand. When that reason cannot be stated, the rule is not yet understood well enough to apply reliably.

Resemblance to established wording or a covered case is weak evidence, especially because describing a case while reading a rule borrows the rule's wording. Describing the case in plain, independent terms first avoids begging the question.

Review corrections usually cite a single line, example, or phrase, marking where a failure surfaced rather than its full extent. The failure recurs wherever the correction's reason holds, while merely avoiding the cited phrase misses sibling failures and alters passages where the reason never applied.

The **"false analogy"** antipattern applies an established rule or precedent based on surface resemblance without verifying that its underlying reason holds in the new setting. Because the cited rule itself may be valid and accurately quoted, nothing inside the sentence reveals the error.

### Principle of Focused review

Focused review requires that the writer present for user review everything needing the user's judgment and nothing else. Because review attention is scarce, unpresented judgment calls go unexamined while routine choices dilute focus on the decisions that matter.

Across design choices, scope, and premises, two cases need user judgment: a disputable writer choice, or a choice needing input only the user has. Every other choice stays out of the review request.

Whenever the writer has what a decision needs, the writer makes the decision. When such a decision is under the user's authority, the writer decides what to propose and states a concrete proposal rather than an open question. Stating a proposal does not preempt user authority, since the user can revise or reject it on review.

When a decision immediately needs input only the user has, the writer asks directly. When work does not yet need that decision, it remains an open question in a place where open questions are tracked. That place is one the user consults to see what remains undecided. Once work needs that decision, the writer asks the user.

Recording a choice inside an artifact does not ensure review unless the user reads it as a decision. When the user is the artifact's reader, as with a plan or proposal, the writer states the decision there. When the artifact serves other readers, the writer states the decision when reporting the work. What the artifact itself says is judged for its own readers under the Necessity and Session-blind principles.

The test is to check whether the choice requires input only the user possesses. If not, and the choice is disputable, the test is whether the user will recognize it as a decision without searching. For undecided matters, the test is whether they appear in a place where open questions are tracked.

A shared premise underlying several downstream choices can itself be disputable and belongs explicitly alongside those choices. Dividing a proposal into isolated item-by-item questions tends to leave shared premises unstated everywhere.

The **"silent decision"** antipattern settles a disputable matter without the user reading it as a decision. It either omits all mention of an assumed premise or narrowed scope, or states the choice as established fact inside descriptive prose.

The **"untracked question"** antipattern leaves an undecided matter outside a place where open questions are tracked. Examples include notes in unrelated units (the "off-purpose content" antipattern) and remarks left mid-conversation. With nothing prompting resolution when work needs it, the question goes unanswered.

The **"offloaded decision"** antipattern leaves a choice to the user, directly or as an open question, when the writer already has what deciding needs. A question that leaves to the user part of the work that the writer can do is the same failure. Typical forms include bare option lists without a recommendation, questions answerable by the writer's own investigation, and proposals divided into piecemeal approval prompts.

Overapplying this principle interrupts the user for decisions before the work actually depends on them.

## What is already there

### Principle of Sibling consistency

Sibling consistency requires that a unit match the form shared by its peers, including density, tone, vocabulary, language, outline, naming, parameter order, and layout. Readers infer patterns from one sibling and rely on them across the rest, so an isolated local improvement breaks predictability across the entire group.

The test is to state the shared conventions of the sibling set explicitly before drafting the new unit, rather than relying on accidental conformity.

Using variation that the shared structure allows, such as optional sections or permitted merging, counts as conforming. When material genuinely does not fit even then, the conflict is reported under the Visible conflict principle rather than resolved silently in one place.

The **"sibling mismatch"** antipattern is a unit breaking form with its peers, such as an outsized list item, a language shift, or an odd layout. Within a single document, peer sections or peer list items form the nearest sibling group.

Overapplying this principle compresses substantive content merely to match terse neighbors, rather than cutting unneeded material first under the Necessity principle.

### Principle of Discovery

Discovery requires that existing elements be located first and any addition be explicitly related to them. Search extends beyond the unit under edit because existing types for the same concept usually appear in other modules and existing statements in other documents.

The test is to name the existing element that the addition extends, specializes, replaces, merges into, or deliberately accompanies as a peer. Inability to name any relation usually reveals that no search took place.

A plan or proposal framed purely as adding something signals during the work that the required relation to existing material remains unsettled.

Unconnected additions keep future fixes from propagating between counterparts and leave readers to determine how overlapping pieces relate.

The **"unintegrated addition"** antipattern adds an element without relating it to the existing model. Examples include overlapping logic, an unlinked subtype, and a parallel vocabulary. Overlap size does not define the failure. Exact duplication is merely the extreme case. Even distinct concepts that look similar need their relation settled so they diverge cleanly.

Overapplying this principle merges a distinct role into an existing element merely because search found it, causing the "split focus" antipattern instead of peer placement.

### Principle of Visible conflict

Visible conflict requires that any discrepancy between two things expected to agree be made visible rather than hidden. In code, invariants that static types cannot enforce are asserted, following the established fail-fast principle. In documentation, disagreements between prose and its subject are reported rather than silently patched on one side.

The test is whether a violation is reported directly to someone able to act on it.

The **"silent fallback"** antipattern hides a broken invariant in code, such as by returning a default, suppressing an error, or substituting null. Execution then proceeds as though nothing failed.

The **"silent contradiction"** antipattern is an unreported disagreement between a description and the reality it purports to describe.

## What is outside the boundary

### Principle of Reader's position

Reader's position requires that every artifact start from what its target reader can see rather than from what its writer knows. Identifying who reads the artifact and what context they possess comes first, because three distinct knowledge gaps separate writer from reader:

- Boundary: The writer sees internals and current callers, whereas an external reader sees only the exposed boundary. The Contract principle governs this gap.
- Session: The writer holds instructions, discussion, and earlier versions, whereas a future reader has none of them. The Session-blind principle governs this gap.
- Namespace: The writer knows the referent behind imprecise shorthand, whereas the reader resolves only shared public namespaces. The Words that resolve principle governs this gap.

Identifiers and doc comments address the same reader and answer to all three principles alike.

### Principle of Contract

Contract requires that a name or description state what its boundary promises to outsiders and nothing beyond that promise. Its placement determines which boundary applies. Public symbols and their doc comments are at the public boundary, body comments are within it, and module design notes are at the module boundary. The Contract and Placement principles connect here, because subject determines placement and placement determines the boundary.

The test is whether the name or description can be phrased as a promise whose subject is the element itself. A mechanism is part of that promise only when the boundary guarantees it, in which case it cannot change freely and is no longer internal. Facts about current callers are external observations rather than promises.

Comments and names addressed strictly to internal maintainers fall outside this principle and follow the Placement principle instead. At an external boundary, mentioning an internal mechanism has one valid use: explaining externally visible behavior that would otherwise surprise callers.

Two antipatterns breach this boundary from opposite directions.

The **"exposed internals"** antipattern leaks private implementation concepts to external readers who neither see them nor care about them.

The **"caller-bound framing"** antipattern names or describes a general element from one current caller's perspective rather than stating what the element itself promises.

### Principle of Session-blind

Session-blind requires that finished work be composed for a reader who never witnessed the working session. Understanding gained during the session, not the session itself, provides the material. Session-bound writing inflates what the session highlighted and omits what the session made obvious.

The test is whether a writer with the same understanding who never experienced this session would choose this fact, framing, emphasis, example, and phrasing.

Private chains of reasoning inside the writer's own thoughts belong to the session just as much as visible chat messages do.

Units matching discussion points one-for-one (a passage or branch per concern raised) warn that the session may have selected them, so each unit is tested.

Mentioning a rejected alternative typically looks justifiable inside the session. However, it is worth its cost only when an outside reader would expect that alternative and need the reason. The test is whether a reader who never heard of the alternative benefits from learning about it.

The **"session leak"** antipattern leaves raw traces of the session in the output, such as restated instructions, rejected session alternatives, or pointers to session-only artifacts.

The **"salience leak"** antipattern lets session history distort proportion, giving excess emphasis or narrow examples to discussed points while de-emphasizing or omitting undiscussed points.

The **"context-bound statement"** antipattern makes a claim whose meaning depends on unstated context, such as the question answered, case settled, or conditions of a result. Outside readers then take a different, broader, or more certain meaning than intended. Fixing it means supplying wording that gives an outside reader the intended meaning, or removing the statement.

### Principle of Version-blind

Version-blind requires that the current state be described as though by a writer who never saw earlier versions. Specializing the Session-blind principle to prior versions, it applies when readers want current state, while decision or event records keep the history they record.

Writing as though earlier versions never existed prevents two mirror-image defects.

The **"version-bound description"** antipattern frames current behavior relative to an older design as though readers knew the baseline. Because the comparison looks substantive, writers and fresh auditors often keep it, even though readers seeking current behavior want the current state alone.

The **"unsolicited history"** antipattern narrates changes (such as replacements or prior names) for readers who neither know nor need history. It also fails the Necessity principle.

### Principle of Words that resolve

Words that resolve requires that every term resolve to a meaning accessible to the reader without asking the writer. Accessible meanings appear in namespaces the reader already commands, including repository code identifiers, established domain terminology, and terms explicitly defined in tracked project documentation.

The test is whether the reader can determine what every term refers to without consulting the writer.

A local definition helps only when every term in it resolves. Once terms resolve, the Defined terms principle judges whether the definition is worth its cost and well constructed.

Unfamiliar vocabulary already appearing in project files warrants checking for an actual definition before adoption. Only an explicit statement of meaning defines a term, whereas headings and prominent uses remain mere uses, often coinages from earlier sessions normalized by repetition.

In code, falling back on a vague everyday noun usually indicates an unsettled contract or abstraction boundary, calling for the Structural naming principle.

The **"unmarked coinage"** antipattern introduces a term with no findable referent, typically either private session shorthand or a compressed compound intelligible only to its author. Wrapping such a phrase in backticks falsely mimics a real code identifier while leaving the underlying term unresolved.

Overapplying this principle treats broad claims or deliberately open details as unresolved vocabulary. However, when every word resolves, broad or open-ended prose satisfies this principle. Even then, leaving open what the unit's purpose needs settled is a defect of content rather than vocabulary. Likewise, claiming more than the grounds support is a defect of content governed by the Calibrated claims principle.

### Principle of Structural naming

Structural naming requires that a name be treated as a claim about design structure rather than a cosmetic label to swap in isolation. A good name states what a concept provides to its scope and distinguishes it from neighbors. A stubbornly bad name indicates one of three causes, checked in order:

1. An ill-defined concept (the Structural fix principle), in which a name is expected to express a distinction missing from the design. Restructuring sometimes eliminates what needed naming.
2. An unstated promise (the Contract principle), in which the name reflects a caller's view (the "caller-bound framing" antipattern) or internals (the "exposed internals" antipattern). Alternatively, a name stating only what the named concept is in itself remains true yet fails to convey what that concept provides to its scope.
3. An unresolved referent (the Words that resolve principle), in which the name uses an opaque phrase (the "unmarked coinage" antipattern) or an unqualified general word.

In code, superficial renaming rarely suffices without first excluding causes 1 and 2. By contrast, in documentation, fixing cause 3 alone is often enough.

### Principle of Defined terms

Defined terms requires that a term be explicitly defined whenever the reader needs a conceptual boundary that ordinary wording and context leave unclear. The definition states that boundary accurately within a recognizable scope. Its benefit is weighed against learning effort and against restricting everyday usage of the word, since recurrence alone does not justify a definition.

Four questions govern every definition:

1. Is a definition needed? Defining an established term is worth its cost when readers both lack and need it. Before a document stipulates a custom sense, ordinary qualifiers or explicit relations are tried first. Multi-word terms need a definition only for what their words leave unstated. The test is to delete the definition, read every occurrence, and name what the reader loses, counting unwieldy repeated paraphrases as part of the loss.
2. Does the name fit? Established domain or project terms are preferred. A newly coined name lets readers infer the rough subject, and a compound is readable only when its head noun already resolves at each use.
3. Does the definition draw the exact distinction? Built solely from concepts the reader already knows, the definition neither over-includes neighbors nor excludes intended cases. The test is checking it against a clear positive instance and a close near miss.
4. Is the governing scope clear, and does every use obey it? Readers can see where the definition applies, and within that scope substituting the definition at each use preserves sentence meaning. Extending a custom term beyond one document is a design decision for the user.

The four questions are interdependent, so a later answer can change an earlier one. For example, narrowing scope under question 4 can change the cost-benefit judgment under question 1.

Overapplying this principle rejects needed definitions merely because a term sounds roughly intuitive, even though intuitive names suggest a topic without fixing boundaries. Another overapplication is including test cases or neighbors from question 3 inside the definition itself. A third is repeating unwieldy paraphrases everywhere merely to avoid defining a term.

## Companion skills

The `fal-docs-style` skill governs the wording of prose in Japanese and English, such as clause relations, term consistency, and internal references. A copyeditor fixes what the text alone settles and reports questions needing outside context. Whenever output includes prose, `fal-docs-style` applies alongside this vocabulary, which covers judgments needing outside context such as purpose, external namespaces, and the grounds for claims.

Applying this vocabulary while drafting does not make auditing finished work redundant, because self-review judges from the writer's position. Judging from that position violates the Reader's position principle. The `fal-agentic-audit` skill specifies how the writer has finished work audited and acts on the resulting report.
