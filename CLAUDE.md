# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A standalone knowledge base combining three layers:

1. **Source material** (`sc-best-practices/`) — a read-only snapshot of the "Single-cell best practices" book (theislab/single-cell-best-practices, v0.2.0, 2026-06-11), the published companion to Heumos, Schaar, Lance et al., *Nat Rev Genet* (2023), https://doi.org/10.1038/s41576-023-00586-w.
2. **Tool documentation** (`manuals/`) — six curated tool catalogs (seandavi/awesome-single-cell, mdozmorov/sc{RNA,ATAC,HiC}-notes, crazyhottommy/{scRNA-seq,spatial_omics}) plus full numbered mirrors of four official doc sites (Seurat 300, sc-best-practices 53, Scanpy 310, AnnData 193 pages).
3. **Distilled skill** (root-level `SKILL.md` + `modules/` + `templates/` + `reference/` + `appendix/` + `glossary.md` + `patterns.md` + `cheatsheet.md`) — a coding-first agent skill: 15 pipeline-stage modules, runnable Python/R templates, and API quick references.

This is a git repository, but has no build system, no tests, no dependency files, and no environment yml. The notebooks in `sc-best-practices/` reference datasets loaded via `lamindb` that are not in this snapshot, so they cannot be executed here. The distilled skill files are reference content to be consulted, not executed.

## Layout

### Distilled skill (root level, v2)

**The repository root is the skill directory** (`SKILL.md` at root). v2 is coding-first; v1 was released and lives in git history/release assets, not in the working tree.

| Path | Purpose |
|---|---|
| `SKILL.md` | v2 entry: pipeline map, 10 failure-prevention rules, module index |
| `modules/m01–m15.md` | Per-stage: decisions → Python template → R template → pitfalls → acceptance checks → source-level parameter tables → API |
| `templates/{py,r}/` | Runnable stage scripts with CLI args (8 Python, 5 R) |
| `reference/` | scanpy / Seurat / AnnData API quick references |
| `appendix/` | a01 ATAC, a02 bulk deconvolution, a03 atlases/benchmarks/troubleshooting, a04 tool catalog |
| `cheatsheet.md` / `patterns.md` / `glossary.md` | Decision rules, reusable recipes, terms |

### Curated docs & catalogs (`manuals/`)

Full-text, numbered markdown mirrors of four official documentation sites, produced by `tools/fetch_web_docs.py` and health-checked by `tools/verify_manuals.py`:

| Folder | Source | Pages |
|---|---|---|
| `manuals/seurat/` | satijalab.org/seurat | 300 |
| `manuals/sc-best-practices/` | sc-best-practices.org | 53 |
| `manuals/scanpy/` | scanpy.scverse.org/en/stable | 310 |
| `manuals/anndata/` | anndata.scverse.org/en/stable | 193 |

Plus six community tool catalogs (full text, not summarized): `manuals/seandavi_awesome-single-cell_README.md`, `manuals/scRNA-seq/{mdozmorov,crazyhottommy}_*.md`, `manuals/scATAC-seq/`, `manuals/scHiC/`, `manuals/spatial_omics/`.

Each mirrored folder holds `NNN_<slug>.md` (title + `> Source: <url>` + body), `_INDEX.md`, `_MANIFEST.tsv`, `_SITEMAP.tsv`, and the provenance file (`_sitemap.xml` or `_searchindex.js`). `manuals/README.md` is the generated overview. Refresh with `python3 tools/fetch_web_docs.py <site>` (idempotent, falls back to `mdcli` when Cloudflare blocks urllib), then re-check with `python3 tools/verify_manuals.py`.

### Source material (`sc-best-practices/`)
16 numbered chapter directories following a typical single-cell analysis workflow — raw input first, multimodal downstream analyses later:

| # | Directory | Scope |
|---|---|---|
| 1 | `1-Introduction` | prior art, scRNA-seq overview, raw data processing (FASTQ→count matrix), AnnData/MuData, interoperability, RAPIDS-singlecell (GPU) |
| 2 | `2-Preprocessing_and_visualization` | QC, normalization, feature selection, dimensionality reduction |
| 3 | `3-Identifying_cellular_structure` | clustering, annotation, integration |
| 4 | `4-Inferring_trajectories` | pseudotime, RNA velocity, lineage tracing |
| 5 | `5-Dealing_with_conditions` | DGE, compositional analysis, GSEA, perturbation modeling |
| 6 | `6-Modeling_mechanisms` | gene regulatory networks, cell-cell communication |
| 7 | `7-Deconvolution` | bulk deconvolution |
| 8 | `8-Chromatin_Accessibility` | scATAC-seq intro, QC, GRNs |
| 9 | `9-Spatial_omics` | neighborhoods, domains, spatially variable genes, deconvolution, imputation |
| 10 | `10-Surface_protein` | CITE-seq: QC, normalization, doublets, dim red, batch correction, annotation |
| 11 | `11-Adaptive_immune_receptor_repertoire` | AIRR profiling, clonotypes, specificity, multimodal |
| 12 | `12-Multimodal_integration` | paired and advanced integration |
| 13 | `13-Outlook` | forward-looking notes |
| 14 | `14-Acknowledgements` | credits |
| 15 | `15-Glossary` | term definitions (good entry point for concept→chapter lookup) |
| 16 | `16-Changelog` | v0.1.0 (2023-11-14) → v0.2.0 (2026-06-11) diff |

Files within each source chapter are named `<NN>_<topic>.ipynb` or `.md`. The two-digit prefix is **global across the book** (01–49), so a file number uniquely identifies a file regardless of which chapter it lives in.

The distilled skill uses stage modules `modules/m01-…` to `m15-…` plus templates/reference/appendix, independent of the Jupyter Book notebooks. Module content derives from the book (skeleton), the official scanpy/anndata/Seurat docs, and the six tool catalogs.

## What is missing from this snapshot

Only chapter content files are present. The following upstream-book assets are **not** here, so directives that reference them will look broken — treat this as expected, not a bug:

- `_static/` — images, figures, and `default_text_env_setup.md` that chapters `{include}`. All `:::{figure-md}` blocks and `{include} ../_static/...` directives will not render.
- `references.bib` — every `{cite}`key`` has no resolvable target here.
- Per-chapter `*.yml` environment files (referenced via `{literalinclude}` inside env-setup dropdowns).
- Build config (`_config.yml`, `_toc.yml`, `Makefile`) — this cannot be built with `jupyter-book` as-is.

## Content format

Files use **MyST markdown** with Jupyter Book directives. Notebooks (`.ipynb`) hold the same prose in markdown cells plus executable Python in code cells. Common directives you will encounter:

- ` ```{dropdown}` / ` ```{admonition}` / ` ```{tab-set}` — collapsible callouts and tabbed content
- ` ```{glossary}` — term definitions rendered into `15-Glossary/48_glossary.md`
- ` ```{bibliography}` — per-chapter reference list (filtered by `docname in docnames`)
- ` {term}`Term`` / ` {ref}` / ` {numref}` / ` {cite}`key`` — inline cross-references
- `(label-id)=` — anchor that other files link to via `{ref}`label-id``
- ` :::figure-md` / ` :::card` — block-level containers

Each chapter opens with a "Key takeaways" dropdown and an "Environment setup" dropdown; the takeaways dropdown is the fastest way to extract a chapter's headline recommendations.

When editing `.md` files, preserve these directives verbatim — they are not arbitrary text. When editing `.ipynb` files, edit existing markdown/source cells only; do not add or remove cells unless asked.

## Working in this repo

There is no build, lint, test, or run step. Verify edits by reading the file back, not by executing it. Do not attempt to install scanpy/anndata/pertpy/etc. to "run" the notebooks — they reference datasets loaded via `lamindb` that are not in this snapshot.

### Two lookup paths

When a user asks a single-cell question, choose the right layer:

- **Fast lookup / decision rules / code patterns** → check the skill first: `SKILL.md` (pipeline map + module index), `modules/mNN-*.md` (decisions + Python/R templates + parameter tables), `cheatsheet.md`, `patterns.md`, `glossary.md`, `templates/{py,r}/`.
- **Deep reasoning / verbatim quotes / full context** → go to source: `sc-best-practices/<chapter>/<NN>_<topic>.ipynb` or `.md`. Each source chapter opens with a "Key takeaways" dropdown — the fastest way to extract headline recommendations.

The glossary at `sc-best-practices/15-Glossary/48_glossary.md` is a useful index for the source book: look up a term there to find which chapter discusses it in depth. The prior-art chapter at `sc-best-practices/1-Introduction/01_prior_art.md` contrasts this book with Bioconductor OSCA/OSTA and the Lücken & Theis 2019 tutorial — useful when a user asks how this book's recommendations differ from other guides.

When a user asks for "the best practice for X", find the matching stage module in `modules/`, then cross-reference the source chapter in `manuals/sc-best-practices/` (Key Takeaways + recommendations) and the API details in `manuals/{scanpy,anndata,seurat}/`.
