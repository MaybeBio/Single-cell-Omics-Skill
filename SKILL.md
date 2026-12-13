---
name: sc-omics
description: "Coding-first single-cell multi-omics reference. Use when writing or debugging scRNA-seq / CITE-seq / spatial / ATAC / AIRR pipelines in Python (scanpy, anndata, muon, scvi-tools, squidpy, scirpy) or R (Seurat, Bioconductor) — QC thresholds, normalization, clustering, annotation, integration, differential expression, trajectory, GRN/CCC, spatial, multimodal, large-scale data, with runnable templates and acceptance checks."
---

<!-- argument-hint: [stage, e.g. qc / integration / de / spatial / seurat] -->

# sc-omics — Coding-first Single-Cell Reference (v2)

Sources: Single-cell Best Practices (skeleton), Scanpy + AnnData + scvi-tools docs (Python), Seurat docs (R), six community tool catalogs, extended by spatial/ATAC/AIRR/multimodal material. 15 pipeline modules, runnable templates, API references.

## How to use

- **Stage lookup** — ask for `qc`, `integration`, `de`, `spatial`, `seurat`, etc.; read the matching `modules/mNN-*.md`.
- **Write code** — start from `templates/py/*.py` or `templates/r/*.R`, then adjust parameters against the module's decision rules.
- **Decide between tools** — `cheatsheet.md`; **reproduce a recipe** — `patterns.md`; **look up a function** — `reference/*.md`.
- Modules are self-contained: each has *When to use → Decisions → Python template → R template → Pitfalls → Acceptance checks → API*.

## Ten rules that prevent most failures

1. **Preserve raw counts first** — `layers["counts"]` / Seurat `counts` layer; every normalization writes elsewhere.
2. **QC per sample, permissively** — 5-MAD on counts/genes, chemistry-specific mito cap; re-assess after clustering.
3. **Doublets before integration** — scDblFinder/Scrublet per sample; multichain AIR cells are doublets.
4. **Condition DE = pseudobulk** — per-cell tests inflate p-values by pseudoreplication; need ≥3 replicates.
5. **Integration is a decision, not a default** — integrate batch, not condition; validate with batch-mixing + label conservation.
6. **Resolution is a dial** — sweep Leiden 0.1–1.5, annotate at the level markers resolve; subcluster mixed groups.
7. **Annotation needs two methods** — automated + marker dotplot; investigate disagreements.
8. **Trajectory needs a justified root** — pseudotime order is a hypothesis, not time.
9. **Spatial tier decides the pipeline** — spot data needs deconvolution; subcellular needs segmentation.
10. **Record versions and seeds** — scanpy/anndata/Seurat, reference DBs; fixed seeds for Leiden/UMAP/DE.

## Pipeline map

```
m01 data & IO → m02 QC/doublets → m03 normalize → m04 HVG/PCA
→ m05 cluster → m06 annotate → m07 integrate (if batch effect)
→ m08 DE/composition → m09 gene sets/perturbation
→ m10 trajectory → m11 GRN/CCC → m12 spatial → m13 CITE-seq/multimodal
→ m14 AIRR → m15 large-scale & ecosystem
```

## Module index

| # | Module | Covers |
|---|---|---|
| [m01](modules/m01_data_structures_io.md) | Data structures & IO | AnnData/Seurat objects, 10x, layers, zarr/h5ad |
| [m02](modules/m02_qc.md) | QC, ambient, doublets | MAD thresholds, mito, SoupX/CellBender, Scrublet |
| [m03](modules/m03_normalization.md) | Normalization | log1p, Pearson residuals, SCTransform, dsb/CLR |
| [m04](modules/m04_feature_selection_dimred.md) | HVG & dim reduction | HVG flavors, scaling, PCA, n_pcs |
| [m05](modules/m05_clustering.md) | Clustering | graph, Leiden sweep, subclustering |
| [m06](modules/m06_annotation.md) | Annotation | markers, rank_genes_groups, CellTypist/SingleR/Azimuth |
| [m07](modules/m07_integration.md) | Integration | Harmony, scVI/scANVI, Seurat IntegrateLayers, ingest/scArches |
| [m08](modules/m08_differential_expression.md) | DE & composition | pseudobulk DESeq2, FindMarkers, scCODA |
| [m09](modules/m09_gene_sets_perturbation.md) | Gene sets & perturbation | decoupler, fgsea, AUCell, Augur, scGen |
| [m10](modules/m10_trajectory.md) | Trajectory & velocity | PAGA, DPT, Palantir, Monocle3, scVelo |
| [m11](modules/m11_grn_cell_communication.md) | GRN & CCC | SCENIC, LIANA, NicheNet, CellChat |
| [m12](modules/m12_spatial.md) | Spatial | Visium/Xenium, squidpy, cell2location, RCTD |
| [m13](modules/m13_surface_protein_multimodal.md) | CITE-seq & multimodal | dsb/CLR, WNN, totalVI, MultiVI, PeakVI, GLUE |
| [m14](modules/m14_airr.md) | AIRR | scirpy, chain QC, clonotypes, Dandelion |
| [m15](modules/m15_scale_ecosystem.md) | Large scale | zarr/dask, AnnCollection, BPCells, sketch, rapids |

## Templates

Python (`templates/py/`): `01_qc_normalize.py`, `02_cluster_annotate.py`, `03_integrate.py`, `04_de_pseudobulk.py`, `05_spatial.py`, `06_citeseq.py`, `07_airr.py`, `08_trajectory.py`.

R (`templates/r/`): `01_qc_cluster.R`, `02_integrate.R`, `03_de_pseudobulk.R`, `04_spatial.R`, `05_multimodal.R`.

Each script takes CLI args, prints what it wrote, and encodes the module's defaults.

## References & appendices

- `reference/scanpy_api.md` — scanpy function index with key parameters.
- `reference/seurat_api.md` — Seurat v6 function index.
- `reference/anndata_io.md` — AnnData slots, formats, interop.
- `reference/scvi_api.md` — scVI/scANVI/totalVI/MultiVI/PeakVI/DestVI/CellAssign/SOLO APIs, DE, scArches.
- `appendix/a01_atac.md` — scATAC QC/LSI/ArchR/Signac/SnapATAC2.
- `appendix/a02_bulk_deconvolution.md` — bulk deconvolution.
- `appendix/a03_resources_troubleshooting.md` — atlases, benchmarks, symptom→fix table.
- `appendix/a04_tool_catalog.md` — per-stage tool map distilled from the six catalogs (full texts in `manuals/`).
- `cheatsheet.md`, `patterns.md`, `glossary.md`.

## Ecosystem choice

| Situation | Choose |
|---|---|
| New project, ML/large-scale | Python: scanpy + anndata + muon + scvi-tools + squidpy |
| Seurat-trained team, WNN/Azimuth | R: Seurat v6 + Bioconductor |
| Both | Python preprocessing, h5ad ⇄ anndataR/zellkonverter for R methods |

## Scope & limits

- Targets **10x-style droplet data** and common spatial/multimodal assays; plate-based/smart-seq need depth-aware adjustments.
- Templates are **syntactically complete starting points, not tested end-to-end in this environment** (no scanpy/Seurat runtime here); validate on a small subset first.
- Thresholds are defaults, not laws: chemistry, tissue, and organism change them.
- For API details beyond the quick references, consult the mirrored docs in `manuals/` (scanpy, anndata, seurat, sc-best-practices).
