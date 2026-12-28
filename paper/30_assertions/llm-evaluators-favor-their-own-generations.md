---
type: assertion
topics: ["[[Verification]]"]
status: grounded
checked:
  validation: 2026-12-28
grounding:
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s17]]"
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s18]]"
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s19]]"
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s20]]"
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s4]]"
  - "[[20_distillates/documents/llm-evaluators-self-preference-2024#^s7]]"
contested-with: []
created: 2026-08-10
updated: 2026-12-28
---

# Self preference in summary evaluation varies with the scoring task

## Statement

In the first preprint version of the study on two news datasets, models comparing pairs of summaries showed a preference for their own output. The same underlying model could generate and evaluate under different prompts. In pairwise evaluation after fine tuning, stronger recognition of a model’s own output correlated with stronger preference for it. In individual scoring, GPT-4 and GPT-3.5 showed signs of preference for their own summaries while Llama assigned similar scores across sources.

## Support

- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s17]] Defines model identity across roles.
- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s18]] Identifies the two news datasets.
- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s19]] Explains the pairwise inference in the first preprint version without a human preference baseline.
- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s20]] Reports the different pattern for individual scores.
- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s4]] Identifies the pairwise preference for the model’s own summaries.
- [[20_distillates/documents/llm-evaluators-self-preference-2024#^s7]] Reports the association in pairwise evaluation following fine tuning.

## Related

- [[30_assertions/cross-family-evaluator-panels-reduce-intra-model-bias]]
