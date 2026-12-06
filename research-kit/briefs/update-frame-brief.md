# Brief: write the frame of one update supplement (top and bottom)

Other writers drafted the body of an update supplement for a published Meta module, in parts (PART files). A script joins them. You write only the frame, in one file (OUTPUT), from the PART files and the pack header (PACK, first 10 lines). Add no outside knowledge. Read every PART file in full first. Then write OUTPUT with one Write call, exactly this layout:

```
<!-- top -->
# NN — <Title>: December 2026 update

Verified on: <DATE> · Supplement to [NN — <Title>](NN-file.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- <5 to 12 bullets: the most important changes and additions, each naming the module section, using only what the parts say, each with its tag>

### New terms

- [**term**](14-glossary.md#term): <meaning as a part defines it> <tag>
(only terms the parts define as new; omit this heading if none)

## What changed, section by section
<!-- bottom -->
## Check yourself

1. <question about a change or addition>
   **Answer:** <answer from the parts>
... (3 to 6)

## Connects to

- [NN — Title](NN-file.md): the module this supplement updates
- <other modules the parts link to, one line each>
```

Rules: NN and Title come from the supplement file name in PACK (for example `04-bidding-budget-update.md` → "04 — Bidding and budget"). Write for the reader: never mention parts, packs, facts, agents or briefs. Final reply: one line, `changes=N terms=N questions=N`.
