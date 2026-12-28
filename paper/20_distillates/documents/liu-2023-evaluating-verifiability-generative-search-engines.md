---
type: distillate
source-type: document
representation: "[[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines]]"
topics: ["[[Verification]]", "[[Provenance]]"]
status: grounded
checked:
  validation: 2026-12-28
created: 2026-08-10
updated: 2026-12-28
---

# Distillate: Evaluating Verifiability in Generative Search Engines

In a human audit of four commercial generative search engines, annotators judged whether a sentence was fully supported by the cited pages and how much each page contributed.

## Core statements

- The source defines verifiability as the property that every generated statement about the external world is fully supported by its in-line citations and every citation supports the statement it is attached to. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b03]] ^s1

- In the human audit of four generative search engines, an average of 51.5% of generated sentences had full citation support and 74.5% of citations supported their associated sentence. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b01]] ^s2

- The source audits four commercial generative search engines, Bing Chat, NeevaAI, perplexity.ai and YouChat, by human evaluation. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b04]] ^s3

- The source defines citation recall as the proportion of generated statements about the external world that are fully supported by their associated citations. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b08]] ^s4

- The source defines citation precision as the proportion of generated citations that support their associated statements. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b09]] ^s5

- The source states that a trustworthy generative search engine should achieve high citation recall and precision, indicating that its citations are comprehensive and correct. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b10]] ^s6

- The source segments a response into sentences and treats each sentence as the statement unit whose citations are judged. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b15]] ^s7

- The source notes that a sentence may carry several independently verifiable claims and that the scope of a single in-line citation is often ambiguous, and leaves finer-grained evaluation to future work. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b16]] ^s8

- The source takes the position that every generated statement about the external world is verification-worthy, including statements that seem obvious or trivially true. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b19]] ^s9

- Under the attributable to identified sources (AIS) framework, annotators judged whether a generic hearer could attribute each verification-worthy statement to its cited webpages given the query and response. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b21]] ^s10

- The source defines full support of a statement by a citation as all of the information in the statement being supported by that citation. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b23]] ^s11

- The source argues that citation precision is needed alongside recall because a response citing every webpage for each statement would have high recall and low precision. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b22]] ^s12

- The source reports an average rating of 4.48 for fluency and 4.50 for perceived utility across all systems and responses. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b46]] ^s13

- The source reports that citation recall varies from 68.7 for perplexity.ai down to 11.1 for YouChat, and citation precision from 89.5 for Bing Chat down to 63.6 for YouChat. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b52]] ^s14

- The authors report average citation recall of 58.5 for NaturalQuestions queries with long answers and 47.8 for queries outside NaturalQuestions. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b53]] ^s15

- The source hypothesizes that citation recall is driven by the relevance of the retrieved webpages, and reports an average recall of 44.3 on open-ended essay questions, which generally have no extractive answer on the Internet. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b54]] ^s16

- The source reports that citation precision is inversely correlated with perceived utility across the audited systems, at r = -0.96. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b57]] ^s17

- The authors observed frequent copying or close paraphrase of cited webpages in generated statements. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b58]] ^s18

- The source reports that systems whose generated statements are more similar to their cited webpages also have higher average citation precision, at r = 0.80 between each of BLEU and BERTScore and average citation precision. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b61]] ^s19

- The authors conclude that the audited responses that appeared more helpful often contained more unsupported statements or inaccurate citations. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b62]] ^s20

- A citation provides partial support when it supports some information in a statement but omits or contradicts other parts. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b24]] ^s21

- A citation provides no support when it supports no part of the statement. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b25]] ^s22

- For a statement with multiple citations, annotators in the search engine audit also judged whether the cited webpages together provided full support. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b26]] ^s23

- In the search engine audit, citation precision counts fully supporting citations and credits a partially supporting citation only if the cited pages together fully support the statement and no individual page does so alone. The denominator includes all citations in the response. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b27]] ^s24

- In the search engine audit, the researchers collected the first complete response to each input between late February and late March 2023. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b31]] ^s25

- The researchers evaluated each generative search engine on 1,450 queries sampled across several query distributions. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b33]] ^s26

- The main evaluation used one annotation per query and response pair. For the agreement check the researchers collected three annotations per pair on a random sample of 250 pairs. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b44]] ^s27

- The authors hypothesize that copying passages can raise citation precision and lower perceived utility when the copied material is irrelevant to the query or the response. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b11]] ^s28

- Citation recall uses the number of statements judged to require verification as its denominator and counts those fully supported by their associated citations. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b18]] ^s29

- The authors give questions addressed to users and statements about the system itself as examples of material exempt from verification. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b20]] ^s30

- NeevaAI abstained on nearly 23% of queries, whereas the other three systems responded to almost every query. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b32]] ^s31

- Annotators rated fluency and perceived utility on five-point agreement scales. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b17]] ^s32

- For a citation with full or partial support, annotators were asked to extract the smallest set of supporting sentences where available. For statements with multiple citations, the researchers used the highest similarity to any one citation’s evidence. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b60]] ^s33

- In the reported AllSouls example, Bing Chat copied material about biological evolution in response to a question about societal evolution, yielding high citation precision and low perceived utility. [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b59]] ^s34

## Terms

- **Verifiability**: the property of a response that each generated statement about the external world is fully supported by its in-line citations and each citation supports its associated statement [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b03]]
- **Verification-worthy statement**: a generated statement about the external world, which the source treats as owing a citation regardless of how obvious it seems [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b19]]
- **Citation F1**: the harmonic mean of citation precision and citation recall [[10_markdown/documents/liu-2023-evaluating-verifiability-generative-search-engines#^b28]]

## Open questions

- How would assigning citations to individual claims change the scores for sentences with several claims?
- How much would estimates change if every query and response pair received multiple independent annotations?

## Appraisal

The 74.5% precision estimate includes partial contributions under the rule in § 2.4. The shorter wording in § 4.2 could suggest that each credited citation sufficed alone. The distinction matters when comparing a synthesis with its individual sources. With four systems, unequal rates of abstention and an observational comparison of system averages, the correlation gives little basis for predicting a loss of usefulness when an author improves a citation. The local representation omits related work and appendices, including the full annotation guidelines.

## Related

- [[20_distillates/publications/rashkin-2023-measuring-attribution]]
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations]]
