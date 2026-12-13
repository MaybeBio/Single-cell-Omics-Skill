# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A coding-first single-cell multi-omics **agent skill plus its documentation corpus**. There is no build system, no tests, and no dependency files; everything is reference content.

Three layers:

1. **Skill (repository root)** — `SKILL.md` + `modules/` + `templates/` + `reference/` + `appendix/` + `glossary.md` / `patterns.md` / `cheatsheet.md`. This is version 2; v1 (chapter-style) was released and is not in the working tree.
2. **Documentation corpus (`manuals/`)** — numbered markdown mirrors of five official doc sites (Seurat 300, sc-best-practices 53, Scanpy 310, AnnData 193, scvi-tools 366 pages) plus six community tool catalogs (seandavi, mdozmorov scRNA/scATAC/scHiC, crazyhottommy scRNA/spatial).
3. **Tooling (`tools/`)** — scripts that fetch/refresh the mirrors, verify them, and regenerate `manuals/README.md`.

The mirrored pages are read-only snapshots: their code examples reference datasets that are not included, so they cannot be executed here.

## Layout

### Skill (root)

| Path | Purpose |
|---|---|
| `SKILL.md` | Entry: pipeline map, 10 failure-prevention rules, module index |
| `modules/m01–m15.md` | Per stage: when to use → decisions → Python template → R template → pitfalls → acceptance checks → source-level parameter tables → API |
| `templates/py/` (8) | Runnable Python scripts (scanpy/anndata), CLI args, recommended defaults |
| `templates/r/` (5) | Runnable R scripts (Seurat v6) |
| `reference/` | `scanpy_api.md`, `seurat_api.md`, `anndata_io.md` |
| `appendix/` | `a01_atac`, `a02_bulk_deconvolution`, `a03_resources_troubleshooting`, `a04_tool_catalog` |
| `cheatsheet.md` / `patterns.md` / `glossary.md` | Decision rules, recipes, terms |
| `provenance.json` | Source fingerprints from the generation run |

Module numbering maps to the analysis pipeline: m01 data/IO → m02 QC → m03 normalization → m04 HVG/dimred → m05 clustering → m06 annotation → m07 integration → m08 DE/composition → m09 gene sets/perturbation → m10 trajectory → m11 GRN/CCC → m12 spatial → m13 CITE-seq/multimodal → m14 AIRR → m15 scale/ecosystem.

### Documentation mirrors (`manuals/`)

| Folder | Source | Pages |
|---|---|---|
| `manuals/seurat/` | satijalab.org/seurat | 300 |
| `manuals/sc-best-practices/` | sc-best-practices.org | 53 |
| `manuals/scanpy/` | scanpy.scverse.org/en/stable | 310 |
| `manuals/anndata/` | anndata.scverse.org/en/stable | 193 |
| `manuals/scvi-tools/` | docs.scvi-tools.org/en/stable | 366 |

Each mirrored folder holds `NNN_<slug>.md` (title + `> Source: <url>` + body), `_INDEX.md`, `_MANIFEST.tsv`, `_SITEMAP.tsv`, and provenance (`_sitemap.xml` or `_searchindex.js`). Community catalogs sit beside them: `seandavi_awesome-single-cell_README.md`, `scRNA-seq/` (2), `scATAC-seq/`, `scHiC/`, `spatial_omics/`.

Refresh: `python3 tools/fetch_web_docs.py <site>` (idempotent; falls back to `mdcli` when Cloudflare blocks urllib). Verify: `python3 tools/verify_manuals.py`. Regenerate overview: `python3 tools/make_new_readme.py`.

Do not hand-edit mirrored files; re-fetch instead.

## Working in this repo

- Verify edits by reading the file back; nothing here is executable end-to-end (no scanpy/Seurat runtime, no datasets).
- Python/R templates should at least stay syntactically valid: `python3 -m py_compile <file>` and `Rscript -e "parse('<file>')"`.
- Keep module structure consistent: 9 `##` sections in each `modules/mNN-*.md`.
- Markdown hygiene matters: blank line after every heading, between pattern blocks, and between glossary entries; never rely on single newlines for separate lines.

### Lookup paths

- **Fast lookup / decisions / code** → `SKILL.md` → `modules/mNN-*.md` → `templates/` → `cheatsheet.md` / `patterns.md`.
- **API detail** → `reference/*.md`, then the relevant `manuals/<site>/` page.
- **Tool alternatives** → `appendix/a04_tool_catalog.md`, then the full catalogs in `manuals/`.
- **Depth / recommendations** → `manuals/sc-best-practices/` (the book's rendered pages).
