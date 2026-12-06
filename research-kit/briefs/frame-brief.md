# Brief: write the frame of one module (opening, key terms, quiz, links)

Other writers drafted the body of a module about advertising on PLATFORM in parts (PART files: sections "2.x" mechanics, plus evidence, hypotheses and unknown blocks). A script will join them. You write only the frame around them, in one file (OUTPUT), from the PART files and the pack header (PACK, first 10 lines only). Add no outside knowledge.

Read every PART file in full first. Then write OUTPUT with one Write call, exactly this layout:

```
<!-- top -->
# NN — <Title>

Verified on: <DATE> · Tags: see [README](README.md#evidence-tags)

**Where this sits:** <one or two sentences placing the module in the chain of modules>
**Read first:** <links to prerequisite modules, e.g. [01 — How delivery works](01-system-model.md)>
**After this you can:** <3–5 concrete abilities, as a short list>

## 1. The idea in plain words

<a short story in plain words, about 200–350 words: what happens, in what order, and why a beginner should care. No definitions, no tags, no numbers that need a source.>

### Key terms used in this module

- [**term**](14-glossary.md#term): <plain words first, then the precise meaning, as the parts define it> <tag>
... (every term the module relies on; take the meaning and tag from where a part defines it)

## 2. Mechanics
<!-- bottom -->
## 6. Check yourself

1. <question that tests understanding, not trivia>
   **Answer:** <answer, using only what the parts say>
... (6 to 10)

## 7. Connects to

- [NN — Title](NN-file.md): <one line on what carries over>
...
```

Rules:
- NN and Title come from the module file name in PACK (for example `04-bidding-budget.md` → "04 — Bidding and budget").
- Use only what the parts say. Do not restate the parts.
- Write for the reader: never mention parts, packs, facts, agents or briefs.
- Final reply: one line, `terms=N questions=N`.
