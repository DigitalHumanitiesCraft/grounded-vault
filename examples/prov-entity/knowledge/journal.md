---
title: Journal
project:
  name: "PROV-DM entity worked example"
  repository: "https://github.com/DigitalHumanitiesCraft/grounded-vault/tree/main/examples/prov-entity"
method:
  name: Promptotyping
  url: https://dhcraft.org/Promptotyping/
status: draft
language: en
created: "2026-10-03"
updated: "2026-12-26"
related: [specification, state]
---

# Journal

Chronological decision history of the vault, append-only, newest entry last. Content documents carry only current state, and the reasoning that led there lives here. An entry records a decision, a rejected alternative with the reason, or a calibration result of a check mechanism.

## Entry format

```markdown
## <date>, <one-line subject>

<What was decided or found, why, and what it replaces. Link the affected
documents. Two to ten sentences.>
```

## 2026-10-03, vault instantiated

Instantiated from the Grounded Vault template (https://github.com/DigitalHumanitiesCraft/grounded-vault) into https://github.com/DigitalHumanitiesCraft/grounded-vault/tree/main/examples/prov-entity. Parameters recorded in [[knowledge/specification]].

## 2026-10-03, bounded public source

The example retains only the entity definition selected from the dated W3C Recommendation. The original copyright notice, status and source URL accompany the excerpt. Source material retains W3C document terms, while authored example prose uses CC BY 4.0. Content starts at grounded with no fabricated review records.

## 2026-10-03, recorded machine review

A fresh-context Codex subagent judged only the exported source and assertion prompts and returned fully-supporting verdicts. The original results and prompt hashes are preserved in `checks/review-2026-10-03.jsonl`, and the review tool booked them after matching the current pairs. Clean validation was recorded before the distillate, assertion and chapter advanced to validated. Model-family independence was not established, and human verification remains unperformed.

## 2026-10-04, governance copies held equal to the root

The copies of index, schema and operations are refreshed from the root and from now on held equal to it by `tests/test_instances.py`, so that a rule change at the root fails the suite until the copies follow. The example gains an action layer `CLAUDE.md` derived from the root one, with the template-only routing rows removed and the harness rules filled.

## 2026-12-26, knowledge curation against project and independent review

A Promptotyping curate pass (against the project plus an independent read-only review subagent, not grounded against outside sources) corrected `HOME.md` so checking state is attributed to document frontmatter rather than individual statements, updated `knowledge/state.md` to name the `uv run python tools/inventory.py examples/prov-entity --write` command, aligned frontmatter `updated` dates and synced the invariant knowledge copies from the root.
