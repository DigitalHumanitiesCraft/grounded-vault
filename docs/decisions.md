# Template decisions

Decisions about the template itself, with their reasons, newest entry last. The changelog tells an instance what changed and whether it has to act, and the journal of each instance records that instance's own decisions. Neither has room for why the template is shaped as it is, which is what this document holds. An entry records a decision, the alternative it rejected and the reason, in a few sentences.

## 2026-10-03, public example and content-bound review

The public example under `examples/prov-entity/` preserves a selected original excerpt and follows its anchor chain through a reviewed statement to output, so that the complete chain can be inspected without private material. Review judgements are bound to the exact prompt by a digest, the full prose of an assertion's Statement section is paired, ambiguous imports fail, and each check keeps its own freshness, because a validation date must not hide an older review. Template code is MIT and authored text CC BY 4.0, following the author's standing publication instruction.

## 2026-10-04, nested instances copy the invariant documents

The two instances inside this repository, the worked example and the internal manuscript, carry their own copies of index, schema and operations, and `tests/test_instances.py` holds every copy equal to the root apart from the frontmatter values an instantiation fills. The alternative, referencing the root documents from the instance, was in use for the manuscript. It avoided a second copy but left the instance's wikilinks resolving to template documents that still carry placeholders, and it left the root unable to describe an instance with three knowledge documents while calling six invariant. Every external instance is a copy anyway, so the nested ones now behave like them, and the test replaces the discipline a copy otherwise lacks.

## 2026-10-04, the concept paper argues and the knowledge documents rule

`docs/concept.md` carried a second terminology and restated the layer table, the source type rules and the status progression in its own words, and six of those restatements had drifted from `knowledge/`. The paper now holds the problem, the idea, the reasons behind the vocabulary and the architecture, and the lineage, and it points to the knowledge documents for every rule. The alternative, keeping it as a self-contained essay with a precedence note, was rejected because two statements of one rule do not stay equal without a check, and no check can compare prose written in two registers.

## 2026-10-04, template decisions get a document of their own

The root journal is the empty journal an instance starts from, and the changelog is written for instances. Template decisions with their reasons had no place and ended up in the root journal, which every instance inherited. By the split rule the knowledge documents state for themselves, divergent readers and update rhythms justify a document, so this one exists under `docs/`, which an instance may delete.

## 2026-10-04, a self-report anchor gives way to an independent source (revisable)

Where a source speaks about itself, an assertion either carries the speaker along or rests on an independent source. The rule now says that in the second case the self-report anchor is dropped from the grounding. Machine review judges per pair and marks a self-report pair as overreaching whenever the assertion asserts the matter itself, so an assertion that kept both anchors could never reach `validated`. The alternative is a marked secondary anchor that review skips. That would be a new mechanism and would let an unsupported anchor stand in the grounding, so it was not taken, and the choice stays open to revision if the manuscript work shows that the self-report should remain visible as support.

## 2026-10-04, assertion building sets contested and verification resolves it (revisable)

The status `contested` had a definition and a validator rule but no procedure that sets or resolves it. Assertion building is now the only step that sets it, a machine review verdict of *contradicts* sends the pair back to that step, and human verification alone resolves a contested pair by recording in the journal which side holds. The reasons are that the review contract limits machine review to lifting a document to `validated`, and that a contradiction between sources is an evidence question, which the architecture reserves for verification. The alternative, leaving contested pairs standing permanently as information, remains possible by never resolving them, so the rule constrains who may resolve rather than whether.

## 2026-10-04, the migration tool is removed

`tools/migrate.py` carried the folder mappings of two external vaults built before the template chain. Both migrations have run, no control document routed to the tool, and git history keeps it. A template that ships mappings for vaults its users have never seen is heavier than it needs to be.

## 2026-10-04, the source manifest, the notice and the review records become schema

The worked example introduced `manifest.json`, `NOTICE` and `checks/` without the schema knowing them. The manifest makes the hard rule that a Markdown representation is never edited after ingest checkable, which no tool did before, and a hard rule without a check contradicts the principle that status follows from checks that ran. The returned review batches had a contract that allowed them to retain reviewer and date but no place to live. All three are now optional parts of the schema, the manifest with its own finding codes.

## 2026-10-04, four terminology entries carry rules (revisable)

Filling the gaps in the terminology meant deciding four things no document had settled. An anchor-relevant paragraph is one that carries a statement a distillate could reproduce, so headings, captions, table cells, navigation text and boilerplate receive no block ID, because stamping them lowers coverage without adding anything checkable. A load-bearing sentence is one whose claim the chapter would lose if it were struck, which leaves connecting and summarizing sentences free of footnotes. A posit candidate is noted under the open questions of its topic map, the one register the chain already keeps for what the sources leave open. Where verification samples, only the sampled relations are evidence, and `verified` on the document records that the sampling rule in the journal was applied. Each of these could be drawn differently, and an instance that finds one of them wrong should say so in its journal so that the template can follow.

## 2026-10-04, the manifest digest tolerates line-end conversion

The digest of a text file is defined over its content with CRLF folded to LF, and validation also accepts the digest of the raw bytes. Git on Windows converts the line ends of every text file at checkout, so a digest over raw bytes would fail on one platform or the other while the content is unchanged. The cost is that an edit consisting solely of line-end changes passes the check. It changes no block and no anchor, so the rule the manifest protects is not touched by it.

## 2026-10-04, copies are refreshed by a tool

`tools/sync_instances.py` rewrites the knowledge copies of the nested instances from the root and keeps the values the instance filled. The test alone would have left the fix as a manual copy, which is the kind of step that gets done inconsistently. The tool and the test together are the whole discipline the copy model needs.

## 2026-11-04, a hand-written method page replaces the generated project page

`docs/index.html` was generated by `tools/build_docs.py` from the README, the concept paper and three knowledge documents, so the public page was a long rendering of the rule documents that readers without prior knowledge did not get through, and it served `knowledge/` content as a page. It is replaced by a hand-written bilingual method page with one playable example, following the Second Brain method page, and the generator with its test is removed. The rule documents stay the single source and are linked on GitHub. The alternative, keeping the generator for a separate reference page, was rejected because it would have kept `knowledge/` material served as a page and a second rendering of the rules to maintain. The page's design and its reader tests are in `docs/site-design.md`.

## 2026-11-10, the method page follows the shared structure of the DHCraft method sites

The owner fixed one page structure for the method sites of Promptotyping, Second Brain Vault, Grounded Vault and Research Mission Control, and after reviewing the first two sites set the Promptotyping start page as the reference for layout and look (`brand-assets/web/design.md`). The page is rebuilt on the shared DHCraft files, copied into `docs/assets/dhcraft/`, with a standalone SVG of the provenance chain directly under the abstract, prose definitions of its terms, reuse with a download block, a worked example, and limits with licence and citation. The playable trace on an invented city archive, which needed JavaScript to show anything, is removed together with its text module. Its example lived only on the page, while the committed PROV-DM example can be checked from the repository, so the example moves there. The alternative, keeping the trace beside the new structure, was rejected because the structure asks for one figure and one example. The decision record and this design document are no longer served on Pages, because they are working material for the repository.

## 2026-12-26, template prose keeps its own check names beside the Promptotyping mapping

The Promptotyping manuscript uses `verification`, `agentic review` and `scholarly validation` for the same three checking positions that Grounded Vault names `validation`, `machine review` and `verification`. Rewriting the template prose to the Promptotyping terms while retaining the schema keys (`checked.validation`, `checked.verification`, `status: verified`) would invert `validation` and `verification` inside the same sentence and create confusion for both humans and agents. The template therefore keeps its own names throughout `knowledge/` and `docs/concept.md` and states the exact mapping to the Promptotyping terms explicitly in `knowledge/index.md`, `docs/concept.md`, `README.md` and `docs/index.html`.

## 2026-12-26, provenance access date and strict frontmatter date checks

Sources without a date of their own, such as undated web pages or local snapshots, previously had no schema field to separate source dating from the date the source was accessed or received. `metadata.accessed` is added as an optional strict ISO date (`YYYY-MM-DD`) on Markdown representations, leaving `metadata.date` strictly for the source's own date at ISO 8601 precision (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`). `tools/validate.py` now checks `created`, `updated`, `metadata.accessed` and `metadata.date`, because an unvalidated `updated` field silently disabled `W-STALE`.

## 2026-12-26, joint synthesis pairs, full data-pair context and honest chapter output

An independent curation review surfaced three structural defects in the checking contracts. First, pairing each grounding anchor of a multi-source assertion alone against the full `## Statement` prose prevented genuine multi-source synthesis from ever passing an honest adversarial reviewer. `tools/review.py` now keeps the single-anchor pair unchanged for one-source assertions and cuts one joint synthesis pair (`<-synthesis`) holding all grounding statements together for multi-source assertions, aligning with ALCE's combined-set recall definition. Second, `data` source pairs previously withheld the schema description and analysis script from the reviewer; they now include the representation's schema, the script source from `tools/analysis/` and the stated result. Third, `tools/validate.py --chapter` now reports `CHAPTER FORM-CLEAN` or `CHAPTER NOT CLEAN` together with the chapter's actual `status`, replacing `CHAPTER READY` so formal validation on a `grounded` chapter never reads as acceptance readiness. The validator also now enforces typed subfolders under `10_markdown/` and `20_distillates/`, requires `superseded-by` on `superseded` distillates and a non-empty `## Statement` section on assertions, and checks referenced data files under `10_markdown/data/` in `manifest.json`.

## 2026-12-28, chapter readback as an optional editorial pass

A working footnote can survive a change in meaning. In the [entity example](../examples/prov-entity/README.md#read-the-chapter-against-its-source), requiring every aspect to be fixed would be stronger than the source warrants. The [chapter readback](../knowledge/operations.md#optional-chapter-readback) therefore begins with what a reader can infer from the paragraph alone. Comparing that inference with the assertion, distillate and source locates the first point where the qualification changed.

The editor can restore an omitted condition directly when the assertion already supports it. If the condition occurs only in the source, the editor first completes the intervening records and repeats the affected checks. The importance of a qualification depends on the research question. This is why readback remains optional and has no status of its own. The [public explanation](https://dhcraft.org/grounded-vault/#limits) distinguishes the exploratory comparison of writing instructions from verification of an individual claim.
