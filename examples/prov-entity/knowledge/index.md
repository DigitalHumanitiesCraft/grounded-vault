---
title: Index
project:
  name: "PROV-DM entity worked example"
  repository: "https://github.com/DigitalHumanitiesCraft/grounded-vault/tree/main/examples/prov-entity"
method:
  name: Promptotyping
  url: https://dhcraft.org/Promptotyping/
status: draft
language: en
created: "2026-10-03"
updated: "2026-12-28"
related: [specification, schema, operations, state, journal]
---

# Index

Human readers start at [[HOME]], and agents start at `CLAUDE.md`, which routes onto these documents.

## Reading paths

- To understand the project, read [[knowledge/specification]] for purpose and parameters, then [[knowledge/state]] for where work stands.
- To produce or check content, read [[knowledge/schema]] for what a well-formed artifact is and [[knowledge/operations]] for the chain that produces it.
- To revise a chapter, start with [[knowledge/operations#Optional chapter readback]]. If the sentence needs new evidence, return to [[knowledge/operations#Build assertions]] and its supporting distillates. For formal checks and their scope, see [[knowledge/operations#Check]].
- To understand a past decision, read [[knowledge/journal]], which is append-only with the newest entry last.

## The six project knowledge documents

| Document | Holds | Changes |
|---|---|---|
| [[knowledge/index]] | navigation, terminology | rarely |
| [[knowledge/specification]] | purpose, parameters, settled decisions | on decisions |
| [[knowledge/schema]] | layer model, document types, anchor mechanics, audit trail | rarely, by decision |
| [[knowledge/operations]] | the chains (acquire, ingest, distill, assertions, chapters, query, check) | rarely, by decision |
| [[knowledge/state]] | source inventory, chapter register, everything volatile | constantly |
| [[knowledge/journal]] | decision history | append-only |

A document is split only when its sections develop divergent update rhythms or divergent readers.

## Terminology

Each term of the vault is defined here and nowhere else. [[knowledge/schema]] fixes the form of what these terms name, [[knowledge/operations]] the procedures that produce and check it, and both use the terms without defining them again. The word instance is used in two senses, the checking instance (validation, machine review, verification) and the vault instance created from the template, and each occurrence is qualified where the context does not settle it.

### Documents and layers

#### Knowledge document

A bounded, maintained document that distills fuller material into what a task needs, readable for humans and agents alike, as [Promptotyping](https://dhcraft.org/Promptotyping/) defines it. The vault knows two kinds, the distillate and the project knowledge document, and the bare term is used only where both are meant.

#### Project knowledge document

One of the six documents in `knowledge/`, which describe the vault itself, its terms, parameters, schema, procedures, state and decisions. It rests on no source, carries no anchor and stands outside the content schema.

#### Source

The original material a statement chain rests on. For a document or a data file it is the original file exactly as it arrived, kept untouched in `00_sources/` or, for a data file that is itself the original, in `10_markdown/data/`, so that every later form of its content can be checked against it. For a publication the original stays outside the vault, and the bibliographic record in `references/` stands for it.

#### Source type

A class of sources, assigned by whether the content of a source may be stored in the vault, and defined by what then stands in the vault for it (a Markdown representation or a bibliographic record), by its distillation operation and by the form of its grounding anchor. The source types are `document`, `publication` and `data`, and the assignment criterion is set out in [[knowledge/schema]] § Source types.

#### Markdown representation

The uniform form of a source inside the vault, produced once and never edited afterwards. For a document it is the converted full text with a block ID on every anchor-relevant paragraph, so that later layers anchor into passages that never change. For a data file it is the file itself together with a Markdown description of its schema, and the anchor into it is a computation rather than a block.

#### Distillate

The source-bound knowledge document, one per source. It condenses what the source says into core statements, each anchored to the source location it was taken from, and holds the source's terms, open questions and optional appraisal beside them. Being bound to a source, it falls under the content schema and its checks.

#### Appraisal

The optional section of a distillate that holds the vault's judgment of the source, such as the standing of its venue, the limits of its method and its relevance. It is the vault's own judgment rather than a report of the source, mints no IDs and can therefore never serve as grounding. Where it shapes the output, it enters there as a posit.

#### Assertion

A single source-supported statement synthesized from the distillates of a topic and grounded in at least one distillate statement. Source-supported means that it rests on sources and never on the author alone. It does not mean that the assertion is bound to one source. A core statement reports what its one source says, while an assertion states the matter, so a further source can join its grounding without the assertion changing. One source is enough.

#### Topic map

The file `MOC-<Topic>.md` in `30_assertions/`, one per topic, which registers the assertions of that topic, while distillates and assertions name their topics in their own `topics` field. The set of topic maps is the controlled topic set.

#### Output

The final product of the vault, one or more documents such as a report, proposal, thesis or paper, held as chapters.

#### Chapter

An output text in which every load-bearing sentence carries a footnote to an assertion and every own conclusion is marked as a posit. It is the unit of the output that is checked and accepted on its own.

#### Posit

A conclusion in the output without source support, explicitly marked with its rationale and open evidence question. It differs from an assertion in kind, not in ripeness, and never matures into one.

### Anchors and statements

#### Anchor

A machine-resolvable reference from a statement to the location it rests on, one layer down. The target of an anchor is an ID that the lower layer minted, a block ID in a Markdown representation or a statement ID in a distillate, or a whole assertion in the case of a chapter footnote. Minting therefore concerns IDs, and anchoring concerns the references that point at them. Each layer carries its own anchor form, a block reference, quotation or computation in the distillate, a grounding anchor into a distillate statement in the assertion, and a footnote anchor into an assertion in the chapter.

#### Block ID

The ID (`^a1b2`) minted once at ingest on a passage of a document representation, the target distillate anchors bind to.

#### Anchor-relevant paragraph

A paragraph of a document representation that carries a statement a distillate could reproduce, and therefore receives a block ID at ingest. Headings, captions, table cells, navigation text and boilerplate carry none. The share of these paragraphs that distillate statements anchor is the coverage, so stamping a block on text no statement could rest on lowers coverage without adding anything checkable.

#### Core statement

A statement in the Core statements section of a distillate that reproduces its source within the source's literal sense. The schema and the operations also call it a distillate statement when they look at it from the assertion layer. It carries exactly one grounding anchor, whose form follows the source type, a block reference for a document, a verbatim quotation for a publication and a declared computation for data. Only core statements can support an assertion.

#### Statement ID

The ID (`^s1`) that ends a core statement, minted only in a distillate, the target assertions bind to.

#### Grounding

The anchor relation between a statement and what it rests on one layer down, source locations for a core statement and distillate statements for an assertion. The anchors that carry it are grounding anchors. It is a structural property an agent can produce and says nothing about whether the statement is true.

#### Source identity

What makes two distillates distillates of the same source. For a document or a data source it is the Markdown representation they name, for a publication it is the bibliographic record together with the text version named in `checked-against`. Two distillates with the same source identity fail validation.

#### Load-bearing sentence

A sentence of a chapter whose claim the chapter would lose if the sentence were struck. Every such sentence carries a footnote to an assertion or, where no source supports it, a posit footnote. Sentences that only connect, announce or summarize what the footnoted sentences already carry are free of footnotes, and a paragraph without any footnote marker raises `W-UNANCHORED`.

#### Posit candidate

A conclusion noted during assertion building that no distillate statement carries, kept in the open questions of the topic map until a chapter either writes it as a posit or a later source lets an assertion carry it.

#### Displaced subject

The case in which a passage supports a statement while its subject is not the matter the assertion is about. Its two named cases are the self-report, in which a source speaks about itself, and the state report, in which a source shows its matter in one state at one time.

#### Provenance chain

The unbroken anchor path from an output sentence through assertions and distillates to source locations. A break anywhere is a defect. Validation detects an anchor that does not resolve, and the quotation check at intake detects a quotation that deviates from a source the vault does not hold.

### Checking

The Promptotyping manuscript divides checking into the same three positions under other names. What this repository calls validation, the check by a script, the manuscript calls verification, and the judgement of a person, here verification, is its scholarly validation. Machine review stands in the place of its agentic review, in a narrower form, because the reviewing LLM judges only the pair it is given. This template keeps its own names throughout the rule documents so prose and YAML keys (`checked.validation`, `checked.machine-review`, `checked.verification`, `status: verified`) never invert each other.

#### Acquisition channel

The way a source entered the vault, one of `handover`, `collection`, `import` and `deep-research`. It changes nothing about how the source is checked.

#### Fidelity check

The last stage of distillation, which compares every core statement against its anchor. For a publication it includes the quotation check, which confirms each quotation character for character against the source text.

#### Coverage

The share of the blocks of a document representation that some distillate statement anchors. It asks whether the passages were used, the direction the anchor chain itself does not check.

#### Validation

Deterministic conformance checking of every file against the schema, by `tools/validate.py` in the reference implementation. It judges resolvability and form. Together with machine review it lifts a distillate or an assertion to `validated`, and it lifts a chapter there alone, once every assertion the chapter cites stands at `validated`.

#### Machine review

Adversarial checking by a language model under anti-anchoring, the condition that the reviewer sees only the pair and never the producing agent's reasoning. It judges per pair whether the lower element supports the upper one, with one verdict from a fixed vocabulary. Together with validation it lifts a distillate or an assertion to `validated`, never higher.

#### Pair

The unit machine review judges. A source pair is a source location (a block with its heading path for a document, a verbatim quotation for a publication, or the schema description, analysis script and result for data) and the core statement anchored to it. An assertion pair pairs the assertion, given as the prose of its Statement section, against its grounding distillate statement (for a single-source assertion) or against all its grounding distillate statements together as one synthesis pair (for a multi-source assertion). Nothing else enters a pair.

#### Verification

Human expert review by the verification role named in [[knowledge/specification]]. It alone establishes evidence and sets `verified`.

#### Evidence

A grounding relation that has passed verification. It is relational and deliberately rare. A fresh vault contains grounding, and evidence arises only through review. Where verification samples, only the sampled relations are evidence, and the document status `verified` records that the sampling rule in the journal was applied to it.

#### Status ladder

The sequence `grounded` → `validated` → `verified`, with `contested` for assertions whose sources conflict and `superseded` for replaced distillates beside the ladder. A document's status is the minimum of the states of its anchors. `contested` is set by assertion building when sources conflict, and only verification resolves it.

#### Audit trail

The principle that status fields record outcomes of checks that actually ran, each with its date on the checked document.

#### Processing status

The column of the source inventory that records how far a source has travelled along the chain, `new`, `ingested` or `distilled`. It is derived from the file state and is distinct from the status ladder, which records checking.

