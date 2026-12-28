# Changelog

What changed in the template, for anyone running an instance built from it.

An entry is written when a change makes an existing instance do something or lets it do something new. Everything else stays in the git history, which is the complete record. Each entry names the date, what changed, and whether a running instance has to act. Versions are dates, because instances follow the template by commit rather than by release. The reasons behind template decisions are in [docs/decisions.md](docs/decisions.md).

## 2026-12-28

### Optional chapter readback (no migration)

The [chapter procedure](knowledge/operations.md#optional-chapter-readback) now offers a final comparison between what a reader can infer from the prose and what the source permits. Existing instances can adopt the passage without changing files in the content layers. The [example](examples/prov-entity/README.md#read-the-chapter-against-its-source) illustrates a scope error that can survive a valid link. The schema, review prompts, validation codes and status ladder are unchanged.

## 2026-12-26

### Joint synthesis pairs, full data-pair context, honest chapter verdict and stricter schema checks (act where affected)

`tools/review.py` now cuts one joint synthesis pair (`<-synthesis`) containing all grounding statements together for multi-source assertions (single-source assertions keep their exact pair ID and `prompt_hash`), and includes the data schema description and analysis script source beside the stated result in `data` source pairs. Multi-source assertions and `data` distillates therefore produce new `prompt_hash` values and need a fresh review before booking. `tools/validate.py --chapter` now prints `CHAPTER FORM-CLEAN` or `CHAPTER NOT CLEAN` together with the chapter's current `status` instead of `CHAPTER READY`, so formal validation of a `grounded` chapter never suggests acceptance readiness. `tools/validate.py` also enforces typed subfolders (`10_markdown/documents/`, `10_markdown/data/`, `20_distillates/<source-type>s/`), requires `superseded-by` on `status: superseded` distillates (and rejects self-supersession), requires a non-empty `## Statement` section on assertions, and warns (`W-MANIFEST`) when a referenced data file under `10_markdown/data/` is missing from `manifest.json`.

### Strict date checks, optional `metadata.accessed`, footnote and anti-anchoring fixes (act if dates are non-ISO)

`knowledge/schema.md` adds the optional field `metadata.accessed` (`YYYY-MM-DD`) for sources whose date comes only from provenance or access, leaving `metadata.date` for the source's own ISO 8601 date (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`). `tools/validate.py` now checks `created`, `updated` and filled `metadata.date` / `metadata.accessed` fields as `E-FRONTMATTER`, rejects duplicate footnote definitions as `E-FOOTNOTE`, accepts hyphens and underscores in footnote labels, stops dropping indented body lines after a footnote definition, ignores `#` lines inside fenced code blocks, and normalizes link targets so `..` segments cannot escape a layer or the vault root. `tools/review.py run` now executes `claude -p` in an empty temporary directory to preserve anti-anchoring, keeps reporting deviations from judged pairs when another pair errors, reads UTF-8 BOM verdict files and handles inline `checked` maps. `tests/test_instances.py` no longer depends on template placeholders or `examples/prov-entity/`, so instantiated vaults pass the suite without editing that test. `knowledge/index.md` and `docs/concept.md` now carry the explicit mapping to the Promptotyping check terms while keeping the template's own terms aligned with its YAML keys.

## 2026-12-09

### Extraction keeps speaker, date, counted set and the subject's name

The extraction prompt skeleton in `knowledge/operations.md` now tells the producer what the review prompts already demanded: a statement keeps the speaker, the date or state and the set a count runs over, and names its subject as the passage or its heading path names it. Assertion building names the subject in the words of the grounding statements and sends a missing name back to the distillate. A running instance has nothing to rework, and its next extractions follow the new skeleton once the invariant documents are updated. The specification and state templates note how a vault with several outputs lists them.

## 2026-11-04

### The project page generator is removed (act where an instance runs it)

`tools/build_docs.py` and its test are gone, and `docs/index.html` is now a hand-written method page addressed to the template. An instance that regenerated its own page should delete the step from its action layer `CLAUDE.md` and remove `build_docs` from `known-first-party` in `pyproject.toml`. An instance that never used it has nothing to do.

## 2026-10-04

### Anchors into originals no longer pass as grounding (act)

An anchor into `00_sources/` was exempt from resolution on every layer, and the status floor skipped a target it could not read, so an assertion whose only grounding named a file in `00_sources/` could stand at `validated` without a finding. Only the `source` field of a Markdown representation may now name an original, and any other link into `00_sources/` is `E-LAYER`. A document above `grounded` whose anchor is not a loaded document is `E-LADDER`. Every link field is layer-checked against its folder, `representation` and `data` into `10_markdown/`, `superseded-by` and `grounding` into `20_distillates/`, `contested-with` and `assertions` into `30_assertions/`. A `checked` value that is an empty list, an empty string or null is `E-STATUS`. A topic map must be named `MOC-` plus its `topic` with spaces replaced by hyphens, and a document or data distillate carrying `channel` is refused. Run `uv run python tools/validate.py .` after updating the tools and fix what it reports.

### Coverage asks whether a distillate exists

`W-COVERAGE` fires for a document representation that a distillate names in `representation`, so a distillate that anchors none of its blocks now warns instead of staying silent. `--min-coverage` must lie between 0 and 1. `W-UNANCHORED` judges prose that follows a heading without a blank line, and a `Grounded in` footnote may wrap onto indented continuation lines.

### Review prompts keep link text (act where a statement carries a wikilink)

The reviewer saw statements with their wikilinks cut out, alias text included. A wikilink now reads as its alias or its slug, inline code stays verbatim, and the statement's own anchor link is dropped. Pairs whose statement carried a wikilink produce a new `prompt_hash`, so their recorded judgements no longer bind and the pairs need a fresh review before booking. A defective record fails the whole batch, as the code always did and the contract now says.

### Nested instances copy the invariant documents, and the concept paper stops restating rules

The worked example and the internal manuscript carry their own copies of `knowledge/index.md`, `schema.md` and `operations.md`, held equal to the root by `tests/test_instances.py`. The example gains an action layer `CLAUDE.md`. `docs/concept.md` keeps motivation, rationale and lineage and points to `knowledge/` for every rule. `tools/migrate.py` and its test are removed. Template decisions and their reasons are recorded in `docs/decisions.md`. `tools/sync_instances.py` refreshes the copies when the test reports drift. The invariant documents write `<vault root>` where a command names the vault, which is `.` for a stand-alone instance.

### Terminology and procedures filled in

`knowledge/index.md` § Terminology gains anchor-relevant paragraph, source identity, load-bearing sentence, posit candidate, pair and processing status, separates the two senses of instance, and defines source, source type and Markdown representation so that publications and data fit them. `knowledge/operations.md` gains § Supersede for a revised source, names assertion building as the only step that sets `contested` and verification as the one that resolves it, and moves the harness-specific note on `claude -p` into the harness block of `CLAUDE.md`. The three Claude Code skills route into operations and restate no steps. The journal's entry format uses `<date>` and its instantiation sentence names the template, so an instance no longer freezes a date into the format or attaches its own URL to the template. All documented commands take the form `uv run python …`, and the README Quickstart is the command set the CI workflow runs. Instances may carry the wording into their own `knowledge/`.

## 2026-10-03

### Reviews are bound to their exact input

Exported pairs carry `prompt_hash`. Imported judgements must echo that SHA-256 digest together with the pair ID. Old unbound verdict files must be reviewed again before booking. Duplicate, unknown, conflicting or stale verdicts fail, and an empty selection no longer reports success. Assertion review includes the full `## Statement` prose, so instances must re-review any assertions whose text previously exceeded their titles.

### Each check has its own freshness

`W-STALE` compares the content date to every recorded check date individually. A new validation no longer conceals an old machine review or human verification. Revisit the particular stale check rather than copying the validation date into it. The dates do not detect all same-day edits, and the prompt hash provides content binding when new judgements are booked.

### A public example and locked environment

`examples/prov-entity/` contains a selected public W3C source excerpt and the complete chain to a short output paragraph. Its manifest pins the retained source and representation. The command-level regression suite exercises review export and import in a temporary copy and labels simulated verdicts explicitly. `uv.lock` fixes the dependency resolution, and `uv sync --locked` with `uv run` is the documented and continuous-checking path. A Codex action-layer entrypoint routes into the maintained `CLAUDE.md` rules. Local agent instructions and generated check artefacts are ignored.

### Code and text have separate licenses

Code in `tools/`, `tests/` and executable examples is provided under MIT. Authored text remains CC BY 4.0. Third-party sources retain their own recorded terms, and earlier CC BY grants remain available for previously published versions.

## 2026-09-27

### The validator enforces schema rules it let pass

An instance that validated clean may now report errors, and each one names a file that departed from `knowledge/schema.md` before. Link fields (`representation`, `data`, `superseded-by`, `contested-with`, `grounding`, `assertions`, `topics`) must hold quoted wikilinks, and a single string counts as one link instead of being read character by character. A document representation needs `source` and `converter`, a data representation needs a `data` link that resolves, `metadata` must be a map, and a representation with source type `publication` is refused. Each core statement of a document distillate carries exactly one block anchor, into the distillate's own representation. Both sides of a contested pair stand at `contested`. A chapter footnote that grounds in anything but an assertion is `E-FOOTNOTE`. Entries of `checked` are strict ISO dates. A computation script takes no arguments, must resolve into `tools/analysis/` after its path is resolved, runs in UTF-8 mode, and a timeout is `E-COMPUTATION`. Frontmatter that is empty, opened by a byte order mark or not a mapping no longer crashes the run or hides the file. Act by running `python tools/validate.py .` after updating the tools and fixing what it reports.

### Every finding code is documented

`knowledge/operations.md` § Check now holds a table of every code the validator emits, with its level and scope, and a test keeps table and validator in step. It also states that validation writes no file, so the agent records `checked.validation` after a clean run, and it names `tools/review.py` as the reference mechanism of machine review. Instances may carry the table into their own `knowledge/operations.md`.

### Review and migration keep the audit trail

`python tools/review.py judge --apply` records no `checked.machine-review` on a document that fails validation, and its JSONL records name the reviewed text `statement` instead of `claim`. A reviewer script that reads the `claim` key has to be updated. `tools/migrate.py` maps every legacy status to `grounded`, because a legacy status carries no dated check. The inventory and review tools report files whose frontmatter does not parse instead of dropping them, and the inventory keeps the line endings of `knowledge/state.md`.

### A chapter reaches validated without a machine review of its own

Machine review pairs the assertions a chapter cites and not its sentences, so no procedure could ever record `checked.machine-review` on a chapter, and the `validated` rung stayed out of reach. A chapter now reaches `validated` with `checked.validation`, and the minimum rule keeps it at `grounded` until every assertion it cites stands at `validated`. `verified` still requires `checked.verification`. Instances need not act, and a chapter that already carries a machine-review date keeps it without harm.

### Machine review names a displaced subject

Both review prompt skeletons in `knowledge/operations.md` and the prompts of `tools/review.py` now carry the self-report and state report rule the machine review contract already stated, and § Build assertions gains it as step 5. `knowledge/schema.md` calls the relation machine review tests the support relation. An instance with its own reviewer prompts adds the clause to them.

### Publications record their acquisition channel

A publication has no Markdown representation, so its channel had nowhere to go and the inventory printed `import` for every publication. A publication distillate may now carry `channel` with `import` or `deep-research`, the inventory reads it from there and prints `—` where it is missing, and validation refuses any other value. Running `python tools/inventory.py . --write` updates the inventory, and instances that know the channel of a publication record it on its distillate.

### Terminology and skeletons

`knowledge/index.md` § Terminology widens grounding to the anchor relation of every statement one layer down and adds acquisition channel, anti-anchoring, coverage, displaced subject and fidelity check. A topic map registers assertions, and synthesis reads every distillate whose `topics` names the topic. The definition of knowledge document no longer claims that its content was checked, which a distillate at `grounded` contradicted. Rationale that `knowledge/schema.md` carried about the anchor oracle and the kind of a posit moved into `docs/concept.md`, and the status discipline in `knowledge/operations.md` is now stated once, in the Terminology and the schema's audit trail. The journal entry heading becomes `## <date>, <subject>`, and the Support and topic map skeletons separate link and orientation by a comma. Existing entries stay as they are written. Instances may carry the wording into their own `knowledge/`.

### Instantiation removes the template's own material

`SETUP.md` now tells a new instance to delete `paper/` with its routing row and continuous-checking step, to delete `CHANGELOG.md`, and to rewrite or delete `README.md`, `CITATION.cff` and `codemeta.json`. Running instances need not act.

## 2026-09-26

### Terminology consolidated in one place

`knowledge/index.md` § Terminology is now the only document that defines a term, and it defines the distillate as the source-bound knowledge document of one source, the assertion as source-supported, and knowledge document as the genus of distillate and project knowledge document. `knowledge/schema.md`, `README.md` and `SETUP.md` point there, and procedures such as the vertical first production cycle and the commit rule for originals moved into `knowledge/operations.md`. No rule, skeleton or check changed, and instances may carry the wording into their own `knowledge/index.md` and `knowledge/schema.md`.

## 2026-09-05

### Coverage faces the other way (act)

The source inventory gains a Coverage column, the blocks distillates anchor against the blocks a document representation carries, generated by `tools/inventory.py`. The validator raises `W-COVERAGE` where a distilled source falls below the share set with `--min-coverage`, half by default. Running instances add the column to the header row of the inventory in `knowledge/state.md` and regenerate it with `python tools/inventory.py . --write`. Every coverage warning is then a finding, answered by extending the distillate or by a journal entry on why the rest of the source is out of scope.

### Quotation checks name their text version (act)

A publication distillate carries `checked-against` beside `checked.quote`, naming the text version the quotation check ran on. The validator raises `W-VERSION` while it is missing. Running instances fill the field from their intake records. The value cannot be reconstructed from the vault, which is why it has to be written down.

### The quotation form is enforced

The quotation block of a publication statement opens with the verbatim text in quotation marks and closes with the identifier in parentheses, read as one block over its lines. Before, a line with any quotation mark and any parenthesis passed.

### Computation scripts run only from `tools/analysis/`

A data anchor naming a script elsewhere is refused as `E-COMPUTATION` before the validator would execute it.

### The no-op flag `--run-computations` is gone (act where used)

Computations have run by default since the flag became a no-op. An instance whose harness rules or workflows still pass it drops the flag. The continuous integration workflow now also lints `tools/` and `tests/` with ruff, whose configuration `pyproject.toml` already carried.

## 2026-08-10

### Self-report is a named case (act)

A source that speaks about itself, about its own priority, reach or achievement, covers the claim and never the matter the claim is about. `knowledge/schema.md` states the rule at the assertion type, `knowledge/operations.md` adds the verdict rule to the machine-review contract, and the `build-assertions` skill carries it as a step. Running instances should walk their assertions for statements taken from self-descriptive sources, since neither validation nor review flags this case on its own.

### Self-report widens to the displaced subject (act)

The entry above named one case of a wider defect, in which a passage supports the statement while its subject is not the matter the assertion is about. The second case is the state report, where a source shows the matter in one state at one time, such as a restored object, a dated inventory or a plan. `knowledge/schema.md` now states both at the assertion type, `knowledge/operations.md` gives both a verdict rule in the machine-review contract, and the `build-assertions` skill checks for both. Running instances should walk their assertions for statements taken from a dated state, since neither validation nor review flags this case on its own. An instance that pins a source by commit or by revision is the clearest occurrence, because there the state is recorded and the statement usually is not.

### Open questions hold questions and no findings (act)

A finding that could carry an assertion belongs in the core statements with its own anchor and ID. The section keeps minting no IDs, which is what makes it the one place where unanchored material may rest.

### The first production cycle runs vertically

`SETUP.md` now says that the smallest full pass is finished before a second source is touched, and why the horizontal order produces nothing checkable until the last layer.

### Two explanatory passages

`knowledge/schema.md` states the oracle the chain fastens onto, and it separates posit from assertion by kind rather than by ripeness. No rule changed.
