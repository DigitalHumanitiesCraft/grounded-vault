---
type: assertion
topics: ["[[Verification]]"]
status: grounded
checked:
  validation: 2026-12-28
grounding:
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s2]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s7]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s29]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s24]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s25]]"
  - "[[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s26]]"
contested-with: []
created: 2026-08-10
updated: 2026-12-28
---

# Citation recall and precision count different units in the four engine audit

## Statement

In a human audit of four generative search engines with 1,450 queries per system in February and March 2023, mean citation recall was 51.5% and mean citation precision was 74.5%. Recall counted sentences requiring verification that received full support from their citations. Precision counted individual citations, including partial contributions when the set sufficed and no page alone did.

## Support

- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s2]] Reports both means across the four engines.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s7]] Identifies the sentence as the unit of segmentation.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s29]] Restricts the denominator to statements requiring verification.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s24]] Defines credit for partial support and the denominator for precision.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s25]] Dates the responses to late February through late March 2023.
- [[20_distillates/documents/liu-2023-evaluating-verifiability-generative-search-engines#^s26]] Gives the sample of 1,450 queries per engine.

## Related

- [[30_assertions/attribution-is-separate-from-correctness]]
- [[30_assertions/resolvable-citation-without-support-is-a-distinct-error-class]]
