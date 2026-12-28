---
type: distillate
source-type: data
representation: "[[10_markdown/data/review-findings-2026-08-10]]"
topics: ["[[Instances]]", "[[Verification]]"]
status: grounded
checked:
  validation: 2026-12-28
created: 2026-08-10
updated: 2026-12-28
---

# Distillate: Machine review verdicts

The machine review verdicts recorded on 2026-08-10 by the Grounded Vault paper instance chpollin/grounded-vault-paper, the source instance from which this vault imported its research foundation. The core statements were written there, so "this vault" in them names that source instance.

## Core statements

- The review of this vault on 2026-08-10 recorded 101 verdicts below full support, 76 at the distillate layer, 18 at the assertion layer and 7 at the chapter layer. ^s1
    - computation: `python tools/analysis/review_failed_verdicts.py` → `assertion 18, chapter 7, distillate 76, total 101`
- No recorded verdict was contradicts or not in the text. ^s2
    - computation: `python tools/analysis/review_contradictions.py` → `0`
- Among the recorded defects the most frequent category is modality drift with 32 cases, followed by scope mismatch with 19, a statement reaching into a neighbouring block with 18 and an unanchored detail with 17. ^s3
    - computation: `python tools/analysis/review_categories.py` → `modality drift 32, scope mismatch 19, neighbouring block 18, unanchored detail 17, overgeneralization 7, producer inference 5, distributive reading 1, unanchored evaluation 1, ordering claim 1`

- In the 2026-08-10 findings for chpollin/grounded-vault-paper, 96 first round verdicts fell below full support, 76 at the distillate layer, 16 at the assertion layer and four at the chapter layer. The five further reservations in the second round, two for assertions and three for the chapter, repeat keys already flagged in the first, matching on layer, document and anchor. The table records 31 cases of modality drift in round one and one in round two. ^s4
    - computation: `python tools/analysis/review_rounds.py` → `round 1 below full support 96 (distillate 76, assertion 16, chapter 4), modality drift 31 | round 2 below full support 5 (distillate 0, assertion 2, chapter 3), modality drift 1 | keys flagged in both rounds 5`

## Terms

- **Modality drift**: a source hedge such as may, should, broadly or usually disappears in the statement built on the source, which turns a recommendation or a possibility into a fact.
- **Neighbouring block**: the statement carries information that stands in the source next to the anchored block rather than inside it, so the anchor is too narrow for the statement.

## Open questions

- Does the same distribution of categories arise with a reviewer of a different model family than the producing agents?
- Does the absence of contradicts reflect the material or the review setup?

## Appraisal

The verdict table omits passing distillate reviews. Its categories were assigned retrospectively from reviewer explanations and may overlap in meaning. A second verdict for the same key can reflect a revision. The key alone cannot establish identity of wording. Producers and reviewers came from the same model family. This limits independence without quantifying any bias.

## Related

- [[20_distillates/data/review-runs-2026-08-10]]
