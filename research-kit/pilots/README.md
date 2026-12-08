# Pilot sets

Fixed page lists and reference lists for the extraction pilot gate ([METHOD-v2.md](../METHOD-v2.md), section 10). Re-run a gate on the same set whenever the model, the brief or the wrapper changes, so results stay comparable.

| Set | Pages | Reference list | First used |
|---|---|---|---|
| `meta-dev-10/` | 10 Meta developer pages (`urls.txt`) | 42 high-value facts (`reference.tsv`), written by Claude before the Gemini run, from the Haiku facts | 8 December 2026, pilot 1 |

How to re-run: build batches with `make_batches.py --urls <set>/urls.txt`, extract with `gem_batches.py`, check with `wave.py post`, then `compare_facts.py <name>=<facts dir> --pages <set>/urls.txt --ref <set>/reference.tsv`. The pages must be in the corpus you pass to `make_batches.py` and `wave.py post`.
