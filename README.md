# Grounded Vault

Grounded Vault is a [Promptotyping](https://dhcraft.org/Promptotyping/) template for writing with traceable evidence. Follow a chapter footnote to an assertion, the core statements behind it and the original passage, dataset or computation. An author’s interpretation has its own rationale and open evidence question.

## Where to start

| Goal | Entry point |
|---|---|
| Inspect one claim | Follow the [worked example](examples/prov-entity/README.md) through all five layers. |
| Create a vault | Use [Setup](SETUP.md) at the repository root. The root is the reusable template. |
| Review a draft | Try the [optional chapter readback](knowledge/operations.md#optional-chapter-readback) or open the [local reading desk](#local-reading-desk). |
| Maintain an instance | Check the [change history](CHANGELOG.md) for migration instructions and the [decision record](docs/decisions.md) for reasons. |
| Study the method | Read the [concept](docs/concept.md) or inspect the separate [internal manuscript instance](paper/README.md). |

## Why

A citation can point to the right passage while the sentence drops a decisive qualification. Grounded Vault makes the intermediate steps available for inspection. A reviewer can locate the first change in meaning, check the evidence and decide whether the text needs revision.

## Quickstart

```
uv sync --locked
uv run ruff check . && uv run ruff format --check .
uv run python tools/validate.py .
uv run python tools/validate.py paper
uv run python tools/validate.py examples/prov-entity --chapter 40_output/01-entity-definition
uv run python -m pytest tests
```

These commands check the reference repository before instantiation. The root check covers the empty template. The chapter check covers one output of the public example. To include its source manifest and vault-wide coverage, run `uv run python tools/validate.py examples/prov-entity`.

The empty template deliberately reports placeholder, empty-chain and missing-output warnings. The [public worked example](examples/prov-entity/README.md) follows a selected W3C PROV-DM excerpt through every content layer and gives the commands for source inventory, chapter validation and independent machine review. Its source is present locally and retains the W3C document terms. The synthetic fixtures in `tests/fixtures/` test the schema with fictional material.

## Local reading desk

The German-language desk opens the methods paper at footnote 24 and the PROV-DM example at its definition. Select a sentence, inspect the evidence and record a reasoned judgement. A proposed revision receives a separate judgement. The repository files and their verification status remain unchanged.

Run `uv run python tools/desk.py` and open [the local desk](http://127.0.0.1:18746/). For a self-contained snapshot, run `uv run python tools/desk_copy.py PATH` with an unused HTML file path outside the repository. The copy embeds the selected texts and evidence as they stand at build time.

The practice view records the first response to each constructed case and compares its category with a proposed reference judgement. The comparison leaves the reasoning for human assessment. It provides no measure of model accuracy. Browser storage is local to the origin or file and may be cleared or unavailable. Export the JSON to preserve the evidence, answers and revisions. Exports can contain private notes.

## Layers

Each row names the folder to inspect when a claim needs checking. The [schema](knowledge/schema.md#layer-model) defines the permitted links. The [source types](knowledge/schema.md#source-types) determine which representation is available.

| Folder | Contents | Question |
|---|---|---|
| `40_output/` | Chapters with footnotes | What can a reader conclude from the paragraph? |
| `30_assertions/` | Assertions and topic maps | Which core statements support the claim or conflict with it? |
| `20_distillates/` | One distillate per source, grouped by source type | Which conditions and exceptions survived extraction? |
| `10_markdown/` | Anchored documents, data and schema descriptions | Where can I inspect the passage or repeat the calculation? |
| `00_sources/` | Originals retained under the [acquisition rules](knowledge/operations.md#acquire) | Which version was used? |

For a publication, the bibliographic record in `references/` stands for the external original. A source manifest, when present, records digests for checking local files.

## Repository layout

- [Project knowledge](knowledge/index.md) separates shared definitions, schema and operations from each instance’s specification, current state and journal. The glossary holds project terms.
- `tools/` contains the validator, inventory, machine review and reading desk. Data analyses run from `tools/analysis/` in instances that use them. After editing shared knowledge in the template, use `tools/sync_instances.py` to refresh the nested copies.
- `tests/` includes conforming and deliberately broken fixtures. The [CI workflow](.github/workflows/checks.yml) runs the Quickstart checks and tests, including the comparison of shared knowledge across instances.
- `docs/` contains the public method page and background material for the template. An instance may omit it. The exchangeable harness skills live in `.claude/`.

## Checking

The vault distinguishes three kinds of checks. Validation (`tools/validate.py`) judges resolvability and form, machine review by a language model judges whether a source location supports the statement built on it, and human verification alone establishes evidence. A status is only ever set by a check that actually ran, and a document never stands higher than the anchors it rests on. See the [terminology](knowledge/index.md#terminology) and the [check procedures](knowledge/operations.md#check) for finding codes, chapter scope and status changes.

The Promptotyping manuscript divides checking into the same three positions under other names. What this repository calls validation, the check by a script, the manuscript calls verification, and the judgement of a person, here verification, is its scholarly validation. Machine review stands in the place of its agentic review, in a narrower form, because the reviewing LLM judges only the pair it is given.

## Dual readability

Humans read the vault in Obsidian, following wikilinks from an output footnote down to the supporting passage. Agents enter through `CLAUDE.md`, an imperative action layer that routes every task onto the declarative rule documents in `knowledge/`. The Markdown stays portable, and beyond wikilinks and block references no plugin-specific syntax is used.

## Getting started

1. Create a repository from this template.
2. Follow `SETUP.md` to set the project parameters (purpose, controlled topic set, active source types, output genre, language, verification role, check mechanisms, harness rules), or hand its first-session prompt to an agent.
3. Run `uv run python tools/validate.py .` on every change, and `uv run python -m pytest tests` when you touch the tools. How errors and warnings count is set out in `knowledge/operations.md` § Check.

## Licence

Code in `tools/`, `tests/` and executable examples is licensed under [MIT](LICENSE-MIT). Authored documentation and teaching material are licensed under [CC BY 4.0](LICENSE). Third-party research data retains its own terms, and rights remain with its respective holders.
