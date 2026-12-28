# PROV-DM entity worked example

Human entry point of this vault. What this vault produces and on what topic is stated in the purpose section of [[knowledge/specification]]. Every load-bearing statement here is anchored to its source material, and the checking state of every document is readable in its frontmatter.

## The chain

```
00_sources → 10_markdown → 20_distillates → 30_assertions → 40_output
```

`00_sources/` holds the originals as they arrived, and `10_markdown/` their Markdown representations with the block anchors that every layer above binds to. The layer rules are set out in [[knowledge/schema]] § Layer model, the handling of originals in [[knowledge/operations]] § Acquire.

## Read the output

Read [[40_output/01-entity-definition]]. Its footnote leads to [[30_assertions/prov-entity-definition]] and then to [[20_distillates/documents/prov-entity#^s1]]. Which aspects of the entity must be fixed? Compare the wording with the source excerpt before deciding what the definition allows.

## Explore the knowledge

- [[30_assertions/MOC-Provenance]]

## Understand the machine room

- [[knowledge/index]] for navigation and terminology.
- [[knowledge/state]] for the source inventory and the chapter register.
- [[knowledge/journal]] for why things are the way they are.

## How to read a status

What each status means is defined under status ladder in [[knowledge/index]] § Terminology, and which check sets it in [[knowledge/operations]] § Check.
