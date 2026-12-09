---
title: Specification
project:
  name: "{{PROJECT_NAME}}"
  repository: "{{REPOSITORY}}"
method:
  name: Promptotyping
  url: https://dhcraft.org/Promptotyping/
status: draft
language: en
created: "{{DATE}}"
updated: "{{DATE}}"
related: [index, schema, operations]
---

# Specification

Purpose, parameters and settled decisions are what this vault instance decided. The invariant architecture (layer model, anchor mechanics, check contracts, status progression) lives in [[knowledge/schema]] and [[knowledge/operations]].

## Purpose

<!-- One paragraph, whose first sentence names the overall topic of the vault, meaning
     what output this vault produces, on what, for whom and under which evidence obligation. -->

{{PURPOSE}}

## Parameters

| Parameter | Value |
|---|---|
| Controlled topic set | {{TOPICS}} <!-- becomes the MOC set in 30_assertions/ --> |
| Active source types | {{SOURCE_TYPES}} <!-- document, publication, data --> |
| Output genre | {{GENRE}} <!-- strategy, proposal, report, scholarly synthesis; one row per output where the vault serves several --> |
| Chapter register | see [[knowledge/state]] |
| Working language of content | {{LANGUAGE}} |
| Verification role | {{VERIFICATION_ROLE}} <!-- role and institution --> |
| Validation mechanism | `tools/validate.py` |
| Machine review mechanism | {{REVIEW_MECHANISM}} <!-- reviewer model and pairing tooling --> |

## Style sheet

<!-- Rules for the output prose, covering register, citation display and terminology choices. A further output states under its own heading only where it differs from this style sheet. -->

{{STYLE_SHEET}}

## Template licensing

The maintained template follows the author's standing publication instruction. Code in `tools/`, `tests/` and executable example files is provided under the MIT license in `LICENSE-MIT`. Authored documentation and teaching material remain under CC BY 4.0 in `LICENSE`. Source excerpts and other third-party research material retain the terms recorded with each source. Earlier CC BY grants remain available for previously published versions.

## Settled decisions

<!-- One line per decision with date. The reasoning behind each lives in the journal. -->

- {{DATE}}: Vault instantiated from the Grounded Vault template.
