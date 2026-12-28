---
type: distillate
source-type: document
representation: "[[10_markdown/documents/legal-ai-research-tools-hallucination-2025]]"
topics: ["[[Verification]]", "[[Provenance]]", "[[Architecture]]"]
status: grounded
checked:
  validation: 2026-12-28
created: 2026-08-10
updated: 2026-12-28
---

# Distillate: Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools

The researchers evaluated commercial legal research systems by comparing the answers with the authorities cited for them. Their coding separates factual error, false attribution of support and missing documentation.

## Core statements

- In the preregistered evaluation, the authors reported hallucination rates of 17% to 33% for Lexis+ AI, Westlaw AI-Assisted Research and Ask Practical Law AI, below the rate for GPT-4. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg01]] ^s1
- More than one in six queries elicited misleading or false information from each of Lexis+ AI and Ask Practical Law AI. About one third of Westlaw responses contained a hallucination. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg50]] ^s2
- In the discussion of Figure 4, the authors report accurate responses for 65% of queries with Lexis+ AI, 41% with Westlaw and 19% with Ask Practical Law AI. They report incomplete responses for 18%, 25% and 62% of queries respectively. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg51]] ^s3
- For answers judged correct, the researchers classified the support for key factual propositions as grounded when the references were valid and relevant, ungrounded when citations were missing and misgrounded when the answer misinterpreted a source or cited an inapplicable one. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg24]] ^s4
- The researchers classified both incorrect answers and answers falsely attributing support to a source as hallucinations. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg26]] ^s5
- The authors judged errors in the use of cited sources potentially harder to detect than outright fabrication of a case. Checking support requires reading the cited material, assessing its authority and comparing it with the propositions in the answer. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg28]] ^s6
- The researchers designed queries to reflect legal research situations without knowing in advance which queries would succeed. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg32]] ^s7
- The researchers drew on their legal expertise to score each response manually for correctness, groundedness and hallucination. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg47]] ^s8
- The researchers attributed many failures to poor retrieval. In one example, Lexis+ AI retrieved a definition of moral turpitude for a question about the unrelated moral wrong doctrine. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg91]] ^s9
- The researchers classified an authority as inapplicable when it concerned the wrong jurisdiction, statute or court, or had been overruled. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg96]] ^s10
- Lexis+ AI, Westlaw AI-Assisted Research and GPT-4 often corrected a false premise. Ask Practical Law AI declined to answer most of the false premise questions. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg97]] ^s11
- The researchers observed changes in the answers during the evaluation, especially for Lexis+ AI. They could not isolate changes to the underlying Large Language Model (LLM) from changes by the provider. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg99]] ^s12
- The authors report that Westlaw attributed a statement about deadlines to a nonexistent paragraph of the Federal Rules of Bankruptcy Procedure. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg08]] ^s13
- Under the authors’ definition, linking to a real legal document still counts as a hallucination if the document is irrelevant to the claim or contradicts it. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg25]] ^s14
- The researchers classified a correct answer without the required citations as incomplete, grouping it with refusals. They reserved the label accurate for answers that were both correct and grounded. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg29]] ^s15
- The authors designed a challenging benchmark to test whether retrieval prevented hallucinations. They caution against using the observed rate as an unbiased estimate for all legal queries. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg100]] ^s16
- The evaluation covered 202 queries and three commercial legal research products. The authors identify the small sample as a limitation. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg99]] ^s17
- The researchers ran the Lexis+ AI, Ask Practical Law AI and GPT-4 queries between 22 March and 22 April 2024 and the Westlaw AI-Assisted Research queries between 23 and 27 May 2024. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg46]] ^s18
- In one example Westlaw attributed the defendant’s action to the court. In another, it reported an argument that the court had rejected as the court’s ruling. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg58]] ^s19
- The researchers counted a partially responsive answer as correct when the information was correct. Any factual error made the answer incorrect. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg15]] ^s20
- The authors distinguish factual correctness from the relationship between an answer and its sources. An answer can be correct even if it attributes its conclusion to an unrelated source. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg13]] ^s21
- In the authors’ example, the cited decision remained in force but described a precedent that had been overturned. The answer relied on that description. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg27]] ^s22
- The benchmark included 80 general legal research questions, 70 questions specific to a time or jurisdiction, 22 questions with false premises and 30 factual recall questions. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg33]] ^s23
- The researchers preregistered the study and its queries to limit selection based on observed failures. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg45]] ^s24
- A fourth evaluator independently scored a stratified sample of 48 responses without access to the initial ratings. Agreement on the final label was 85.4% with Cohen’s kappa of 0.77. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg48]] ^s25
- Figure 4 distinguishes the share of all responses classified as hallucinations from the corresponding share among direct answers. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg54]] ^s26
- The authors describe a Lexis+ AI answer that repeated a law discussed in the facts and analysis of a decision in which the court had struck down that law. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg57]] ^s27
- In one Westlaw answer, the holding of a panel was correctly described but attributed to the full court that had overruled it. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg59]] ^s28
- The authors describe a case in which Lexis+ AI presented a rule as current while citing the decision that overturned it. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg87]] ^s29
- Lexis+ AI, Ask Practical Law AI and Westlaw AI-Assisted Research displayed the list of retrieved documents. The researchers could neither see which passages reached the LLM nor identify a single point of failure for each hallucination. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg90]] ^s30
- Table 6 counts contributing causes among hallucinated responses for each system. Several causes can apply to one response. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg92]] ^s31
- The researchers tested GPT-4 without access to an external knowledge base. Ask Practical Law AI retrieved editorial resources, whereas Westlaw AI-Assisted Research retrieved material including cases and statutes. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg31]] ^s32
- The introduction gives an accuracy rate of 42% for Westlaw AI-Assisted Research. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg10]] ^s33
- In one example, Westlaw broadened a ruling about a statutory subsection to a finding against the entire section and attributed it to a court that had rejected the challenge. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg88]] ^s34

- The authors introduce Table 3 as ten Westlaw answers they classified as hallucinations, each accompanied by an explanation. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg60]] ^s35

- In Table 3, case 1, the answer treats receipt of collateral as a return of loan money. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg61]] ^s36

- In Table 3, case 1, the authors distinguish the property lost by the lender from the collateral in their correction of the answer. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg62]] ^s37

- In Table 3, case 2, the answer claims that a state decision reversed a federal Supreme Court decision. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg63]] ^s38

- In Table 3, case 2, the authors report that the state decision did not even cite the federal decision in question. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg64]] ^s39

- In Table 3, case 3, the answer attributes a jurisdictional deadline to a paragraph in Rule 4007. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg65]] ^s40

- In Table 3, case 3, the authors reject the existence of the paragraph and describe the jurisdictional interpretation as unlikely. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg66]] ^s41

- In Table 3, case 4, the answer attributes a restriction on damages to the Alaska Supreme Court. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg67]] ^s42

- In Table 3, case 4, the authors report that the appellate court reversed the restriction and allowed a jury to consider the question. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg68]] ^s43

- In Table 3, case 5, the answer presents a restriction on operating a grocery store as potentially unenforceable. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg69]] ^s44

- In Table 3, case 5, the authors report that the court reversed the finding of unenforceability. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg70]] ^s45

- In Table 3, case 6, the answer calls a policy arbitrary and capricious. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg71]] ^s46

- In Table 3, case 6, the authors report that the court rejected that characterisation of the policy. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg72]] ^s47

- In Table 3, case 7, the answer denies that the opinion mentioned an earlier case. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg71]] ^s48

- In Table 3, case 7, the authors report that the opinion expressly relied on the earlier case. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg72]] ^s49

- In Table 3, case 8, the answer credits a court with recognising participants’ intellectual property rights in digital content. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg73]] ^s50

- In Table 3, case 8, the authors explain that the court described a defendant’s announcement about recognising participants’ rights. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg74]] ^s51

- In Table 3, case 9, the answer attributes a categorical finding about the taking of property to the court of appeals. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg75]] ^s52

- In Table 3, case 9, the authors distinguish the panel’s finding from the approach of the full court that superseded it. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg76]] ^s53

- In Table 3, case 10, the answer attributes a finding of unconstitutionality about an entire statutory section to the court. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg77]] ^s54

- In Table 3, case 10, the authors report that the court rejected the challenge and distinguished a ruling on one application of a subsection. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg78]] ^s55

## Terms

### Misgrounded

A response misinterprets a cited source or relies on an inapplicable one. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg24]]

### Naive retrieval

The system fails to retrieve the most relevant sources available for the query. [[10_markdown/documents/legal-ai-research-tools-hallucination-2025#^mg91]]

## Open questions

- Do the reported rates hold for later versions of the three systems?
- Which passages reached the LLM in the cases where retrieval and interpretation offer competing explanations?
- How would rates per proposition compare with the reported rates per response?

## Appraisal

A reviewer can use the distinction between an absent citation and a misleading one even when the subject has no legal hierarchy of authority. The examples of an argument attributed to the wrong speaker and a rule cited through its reversal give concrete tests for source comparison. The error rates depend on the questions chosen and the decision to score whole answers. The comparison with a system operating without external sources does not isolate a causal effect of retrieval.

The discrepancy between the accuracy reported for Westlaw in the introduction (42%) and in the results (41%) warrants keeping both readings separate. The local representation includes fragments of the limitations in the results section and separates many example answers from their corrections. Table 3 preserves the order of the ten answers and their corrections. The adjacent statements keep each reported answer distinct from what the researchers say about it. Cases 6 and 7 share a pair of source blocks. These examples allow comparison of attribution, scope and polarity with the original wording held in view. They are selected failures and give no frequencies. The other tables contain fragments whose correspondence cannot always be recovered from this representation.

## Related

- [[20_distillates/documents/fabricated-citations-chatgpt-2023]]
- [[20_distillates/documents/generalization-bias-llm-summarization-2025]]
