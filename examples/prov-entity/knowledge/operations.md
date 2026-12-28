---
title: Operations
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
related: [schema, state, journal]
---

# Operations

Every chain of the vault produces or checks artifacts defined in [[knowledge/schema]] and updates the registers in [[knowledge/state]]. Decisions made along the way go to [[knowledge/journal]].

## Production order

The first production cycle runs vertically. One source is carried through every chain below, from acquisition to a written paragraph of a chapter, and validated after each step, before a second source is touched. The tempting order is the horizontal one, converting every original first and then writing every distillate, because each step feels cheaper when repeated. That order produces nothing checkable until the last layer is reached, and a defect in the anchor mechanics then sits in every file at once instead of in one. Agents left to themselves choose it, so the rule has to be explicit.

## Acquire

How a source enters the vault is orthogonal to its type. The acquisition channel is recorded in the `channel` field of the Markdown representation, and for a publication, which has none, in the `channel` field of its distillate.

- For `handover` and `collection`, place the original in `00_sources/`.
- For `import`, export records from the reference library as CSL JSON into `references/`, one file per batch of records.
- For `deep-research`, run the research prompt below. Capture every located publication in the reference manager and export it as CSL JSON into `references/`. The research report itself never becomes a source, and all anchors bind to the located publications.

Originals in `00_sources/` stay out of version control by default, because third-party rights usually forbid redistribution. An original whose rights the project holds is committed by force-adding it past `.gitignore`.

### Deep research prompt skeleton

> Research the topic **{topic from the controlled topic set}** for the project **{project}**.
> Search broadly, then prioritize: peer-reviewed and official sources first;
> exclude: {project exclusion list}. Evaluate candidates at full text.
> Counter-check adversarially: for each candidate finding, search for sources
> that contradict it. Deliver a list of publications with full bibliographic
> data and, per publication, the two or three passages that matter for the
> topic, quoted verbatim. Do not deliver synthesis; the vault synthesizes.

## Ingest

Per source, produce the Markdown representation. The operation is the Markdown conversion, and it runs in two steps. The first step converts the original into structure-preserving Markdown, so that headings, lists, tables and paragraph boundaries survive as the original had them. The second step stamps a block ID onto every anchor-relevant paragraph. After the second step the file is never edited again, because every later layer anchors into these blocks and an edit would move them.

Which converter performs the first step is decided per source, along this list. The chosen converter is recorded in the `converter` field of the Markdown representation, so that a later run can be reproduced or repeated with a different tool.

- Short, simply structured texts are converted by the agent itself, because a tool adds nothing where the structure is already flat.
- Standard office and PDF formats go through MarkItDown or pandoc.
- Complex layouts and scanned documents go through Docling, which works markedly faster when a GPU is available.
- Image sources that require OCR are a named extension point of this profile and are not yet worked out.

1. For a `document`, run the Markdown conversion into `10_markdown/documents/`, note the converter in the frontmatter, set the H1 from the original and fill the metadata block.
2. For `data`, place the data file in `10_markdown/data/`, write the schema description of the same slug and fill the metadata block.
3. A `publication` gets no Markdown representation, because the CSL JSON record in `references/` is the root of this source type.

Then run `uv run python tools/inventory.py <vault root> --write`, which rewrites the source inventory in [[knowledge/state]] from the real file state.

## Supersede

A revised version of a source that already has a Markdown representation enters as a new source. Ingest it under the same slug with a date suffix, distill it, and set the old distillate to `status: superseded` with `superseded-by` naming the new distillate. The old representation and distillate stay in place, because existing anchors resolve against them, and an assertion that rests on a superseded statement is re-grounded in the successor where the successor still carries it, or stays at `grounded` by the minimum rule until it is. Record the supersession in [[knowledge/journal]].

## Distill

One distillate per source, produced as a three-stage chain:

1. In the extraction, an LLM draws the core statements from the source with the canonical prompt (one statement per anchor, no evaluation, no cross-source merging).
2. The formatting is a deterministic pass that enforces the section skeleton, statement IDs and anchor syntax from [[knowledge/schema]].
3. The fidelity check compares each statement against its anchor. For publications, run the quotation check now, while the source text is at hand, record it as `checked.quote` and name the text version it ran on in `checked-against`.

### Canonical extraction prompt skeleton

> Extract the core statements of the source **{source short title}**, and of this
> source alone. Work only from the text given below.
> One statement per anchor. Each statement stands on its own, is understandable
> without its neighbours, and stays within the literal sense of the source.
> Keep with each statement what the passage attaches to it: the speaker where
> the passage reports what a document, its authors or another source say, the
> date or state where it shows its matter at one time, and the set a count or
> share runs over. Name the subject as the passage or its heading path names it.
> Supply no referent, date or name the passage does not give.
> Do not evaluate, do not interpret, do not infer, and do not merge this source
> with any other; the vault synthesizes at a later layer.
> No statement without a nameable source location. Where you cannot name one,
> drop the statement.
> Deliver per statement the statement itself and its source location, in the form
> the source type requires: for a document the block it was taken from, for a
> publication the verbatim quotation with page, for data the computation that
> yields the stated result.
>
> SOURCE: {Markdown representation, quotation set, or data schema description}

The chain iterates. A statement that fails the fidelity check is reformulated or discarded, and the check runs again, until every remaining statement passes.

Extraction is judged in both directions. The fidelity check asks whether every statement has its passage. The coverage figure in the source inventory asks whether the passages were used, and `W-COVERAGE` names a source whose blocks the distillate mostly leaves unanchored. Such a finding is answered by extending the distillate, or by a journal entry stating why the rest of the source is out of scope for this vault.

Where the source is to be judged as well as reproduced, the appraisal is written after the chain has run, so that no evaluation can leak into the extraction the chain checks. It goes into the optional Appraisal section defined in [[knowledge/schema]] and stays outside the fidelity check, which has nothing to compare it against.

The distillate enters at `status: grounded`. Run `uv run python tools/inventory.py <vault root> --write` again, so that the source inventory in [[knowledge/state]] carries the new file state.

## Build assertions

Assertions are where the vault synthesizes, one file per assertion, and the work proceeds by topic in these steps.

1. Enter through the topic map of the topic and read every distillate whose `topics` names the topic, so that synthesis covers the sources the topic actually holds rather than the ones at hand.
2. Gather the distillate statements that concern the same matter, across sources and across source types. A group is the unit an assertion is written from.
3. Write one atomic assertion per group, carried jointly by the sources of that group. Atomic means one statement that cannot be split without losing its point. Name the subject in the words of the grounding statements. Where they leave it unnamed, rework the distillate statement and do not complete the assertion.
4. List in `grounding` every statement ID that supports the assertion, and say in the Support section what each anchor contributes. Where several statements of one source support it, each gets its own entry; machine review judges a single-anchor assertion against its one statement and a multi-anchor assertion jointly against all its grounding statements together.
5. Check each group for a displaced subject and apply the rule [[knowledge/schema]] § Assertion gives for the self-report and the state report.
6. Where a group holds statements that cannot be reconciled, write two assertions instead of one, set both to `contested`, and link them to each other in `contested-with` on both sides. Assertion building is the only step that sets `contested`. A machine review verdict of *contradicts* is a finding that sends the pair back to this step, and verification alone resolves a contested pair by recording which side holds, after which the other side is removed or rewritten.
7. A conclusion that no distillate statement carries is noted as a posit candidate under the open questions of the topic map and never becomes an assertion. The appraisal sections of the distillates are read at this step as posit candidates, never as support, because they hold the vault's judgment of a source rather than its content.
8. Enter every assertion in its topic map with a half-sentence of orientation, and record questions the sources leave open under the map's open questions.

Machine review then runs over every pair of assertion and supporting statement, under the contract below. A verdict below *fully supports* means the assertion is reformulated to the width its sources actually carry, or the grounding is corrected by dropping the anchor that does not carry it and naming one that does. Review repeats on the changed pair.

### Assertion review prompt skeleton

> You are an adversarial reviewer. Below are a distillate statement and an
> assertion that claims to be supported by it. Your task is to refute the
> assertion. Judge only whether this statement supports this assertion; whether
> the assertion is true is out of scope. Answer with exactly one verdict: fully supports
> | partially supports | overreaches | contradicts | not in the text. Then give
> one sentence of justification, and where the verdict is not *fully supports*,
> name the part of the assertion that the statement does not carry. If the
> statement reports what its source says about itself, or shows the matter in
> one dated state, the assertion is fully supported only if it keeps the speaker
> or the state with its date, and it overreaches otherwise. In either case add
> one line naming the displacement.
>
> STATEMENT: {distillate statement, without its own grounding anchor}
> ASSERTION: {prose of the assertion's Statement section}

### Synthesis assertion review prompt skeleton

> You are an adversarial reviewer. Below are the grounding distillate statements
> and an assertion that claims to be supported by them together. Your task is to
> refute the assertion. Judge only whether these statements together support this
> assertion; whether the assertion is true is out of scope. Answer with exactly
> one verdict: fully supports | partially supports | overreaches | contradicts
> | not in the text. Then give one sentence of justification, and where
> the verdict is not *fully supports*, name the part of the assertion that the
> statements do not carry. If any statement reports what its source says about
> itself, or shows its matter in one dated state, the assertion is fully supported
> only if it keeps the speaker or the state with its date, and it overreaches
> otherwise. In either case add one line naming the displacement.
>
> STATEMENTS:
> {numbered grounding distillate statements, without their own grounding anchors}
> ASSERTION: {prose of the assertion's Statement section}

## Write chapters

Write per chapter, in the working language and style sheet set in [[knowledge/specification]]. Every load-bearing sentence gets a footnote `Grounded in [[assertion]]`, and every own conclusion gets a footnote `Posit: <rationale>. Open evidence question: <question>`. Mirror the referenced assertions and the posit count in the frontmatter. Update the chapter register in [[knowledge/state]].

A chapter that reports the state of research across the sources of a topic is written with the same means and needs no type of its own. Enter through the topic map, and let the three parts fall on the mechanics that already carry them. What the sources agree on becomes sentences grounded in the assertions of the topic. What they disagree on becomes sentences grounded in both sides of a contested pair, which is why taking one side alone raises `W-CONTESTED`. The gap that the vault's own work closes carries no source and becomes a posit footnote with its open evidence question. The topic map's open questions are the register such a gap is read off. A synthesis chapter that later feeds another chapter stays an ordinary row in the chapter register.

### Optional chapter readback

Use this editorial pass on a draft before checking its final form. Read the paragraph without opening the footnotes. What does it allow a reader to conclude? For a definition, check which properties are required. For an empirical result, check the population and method. For a posit, inspect the rationale and open evidence question. Leave contested claims open for human verification.

#### Local revision of empirical results

In the following instruction, observations are the core statements in the distillates. For data, follow the anchor to its inputs and computation.

Edit locally. Start with the draft and preserve its correct evidence. Before changing a sentence, inventory the distinct facts it states. Compare each assertion with its underlying observations and the original source passage. Look for useful details left out even at extraction. Pay particular attention to what was counted, the exact categories included and excluded, how a comparison was constructed and what it cannot establish.

Repair gaps with the smallest supported changes. Keep each result with the condition that makes it interpretable. Preserve distinct limitations separately even when they point to the same conclusion. Replace generic commentary or repetition first. Never supply a detail merely because it seems plausible. Check the revised prose against the original draft fact by fact. Restore any consequential fact accidentally lost, verify its support and check the word limit.

#### After editing

If a useful detail appears only in the source, complete its support in the distillate and assertion before adding it to a grounded sentence. If that is outside the task, flag the gap for the editor. Recheck changed material under [[knowledge/operations#Check]]. Reading alone changes no status.

## Query

To answer a question from the vault, enter through the topic maps, follow assertions to their distillate statements and, where exactness matters, down to the source passage. Quote assertions by wikilink so the answer stays anchored. Questions the vault cannot answer are recorded as open questions in the topic's map.

## Check

Three instances check the vault. The architecture fixes their contracts, and the mechanism fulfilling each contract is an instantiation decision recorded in [[knowledge/specification]].

### Validation contract

- Validation judges the formal conformance of every file against [[knowledge/schema]].
- Its authority is to gate everything, so no other check runs on a file that fails validation. It sets no status by itself. It enforces the status discipline, and for a chapter, which machine review does not pair, its record is the one check the `validated` rung requires.
- It is deterministic, so the same input yields the same verdict, and it runs on every change.
- Its record is `checked.validation: <date>` on every file that passes. `tools/validate.py` reports and writes no file, so the agent sets the date after a clean run.
- Its reference mechanism is `uv run python tools/validate.py <vault root>`, with the finding codes listed in the table below. In every command of this document `<vault root>` is `.` for a stand-alone instance and the instance folder, such as `paper`, for an instance nested inside the template repository, run from the repository root. Data anchors are re-run by default, and the output of each computation is compared with its stated result after surrounding whitespace is trimmed. `--no-computations` switches the re-run off for a fast run. A computation script is executed only from `tools/analysis/`, because the validator executes whatever the vault names. `--min-coverage` sets the share of blocks below which a source counts as unexhausted. The default is half, and an instance that decides otherwise records its value in [[knowledge/specification]] and passes it in its harness rules.
- In chapter scope, `uv run python tools/validate.py <vault root> --chapter 40_output/<slug>` judges the formal conformance of one chapter and, transitively, the assertions, distillates and Markdown representations it grounds in, so that one chapter chain can be checked while other parts of the vault are still in progress. The scope walk follows only grounding anchors pointing one layer down, so a neighbouring branch of the vault stays out of the verdict. The vault-level warnings stay out too, because they are decidable only over the whole vault, and the run names them in its closing lines. In this mode any warning inside the scope fails the run alongside an error. The closing line reports `CHAPTER FORM-CLEAN` or `CHAPTER NOT CLEAN` together with the chapter's current `status`, because formal validation alone does not establish machine review or human verification.
- A run without errors is not by itself the success criterion. Every warning is printed, counted and to be acted on. A warning names either a check that found no subject or a defect the schema does not make an error, and both are the failure modes a silent green run hides. Over the whole vault a warning never changes the exit code, so that work in progress stays runnable. In chapter mode a warning fails the run, because a formal chapter check must leave no undeclared defect inside its chain.
- `W-UNANCHORED` works at paragraph level and does not prove that every sentence is supported. An output paragraph with a footnote still needs inspection for claims that exceed the cited assertion.

The finding codes of the reference mechanism are these.

| Code | Level | Fires when | Scope |
|---|---|---|---|
| `E-FRONTMATTER` | error | The frontmatter of a content file is missing, unterminated, not valid YAML or not a mapping, names an unknown type, lacks a required field of its type, sits outside the folder or source-type subfolder of its type, holds a `status`, `source-type` or `channel` value outside its vocabulary, records no strict ISO date (`YYYY-MM-DD`) in `created`, `updated` or a filled `metadata.accessed`, records no ISO 8601 date (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`) in a filled `metadata.date`, or gives a link field (`representation`, `data`, `superseded-by`, `contested-with`, `grounding`, `assertions`, `topics`) other than as quoted wikilinks. A document representation also fails without `source` or `converter`, a data representation without `data`, a representation whose `metadata` is not a mapping, and any representation of the source type `publication`. A publication distillate fails without `reference`, any other distillate without `representation`, a `superseded` distillate without a `superseded-by` link or superseding itself, and a document or data distillate fails when it carries `channel` at all, because that value belongs to its representation. A topic map fails when its file name is not `MOC-` followed by its `topic` value with spaces replaced by hyphens. | vault and chapter |
| `E-ANCHOR` | error | An anchor does not resolve, whether in the body or in the frontmatter link fields `representation`, `data`, `superseded-by`, `contested-with`, `grounding` and `assertions`. A link into `00_sources/` is never resolved, because originals are local only and absent on a clone. Only the `source` field of a Markdown representation may name one, and anywhere a layer rule applies such a link is `E-LAYER`. It also fires for a grounding entry without a statement ID and for a publication `reference` that no record in `references/` carries. | vault and chapter |
| `E-LAYER` | error | A link points outside the layer its position requires, checked after normalizing relative path segments so `..` cannot escape the layer. A `representation` link must point into `10_markdown/`, a `data` link into `10_markdown/data/`, a `superseded-by` link and every `grounding` entry into `20_distillates/`, and a `contested-with` link, a chapter's `assertions` entry and a `Grounded in` footnote target into `30_assertions/`. Every block anchor in a distillate's core statement, whatever its source type, must point into `10_markdown/`, and so must any link there into `00_sources/`. An original in `00_sources/` satisfies none of these, so outside the `source` field of a Markdown representation every link to one in these positions fires. | vault and chapter |
| `E-DUPLICATE` | error | A block ID in a representation or a statement ID in the core statements of a distillate occurs more than once in the file, multiple distillates have the same source identity, or bibliographic records repeat a CSL ID. | vault and chapter |
| `E-STATEMENT` | error | A distillate has no core statements, mints an ID outside its Core statements section, or has a core statement without statement ID; or an assertion lacks a non-empty Statement section. A document statement carries other than exactly one block anchor or anchors into a representation other than the distillate's own, a publication statement lacks a quotation block in the form `"<verbatim>" (<identifier>)`, or a data statement declares no computation. | vault and chapter |
| `E-QUOTE` | error | A publication distillate records no `checked.quote`. | vault and chapter |
| `E-COMPUTATION` | error | A declared computation names no script, passes arguments after the script, names a script path that does not resolve into `tools/analysis/`, or names a script that does not exist. While computations run, it also fires when the script fails, exceeds its timeout or prints a result that differs from the stated one. | vault and chapter |
| `E-TOPIC` | error | A distillate or an assertion names a topic in `topics` for which no topic map exists. | vault and chapter |
| `E-GROUNDING` | error | A document that owes grounding, an assertion, carries an empty `grounding`. | vault and chapter |
| `E-CONTESTED` | error | An assertion at status `contested` has no `contested-with` link, or a counterpart named there in `30_assertions/` does not exist, is not itself `contested` or does not link back. A counterpart outside that folder is `E-LAYER` alone. | vault and chapter |
| `E-FOOTNOTE` | error | A chapter footnote is used but never defined, defined more than once or defined but never used, starts with neither `Grounded in` nor `Posit:`, or is a `Grounded in` footnote that names no assertion or targets a document that is not an assertion. A definition is read together with its indented continuation lines, so a wrapped wikilink counts. | vault and chapter |
| `E-MIRROR` | error | The `assertions` field of a chapter differs from the set of assertions its `Grounded in` footnotes name, or `posits` differs from the number of posit footnotes. | vault and chapter |
| `E-ORPHAN` | error | An assertion is registered in no topic map. | vault and chapter |
| `E-STATUS` | error | A status lacks a check its rung requires, `checked` is present but not a map (an empty list, an empty string and a null included, while `checked: {}` is valid), or an entry of `checked` records no date in strict ISO form. | vault and chapter |
| `E-LADDER` | error | An assertion or a chapter stands higher on the status ladder than an anchor it rests on, against the rule that a status is the minimum of the states of its anchors. It also fires when a document above `grounded` names an anchor that is no loaded document, such as a dead link or an original in `00_sources/`, because then no minimum can be formed. | vault and chapter |
| `E-MANIFEST` | error | A `manifest.json` exists at the vault root and is not valid JSON, has no `files` list, holds an entry without a string `path` and a 64-digit hexadecimal `sha256`, lists a path that does not exist inside the vault, or lists a file whose SHA-256 differs from the recorded digest. The digest is taken over the bytes on disk and is also accepted over the same bytes with LF line ends, so a checkout that only converts line endings does not fire. | vault only |
| `E-SCOPE` | error | `--chapter` names no chapter document. | chapter only |
| `W-PLACEHOLDER` | warning | An unreplaced template placeholder in double braces remains in a content folder, in `knowledge/`, in `CLAUDE.md` or in `HOME.md`. | vault, and in chapter mode the files of the scope |
| `W-VERSION` | warning | A publication distillate records `checked.quote` without naming in `checked-against` the text version the check ran on. | vault and chapter |
| `W-STALE` | warning | The `updated` date of a document is later than an individual `checked` date. Each stale check is reported separately, so a fresh validation cannot hide an older machine review or human verification. A document without any check date does not fire. | vault and chapter |
| `W-DUPLICATE-GROUNDING` | warning | Two assertions carry the same grounding set, or the grounding set of one contains that of the other. | vault, and in chapter mode the assertions of the scope |
| `W-CONTESTED` | warning | A chapter grounds in a contested assertion without grounding in any of its counterparts. | vault and chapter |
| `W-ALIAS` | warning | The alias of a `Grounded in` footnote wikilink differs from the H1 title of the assertion it points to. | vault and chapter |
| `W-UNANCHORED` | warning | A paragraph of a chapter carries no footnote marker. Footnote definitions and heading lines are left out, and a heading line ends the paragraph before it, so prose that follows a heading without a blank line is judged on its own. | vault and chapter |
| `W-COVERAGE` | warning | A document representation that has a distillate carries a smaller share of anchored blocks than `--min-coverage` sets. A representation has a distillate when some distillate names it in its `representation` link, the same reading the inventory uses, so a distillate that anchors none of its blocks fires at coverage zero. `--min-coverage` accepts a share between 0 and 1. | vault only |
| `W-EMPTY` | warning | The production chain from `10_markdown` to `40_output` holds no document apart from topic maps, so no content check had a subject. | vault only |
| `W-NO-OUTPUT` | warning | The vault holds no chapter document. | vault only |
| `W-MANIFEST` | warning | A `manifest.json` exists, but a Markdown representation under `10_markdown/` or a referenced data file under `10_markdown/data/` is not listed in it, so the digest check does not reach that file. | vault only |

Bibliographic imports also fall under `E-FRONTMATTER` when their JSON, encoding or record identity is malformed. Bibliographic duplicate-ID and import-shape checks apply to whole-vault validation. Chapter validation checks whether the references its distillates use resolve, while unrelated imports stay outside that chapter's scope. Distillate source-identity checks use the selected scope.

### Machine review contract

- Machine review judges per pair whether a source location actually supports the statement built on it, with the fixed verdict vocabulary *fully supports*, *partially supports*, *overreaches*, *contradicts* and *not in the text*. Only *fully supports* passes.
- Its authority is to lift a distillate or an assertion to `validated` together with validation, never higher.
- Anti-anchoring is a mandatory condition. The reviewer sees only the source location and the statement, and the producing agent's reasoning stays hidden. A reviewer from a different model family is recommended as a precaution against shared error patterns. Family choice alone does not establish independence, and the review record names the mechanism actually used.
- Its record is `checked.machine-review: <date>`. Verdicts below *fully supports* trigger rework and are noted in the journal when they reveal a systematic pattern.
- Its reference mechanism is `uv run python tools/review.py` with the subcommands `stats`, `emit`, `judge` and `run`. `stats` counts the pairs, `emit` writes one prompt per pair as a JSONL batch, and `judge` reads the verdicts back and, with `--apply`, books `checked.machine-review` on every document whose pairs all came back *fully supports*. Booking runs the validator with its computations first and books nothing on a document with validation errors. `run` judges each pair through the local `claude -p` command line and takes `--apply` as well, while `emit` and `judge` are the path for a separately instructed reviewer. Every subcommand narrows its selection with `--scope` (all, source or assertion pairs) and `--path` (a document path prefix), and `judge` and `run` accept `--date` to override the recorded review date.
- Reference prompt skeleton:

  > You are an adversarial reviewer. Below are a source passage and a statement
  > that claims to be supported by it. Your task is to refute the statement.
  > Judge only whether this passage supports this statement. Answer with exactly
  > one verdict: fully supports | partially supports | overreaches | contradicts
  > | not in the text. Then give one sentence of justification. If the passage
  > speaks about its own source, or shows its matter in one dated state, the
  > statement is fully supported only if it keeps the speaker or the state with
  > its date, and it overreaches otherwise. In either case add one line naming
  > the displacement.
  >
  > PASSAGE: {source location, with its heading path}
  > STATEMENT: {statement}

- In pair cutting, a source pair consists of the anchored location (for documents the block plus its heading path, for publications the quotation, for data the representation's schema description, the analysis script source and the stated result) and the bare statement, in which a wikilink reads as its alias or its slug and the statement's own anchor link is dropped. Nothing else enters the pair.
- An assertion pair includes the full prose of its `## Statement` section. The title is a fallback for an assertion without that section. A correct title cannot substitute for checking additional claims in its statement. A single-source assertion is paired against its one grounding statement; a multi-source synthesis assertion is paired jointly against all its grounding statements together (`<-synthesis`), so complementary sources can support a combined assertion without forcing every single anchor to entail the whole statement on its own.
- Each emitted pair carries `prompt_hash`, the SHA-256 digest of the exact UTF-8 prompt. A returned JSONL record must carry its unchanged `id` and `prompt_hash` together with `verdict` or `response`. Only a clear first-line verdict from the fixed vocabulary is accepted. A defective record, meaning a missing or malformed digest, a duplicate identifier, a conflicting response, an unparseable verdict or an unknown pair, fails the whole batch, and nothing is booked until the batch is clean. A verdict whose prompt has changed since export leaves its document unbooked. Re-export and review changed pairs. An empty selection fails visibly.
- `judge --apply` records a machine-review date only. It never sets the document's status or records validation on behalf of the operator. Validation dates are recorded after actual clean runs, and each status transition follows the audit trail in [[knowledge/schema]]. Batch judgement records may additionally retain the reviewer mechanism, actual model where known, timestamp and rationale, and the returned batch is kept under `checks/` as JSONL in one file per review run named by its date. These fields stay outside the adversarial prompt.
- Where the pair shows a displaced subject in the sense of [[knowledge/index]] § Terminology, the reviewer adds one line naming the displacement. The verdict stays *fully supports* when the statement reports a self-report as the source's own claim or names a state report with its date, and it is *overreaches* when the statement asserts the matter itself. The rule for the assertion in each case is in [[knowledge/schema]] § Assertion.
- The content binding implements a version-specific review record. It follows the distinction between fixed entities and revisions in [W3C PROV-DM](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-Revision). Reviewing the complete statement addresses the distinction the ALCE benchmark (Automatic LLMs' Citation Evaluation) draws between citation recall, whether the cited passages support every claim in a statement, and citation precision, whether individual citations are relevant. [ALCE](https://aclanthology.org/2023.emnlp-main.398/) motivates this distinction, but does not establish the accuracy of this tool's judgements. Neither source prescribes the particular hash or batch format used here.

### Verification contract

- Verification judges by human expert judgment whether a grounding relation holds as evidence. The authority is the verification role named in [[knowledge/specification]].
- It alone lifts to `verified`, and it alone resolves a contested pair, by recording in the journal which side holds. Machine checks prepare it and never replace it.
- It proceeds passage by passage on the prepared pairs and may sample where the machine review pass rate justifies it, with the sampling rule noted in the journal.
- Its record is `checked.verification: <date>`, set by or on behalf of the verifying role.
