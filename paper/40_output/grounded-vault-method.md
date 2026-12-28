---
type: chapter
status: grounded
checked:
  validation: 2026-12-28
assertions:
  - "[[30_assertions/generated-citations-often-fail-to-support-their-sentences]]"
  - "[[30_assertions/source-binding-lowers-unsupported-citation-without-eliminating-it]]"
  - "[[30_assertions/resolvable-citation-without-support-is-a-distinct-error-class]]"
  - "[[30_assertions/attribution-is-separate-from-correctness]]"
  - "[[30_assertions/historical-method-separates-origin-check-from-credibility]]"
  - "[[30_assertions/layer-model-assigns-each-layer-its-anchor-form]]"
  - "[[30_assertions/anchors-are-minted-at-their-own-layer-and-bind-one-layer-down]]"
  - "[[30_assertions/source-type-follows-storability-and-fixes-the-anchor-form]]"
  - "[[30_assertions/markdown-representation-is-immutable-after-ingest]]"
  - "[[30_assertions/output-binds-load-bearing-sentences-by-footnote-and-marks-posits]]"
  - "[[30_assertions/obsidian-stores-notes-as-plain-text-with-rebuildable-derived-state]]"
  - "[[30_assertions/block-references-address-blocks-as-literal-text-markers]]"
  - "[[30_assertions/block-references-are-specific-to-obsidian]]"
  - "[[30_assertions/plain-text-meets-archival-format-criteria]]"
  - "[[30_assertions/card-index-organizes-knowledge-as-addressable-linked-notes]]"
  - "[[30_assertions/critical-apparatus-binds-reading-to-witnesses]]"
  - "[[30_assertions/prov-models-entities-activities-agents]]"
  - "[[30_assertions/prov-validity-is-internal-consistency]]"
  - "[[30_assertions/prov-derivation-conditions-unspecified]]"
  - "[[30_assertions/status-ladder-is-machine-enforced-and-takes-the-minimum-of-the-anchors]]"
  - "[[30_assertions/llm-summaries-broaden-the-scope-of-findings]]"
  - "[[30_assertions/llm-evaluators-favor-their-own-generations]]"
  - "[[30_assertions/cross-family-evaluator-panels-reduce-intra-model-bias]]"
  - "[[30_assertions/first-review-pass-concentrates-at-the-distillate-layer]]"
  - "[[30_assertions/modality-drift-is-the-most-frequent-recorded-defect]]"
  - "[[30_assertions/no-recorded-verdict-was-contradicts-or-not-in-the-text]]"
  - "[[30_assertions/agentic-context-engineering-as-design-task]]"
  - "[[30_assertions/agentic-promptotyping-knowledge-base-artifact]]"
  - "[[30_assertions/schema-at-c726eb5-writes-frontmatter-as-obsidian-requires]]"
  - "[[30_assertions/terminology-at-79cd1d3-separates-anchor-from-evidence]]"
  - "[[30_assertions/machine-review-at-c726eb5-judges-a-bare-statement-against-its-anchored-location]]"
  - "[[30_assertions/citation-credit-depends-on-the-treatment-of-partial-support]]"
  - "[[30_assertions/legal-hallucination-rates-describe-a-challenge-set]]"
  - "[[30_assertions/query-repetition-has-task-specific-effects]]"
  - "[[30_assertions/promptotyping-separates-inspection-from-acceptance]]"
  - "[[30_assertions/review-rounds-revisit-five-flagged-keys]]"
  - "[[30_assertions/attribution-can-change-without-changing-the-cited-document]]"
posits: 17
created: 2026-08-21
updated: 2026-12-28
---

# Grounded Vault and the Support Gap

## Abstract

An answer can cite the right document and still assign a statement to the wrong speaker.[^47] Grounded Vault makes such errors open to inspection by linking the sentences of a manuscript to assertions and the assertions to statements anchored in source material.[^6] In the version examined here, a reviewer sees the statement and its source location without the producer’s reasoning.[^38] In the first recorded pass of the source instance on 10 August 2026, reviewers reported 501 pairs across 46 documents, including 405 pairs at the distillate layer.[^24] The findings table records 96 judgements below full support in that round and five further judgements on previously flagged locations in the next.[^46] The tables identify disputed locations but omit the exact wording the reviewers saw.[^54] Whether this procedure improves the resulting prose requires a separate comparison.[^33]

## The support gap

In a study of legal research tools, an answer credited a court with recognising participants’ rights in digital content.[^47] The researchers found that the court was describing what the defendant had announced about recognising those rights.[^47] The two accounts differ over whose position the passage expresses.[^48]

The studies use different units of evaluation.[^49] In 84 papers generated in April 2023, researchers examined 636 bibliography entries and classified 55% of the GPT-3.5 references and 18% of the GPT-4 references as fabricated.[^2] Among references to real works, 43% and 24% respectively contained substantive errors, most often in numerical details for GPT-4.[^2] The legal benchmark classified whole answers.[^3] A correct answer missing the required authority counted as incomplete, while an answer misapplying a cited authority counted as a hallucination.[^3] Across three tools the reported hallucination rates ranged from 17% to 33% on a challenge set of 202 questions selected for the benchmark.[^43] These percentages cannot estimate the effect of retrieval by comparison with the bibliography study.[^49]

A human audit of four search engines used 1,450 queries per system in February and March 2023.[^1] Mean citation recall was 51.5%, the share of sentences requiring verification that their citations fully supported.[^1] Mean citation precision was 74.5%, the share of individual citations credited under the audit’s rule for full and partial support.[^1] A partial citation earned credit only if the cited pages together sufficed and none sufficed alone.[^42]

Consider a sentence with two citations, the first supporting the entire sentence and the second supporting one clause.[^50] The search rule credits only the first citation, while the human protocol of the ALCE benchmark credits both.[^42][^50] ALCE’s automatic rule credits only the first if the entailment model recognises that removing the second leaves the sentence fully supported.[^42][^50] The same sentence can thus receive full recall under all three rules while its precision changes with the treatment of the second citation.[^50]

Attribution research separates support by a supplied source from factual correctness.[^4] Historical source criticism similarly examines origin and transmission before assessing credibility.[^5] Grounded Vault arranges the material so that a reader can retrace the particular attribution under dispute.[^29]

## The layer chain

This account describes the architecture at template commit `c726eb5` of 10 August 2026.[^6] The five layers are sources, Markdown representations, distillates, assertions and output.[^6] A distillate collects statements from a single source, while an assertion can bring statements from several distillates together.[^6] A Markdown representation assigns identifiers to blocks and a distillate assigns identifiers to its statements.[^7] Each reference follows the chain down one layer at a time.[^7]

The storage conditions of a source determine its source type and therefore its anchor form.[^8] Storable documents use block references into an immutable Markdown representation, citable publications use checked verbatim quotations, and data findings use deterministic computations.[^8] The schema at `c726eb5` lets a revised document enter as a new dated representation so existing block anchors continue to resolve.[^9]

The output contract at `c726eb5` places a footnote to an assertion on every load-bearing sentence and marks unsupported conclusions as posits with an explicit evidence question.[^10] The validator compares the assertions and the number of posits declared in the chapter header with the footnotes in the text.[^10]

For the opening example, the assertion about the speaker links the reported answer and the researchers’ correction to two adjacent passages in the study.[^47] This path establishes what the study reports. Checking the court’s own account would require the underlying decision.[^48]

## The file substrate

The schema at `c726eb5` writes wikilink values quoted and block IDs unquoted in the frontmatter of its documents, as Obsidian requires for YAML.[^36] In the help pages of the vendor as accessed on 2026-08-10, Obsidian stores notes as plain text files in a vault that is an ordinary folder on the local file system, and other editors and file tools can edit those files.[^11] The same help pages describe the metadata Obsidian keeps about the files as a cache that can fall out of sync with them and can then be rebuilt.[^11] In that documentation, a block reference is a literal identifier written into the note and addressed through the link syntax.[^12]

This anchor form marks a portability boundary, because the vendor's help as accessed on 2026-08-10 states that block references are specific to Obsidian, form no part of standard Markdown and do not work as links outside the application.[^13] Preservation guidance accepts plain text as an open format while ranking structured text formats higher for published textual works because plain text can lose structure, context, and embedded metadata.[^14] The repository therefore preserves inspectable authored files while its block-level navigation depends on a documented application convention.[^30]

## Intellectual precedents

The fixed address and dense reference structure of the scholarly card index provide a precedent for knowledge organised as addressable linked notes.[^15] The critical apparatus of the Text Encoding Initiative binds readings to identified witnesses through pointers that resolve against a witness register.[^16] Grounded Vault adapts both practices to a production chain in which machine generated statements remain attached to named source locations.[^29]

The World Wide Web Consortium provenance model describes entities, activities, and responsible agents together with relations that record what happened.[^17] Its validity constraints establish the internal consistency of a provenance record and provide no direct verdict on the truth of the recorded content.[^18] The model also leaves the conditions under which a derivation holds to an external determination, even though usage, generation, and influence participate in the relation.[^19]

## Grounding and evidence

At commit `79cd1d3` of 2026-09-26, the terminology of Grounded Vault defines an anchor as a machine-resolvable reference from a statement to the location it rests on one layer down and reserves the term evidence for a grounding relation that has passed human verification.[^37] Attribution research gives the support relation between a statement and its source its own evaluation axis and keeps factual correctness outside the attribution verdict.[^4] At commit `c726eb5`, Grounded Vault reserves `verified` for human judgment and permits validation plus machine review to raise a document only to `validated`.[^20]

Under the schema at `c726eb5`, the status of every document is bounded by the lowest status among the anchors on which it rests.[^20] In that schema, dated entries in the `checked` map record which checking operations actually ran.[^20] In the same schema, contested and superseded anchors sit outside the ascending status ladder and keep dependent documents at the entry status.[^20]

## Agentic production and review

The Promptotyping review draft labelled 2026-07-31 distinguishes a maintained project knowledge base from the context assembled for one task.[^28] Exploratory observations enter that knowledge base through interpretation and distillation.[^45] In one reported comparison, richer metadata could introduce details into a transcription that were absent from the image.[^45] A version that contributors can run and inspect still awaits acceptance for its purpose.[^45] Grounded Vault makes the source of each assertion available for this inspection.[^31]

The engineering account of context selection published by Anthropic and accessed on 10 August 2026 treats the assembly of model inputs as a recurring decision.[^27] In experiments with questions across multiple documents, accuracy often peaked when the relevant material appeared first or last.[^44] Repeating the query on both sides of the input produced nearly perfect retrieval of values for specified keys in synthetic data but barely changed the pattern for questions across documents.[^44] That task counted an answer as correct if it contained any annotated answer.[^44] Such a score leaves open whether the cited passage warrants the explanation.[^51]

A study comparing 4,300 model summaries with the original scientific abstracts found general conclusions more frequent in the summaries after adjustment for temperature, prompt and test condition.[^21] The most frequent broadening replaced a quantified statement with a generic claim.[^21] Compared with the study’s simple prompt, its accuracy prompt was associated with higher odds of a general conclusion, with an odds ratio of 1.90 and a 95% confidence interval of 1.11 to 3.26.[^21] For a reviewer, the relevant comparison is whether a particular summary widened the scope of its source.[^39] At commit `c726eb5`, the reviewer sees the statement and its anchored location without the producer’s reasoning.[^38] Whether this arrangement improves detection of scope changes remains an empirical question.[^39]

In the first preprint version of a study on two news datasets, models comparing pairs of summaries showed a preference for their own output.[^22] In pairwise evaluation after fine tuning, stronger recognition of a model’s own text correlated with stronger preference for it.[^22] When rating summaries individually, GPT-4 and GPT-3.5 showed signs of this preference while Llama assigned similar scores across sources.[^22] Panels drawn from different model families reduced bias towards a model’s own output in a separate evaluation.[^23] The producers and reviewers in the historical Grounded Vault exercise belonged to the same model family.[^52] The summary experiments cannot tell us how that choice affected judgements of source support.[^52]

## Findings from the first review pass

In the source instance `chpollin/grounded-vault-paper`, reviewers reported 501 pairs across 46 documents in the first machine review on 10 August 2026.[^24] The 25 distillates accounted for 405 pairs, the 20 assertions for 87 and one chapter for nine.[^24] Thus 80.8% of the reported pairs concerned distillates.[^24] The totals were transcribed from agent reports and contain no timing data.[^53] The chapter count belongs to an earlier blog text and gives no measure of how thoroughly the present manuscript has been checked.[^53]

The findings table records 96 judgements below full support in the first round, including 76 at the distillate layer, 16 at the assertion layer and four at the chapter layer.[^46] Two further assertion judgements and three chapter judgements in the second round repeat combinations of layer, document and anchor already flagged in the first.[^46] The 101 reservations across both rounds therefore concern 96 distinct combinations.[^25][^46] The records identify the location under review but leave open whether the wording changed between judgements.[^54]

Across both rounds the most frequent label was modality drift with 32 occurrences, followed by scope mismatch with 19, reliance on a neighbouring block with 18 and an unanchored detail with 17.[^25] Of the 32 cases of modality drift, 31 occurred in the first round.[^46] The categories were assigned retrospectively and can overlap in meaning.[^54] No recorded verdict used `contradicts` or `not in the text`.[^26]

The findings table omits passing distillate judgements, and the run totals cover only the first round.[^53][^54] Dividing 101 by 501 would mix rounds and count some locations twice.[^54] A comparison across instances would require a record of each reviewed version and its result, including passes.[^32]

## Limits of the method

Under the schema at `c726eb5`, a resolvable anchor guarantees traceability to a recorded location.[^7] Determining whether a passage supports a statement requires a further judgement.[^35] Even a favourable attribution judgement leaves factual correctness open.[^4] Internal consistency of provenance also leaves trust decisions to a later judgment.[^18]

The material examined here contains no controlled comparison with an equivalent writing process without anchors.[^33] The template specifies which links a validator can check, while the review tables describe the distribution of recorded judgements in one instance.[^40] A direct test could hold the source passage fixed and vary who is credited with the announcement in the opening example.[^48] Reviewers could then assess both versions without seeing which one came from the system.[^48]

Under the schema at `c726eb5`, full anchor depth also depends on retaining the source material when the Markdown representation and its block identifiers are created.[^9] Retrospective reconstruction can document a later source state but cannot prove that it matches the material used in the earlier transformation.[^34] Under that schema, whether the content of a source may be stored decides its source type and therefore its anchor form.[^8] The manuscript reads this intake decision as the point at which the dependency on retained source material has to be settled.[^41]

[^1]: Grounded in [[30_assertions/generated-citations-often-fail-to-support-their-sentences]].
[^2]: Grounded in [[30_assertions/source-binding-lowers-unsupported-citation-without-eliminating-it]].
[^3]: Grounded in [[30_assertions/resolvable-citation-without-support-is-a-distinct-error-class]].
[^4]: Grounded in [[30_assertions/attribution-is-separate-from-correctness]].
[^5]: Grounded in [[30_assertions/historical-method-separates-origin-check-from-credibility]].
[^6]: Grounded in [[30_assertions/layer-model-assigns-each-layer-its-anchor-form]].
[^7]: Grounded in [[30_assertions/anchors-are-minted-at-their-own-layer-and-bind-one-layer-down]].
[^8]: Grounded in [[30_assertions/source-type-follows-storability-and-fixes-the-anchor-form]].
[^9]: Grounded in [[30_assertions/markdown-representation-is-immutable-after-ingest]].
[^10]: Grounded in [[30_assertions/output-binds-load-bearing-sentences-by-footnote-and-marks-posits]].
[^11]: Grounded in [[30_assertions/obsidian-stores-notes-as-plain-text-with-rebuildable-derived-state]].
[^12]: Grounded in [[30_assertions/block-references-address-blocks-as-literal-text-markers]].
[^13]: Grounded in [[30_assertions/block-references-are-specific-to-obsidian]].
[^14]: Grounded in [[30_assertions/plain-text-meets-archival-format-criteria]].
[^15]: Grounded in [[30_assertions/card-index-organizes-knowledge-as-addressable-linked-notes]].
[^16]: Grounded in [[30_assertions/critical-apparatus-binds-reading-to-witnesses]].
[^17]: Grounded in [[30_assertions/prov-models-entities-activities-agents]].
[^18]: Grounded in [[30_assertions/prov-validity-is-internal-consistency]].
[^19]: Grounded in [[30_assertions/prov-derivation-conditions-unspecified]].
[^20]: Grounded in [[30_assertions/status-ladder-is-machine-enforced-and-takes-the-minimum-of-the-anchors]].
[^21]: Grounded in [[30_assertions/llm-summaries-broaden-the-scope-of-findings]].
[^22]: Grounded in [[30_assertions/llm-evaluators-favor-their-own-generations]].
[^23]: Grounded in [[30_assertions/cross-family-evaluator-panels-reduce-intra-model-bias]].
[^24]: Grounded in [[30_assertions/first-review-pass-concentrates-at-the-distillate-layer]].
[^25]: Grounded in [[30_assertions/modality-drift-is-the-most-frequent-recorded-defect]].
[^26]: Grounded in [[30_assertions/no-recorded-verdict-was-contradicts-or-not-in-the-text]].
[^27]: Grounded in [[30_assertions/agentic-context-engineering-as-design-task]].
[^28]: Grounded in [[30_assertions/agentic-promptotyping-knowledge-base-artifact]].
[^29]: Posit: The combination of these established practices with the layer architecture is the manuscript's methodological synthesis. Open evidence question: Which earlier systems combine the same practices under an equivalent evidence contract?
[^30]: Posit: The repository combines file-level portability with application-specific block navigation. Open evidence question: Which portable anchor convention preserves the same paragraph-level addressability across Markdown tools?
[^31]: Posit: Grounded Vault extends a maintained project knowledge base with a production schema for evidence-obligated output. Open evidence question: Which other context engineering methods enforce an equivalent sentence-to-source chain?
[^32]: Posit: The recorded distribution belongs to one instance and cannot establish a general defect distribution. Open evidence question: How does the distribution change across domains, source types, and reviewer families?
[^33]: Posit: No controlled comparison in this research foundation establishes a substantive quality gain over equivalent unanchored writing. Open evidence question: What blinded comparison can measure that effect while holding source access and model capability constant?
[^34]: Posit: A later source copy cannot prove identity with an unarchived earlier source state. Open evidence question: What external archival record could establish that identity after the fact?
[^35]: Posit: The chain records which support relations were checked and by which instance, while attribution research keeps factual correctness outside the support verdict, so truth and substantive quality stay outside what the chain establishes. Open evidence question: Which evaluation design could show whether an inspectable state of support changes the factual accuracy or substantive quality of the resulting text?
[^36]: Grounded in [[30_assertions/schema-at-c726eb5-writes-frontmatter-as-obsidian-requires]].
[^37]: Grounded in [[30_assertions/terminology-at-79cd1d3-separates-anchor-from-evidence]].
[^38]: Grounded in [[30_assertions/machine-review-at-c726eb5-judges-a-bare-statement-against-its-anchored-location]].
[^39]: Posit: The operations document states the pair cutting and anti-anchoring without naming scope drift in generated summaries as their reason, so the link between the two is the manuscript's reading. Open evidence question: Does review of bare pairs detect scope broadening more reliably than review that also sees the producing agent's reasoning?
[^40]: Posit: The research foundation holds the template's rules at pinned commits and the review record of one source instance, which bear on traceability, conformance and the distribution of recorded findings and not on the quality of the output. Open evidence question: Which further records would extend the evidence to the practicability of the architecture across instances?
[^41]: Posit: The schema derives the source type from storability without naming the retention of source material as a reason, so tying the intake decision to anchor depth is the manuscript's reading. Open evidence question: Does a later state of the schema or the operations tie the retention of originals to the intake decision?
[^42]: Grounded in [[30_assertions/citation-credit-depends-on-the-treatment-of-partial-support]].
[^43]: Grounded in [[30_assertions/legal-hallucination-rates-describe-a-challenge-set]].
[^44]: Grounded in [[30_assertions/query-repetition-has-task-specific-effects]].
[^45]: Grounded in [[30_assertions/promptotyping-separates-inspection-from-acceptance]].
[^46]: Grounded in [[30_assertions/review-rounds-revisit-five-flagged-keys]].
[^47]: Grounded in [[30_assertions/attribution-can-change-without-changing-the-cited-document]].
[^48]: Posit: The change of speaker in case 8 of Table 3 suggests a diagnostic test in which only the attribution varies. Open evidence question: Can a reviewer distinguish the reported action from the court’s own position while the document and passage stay fixed?
[^49]: Posit: A bibliography entry and an answer to a legal query have different denominators, and both the tasks and the error definitions differ. Open evidence question: What would retrieval change for the same queries and scoring rules?
[^50]: Posit: This constructed example applies the three rules under fixed support judgements. It reports no model run. Open evidence question: How often do the protocols disagree when applied to the same annotated sets of citations?
[^51]: Posit: Matching an annotated answer can leave the explanation unexamined. Open evidence question: How often does a matching answer come with an unsupported reason?
[^52]: Posit: The findings data description identifies a common model family for production and review. A preference measured in summary comparison gives no numerical correction for this review. Open evidence question: How would independent reviewers judge the same pairs against a human reference?
[^53]: Posit: The scope note in the review runs dataset describes a transcription of first pass totals. Its sole chapter row names the earlier blog. Counts allow comparisons of volume only. Open evidence question: Would a timed review of the current text show the same distribution of effort?
[^54]: Posit: The findings data description records selective logging and retrospective coding. The rows identify anchors without storing each version of the text. Open evidence question: Which reservations persisted after revision when assessed against the exact wording seen in each round?
