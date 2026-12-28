---
type: assertion
topics: ["[[Verification]]"]
status: grounded
checked:
  validation: 2026-12-28
grounding:
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s23]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s24]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s22]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s19]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s11]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s18]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s21]]"
  - "[[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s1]]"
contested-with: []
created: 2026-12-28
updated: 2026-12-28
---

# Citation credit depends on the treatment of partial support

## Statement

The search audit and ALCE both judge whether the cited material supports a statement as a whole. In the search audit a partial citation receives credit only when the set suffices and no single page suffices. ALCE human annotators credit any partial contribution to a fully supported sentence. ALCE automation instead tests whether the citation supports the statement alone or its removal breaks joint support, conditional on full recall.

## Support

- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s23]] Establishes the joint judgement.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s24]] Gives the exception for partial support.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s22]] Specifies the human scoring rule.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s19]] Identifies the entailment model.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s11]] Defines recall for the concatenated passages.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s18]] Makes full recall a prerequisite for automatic precision credit.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s21]] Specifies the removal test.
- [[20_distillates/documents/gao-2023-llms-generate-text-with-citations#^s1]] Names the ALCE benchmark.

## Related

- [[30_assertions/generated-citations-often-fail-to-support-their-sentences]]
