---
type: distillate
source-type: document
representation: "[[10_markdown/documents/liu-2024-lost-in-the-middle]]"
topics: ["[[Architecture]]", "[[Agentic Workflow]]"]
status: grounded
checked:
  validation: 2026-12-28
created: 2026-08-10
updated: 2026-12-28
---

# Distillate: Lost in the Middle: How Language Models Use Long Contexts

The authors tested how the position of relevant information affected Large Language Models (LLMs) answering questions about several documents or retrieving a value by its key.

## Core statements

- The source reports that model performance can degrade significantly when the position of the relevant information changes, and that performance is often highest when that information stands at the beginning or the end of the input context. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b01]] ^s1

- The source states that its experiments vary the input context size and the position of the relevant information within it, and that a model robustly using long contexts would show performance minimally affected by that position. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b04]] ^s2

- The source reports a U-shaped performance curve with a primacy and a recency bias, and reports that GPT-3.5-Turbo answering from relevant information placed in the middle of its context performs below its own closed-book performance of 56.1%. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b06]] ^s3

- GPT-3.5-Turbo and its 16K counterpart performed nearly identically with 10 and 20 documents, which fit in both context windows. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b23]] ^s4

- The researchers designed the multi-document question answering task to include one document containing the answer among k input documents, with the remaining documents serving as distractors. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b15]] ^s5

- The source draws its questions from NaturalQuestions-Open, using the 2655 queries whose annotated long answer is a paragraph, with Wikipedia passages of at most 100 tokens as the documents. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b16]] ^s6

- The source states that it modulates the position of the relevant information by reordering the documents and the context length by adding or removing documents that do not contain the answer. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b18]] ^s7

- The source builds a synthetic key-value retrieval task whose input is a string-serialized JSON object of k unique random-UUID key-value pairs plus one of its keys, with the value of that key as the target and the remaining k-1 pairs as distractors. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b25]] ^s8

- The source reports that Claude-1.3 and Claude-1.3 (100K) perform nearly perfectly on the key-value retrieval task at all evaluated context lengths, while other models struggle at 140 or 300 key-value pairs even though the task only requires exact matching. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b29]] ^s9

- The source reports that GPT-3.5-Turbo, GPT-3.5-Turbo (16K) and MPT-30B-Instruct perform worst when the relevant key-value pair sits in the middle of the input context. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b30]] ^s10

- The source reports that the encoder-decoder model Flan-UL2 is relatively robust to the position of the relevant information within its 2048-token training-time context window, at 1.9% absolute difference between best and worst case, and begins to degrade in the middle once sequences exceed that length. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b34]] ^s11

- The source reports that query-aware contextualization dramatically improves performance on the key-value retrieval task, with all models reaching near-perfect performance at 75, 140 and 300 key-value pairs. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b36]] ^s12

- The source reports that without query-aware contextualization the worst-case key-value performance is 45.6%, and that query-aware contextualization barely changes the performance trends of the multi-document question answering task. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b37]] ^s13

- The source reports that MPT-30B shows the U-shaped curve with and without instruction fine-tuning, and that fine-tuning narrows the gap between best and worst case from nearly 10% to around 4%. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b39]] ^s14

- In the Llama-2 comparison the 7B variants showed only recency bias, while the 13B and 70B variants followed a U-shaped curve. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b41]] ^s15

- The source reports that reader performance saturates long before retriever performance does, and that using more than 20 retrieved documents improves the reader by only 1.5% for GPT-3.5-Turbo and 1% for Claude-1.3 while significantly increasing the input context length. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b44]] ^s16

- The source states that longer input contexts are a trade-off, in that more information may help the task while also increasing the content the model must reason over, potentially decreasing accuracy. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b12]] ^s17

- The source proposes that a claim of robust long-context use requires showing that performance is minimally affected by the position of the relevant information, for instance as a minimal difference between best and worst case. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b13]] ^s18

- The source connects the observed U-shaped curve to the serial-position effect known from psychology. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b45]] ^s19

- For multi-document question answering, the researchers scored an output as correct if it contained any annotated NaturalQuestions answer. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b19]] ^s20

- Accuracy in multi-document question answering was often highest at the beginning or end of the context. At its worst positions in the 20- and 30-document conditions, GPT-3.5-Turbo scored below its 56.1% accuracy without documents. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b22]] ^s21

- Repeating the query before and after the data yielded nearly perfect synthetic key-value retrieval but barely changed the performance trends in multi-document question answering. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b10]] ^s22

- The researchers selected relevant Wikipedia passages that contained none of the annotated answers as distractors and presented them in decreasing order of relevance. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b17]] ^s23

- The researchers compared prompts containing 10, 20 or 30 documents with two controls, one without documents and one with only the document containing the answer. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b21]] ^s24

- The researchers used random identifiers to minimise the influence of natural language features on key-value retrieval. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b26]] ^s25

- In the open-domain experiment the researchers varied how many Wikipedia documents they retrieved and measured retrieval recall separately from the presence of an annotated answer in the output. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b43]] ^s26

- The authors proposed reranking passages or shortening the retrieved list as possible ways to improve the use of retrieved context. [[10_markdown/documents/liu-2024-lost-in-the-middle#^b44]] ^s27

## Terms

- **Primacy bias**: the tendency of a model to use relevant information better when it stands at the very beginning of the input context [[10_markdown/documents/liu-2024-lost-in-the-middle#^b06]]
- **Recency bias**: the tendency of a model to use relevant information better when it stands at the end of the input context [[10_markdown/documents/liu-2024-lost-in-the-middle#^b06]]
- **Query-aware contextualization**: placing the query both before and after the data to be processed, so that a decoder-only model can attend to the query while contextualizing that data [[10_markdown/documents/liu-2024-lost-in-the-middle#^b35]]

## Open questions

- How sensitive is the result to requiring a justified answer instead of the occurrence of an answer string?
- How does position affect the synthesis of evidence distributed across passages?
- How would reranking and truncation change performance on that synthesis task?

## Appraisal

The experiment isolates a position effect when one passage contains an answer. The key-value task provides a useful control because the same change in query placement has different consequences for the two tasks. Neither measure tests whether a source warrants an interpretation. For the manuscript, the relevant comparison would vary where a qualification appears while holding the claim and the source text fixed. The stored selection omits the model catalogue, parts of the related work and the appendices.

## Related

- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations]]
