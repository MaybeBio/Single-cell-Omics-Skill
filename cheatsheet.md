# Cheatsheet — Decisions, Thresholds, Defaults

## Standard pipeline (pick one ecosystem)

```
load → QC(per sample) → doublets → normalize → HVG → PCA
→ [integrate] → neighbors → cluster(sweep) → annotate
→ DE(pseudobulk) / composition → downstream (trajectory/GRN/CCC/spatial)
```

## Thresholds

| Metric | Default | Notes |
|---|---|---|
| min genes/cell | 100–200 | permissive first |
| min cells/gene | 3 | before HVG |
| pct mito | 5–10% (v3), ≤20% (v2) | chemistry-specific |
| MAD filter | 5 MAD counts/genes, 3 MAD mito | per sample |
| doublet rate expected | 5–15% | 10x |
| HVG | 2000 | batch-aware |
| n_pcs | 30–50 | overestimate > underestimate |
| neighbors | 15 | 10–30 |
| Leiden res | 0.1 coarse / 0.4–0.6 types / 1.0+ sub | sweep |
| DE reps | ≥3/condition | <3 = descriptive |
| min cells per pseudobulk group | ≥10 | else merge/drop |
| LSI components | 2:30 (drop 1) | ATAC |
| Pearson residuals | theta=100, clip=±√n | dense output |

## Method pickers

| Question | Pick |
|---|---|
| Condition DE | pseudobulk + DESeq2 |
| Cell identity DE | Wilcoxon per-cell |
| Proportions | scCODA / propeller |
| Fast integration | Harmony |
| Counts integration, GPU | scVI/scANVI |
| Semi-supervised labels | scANVI (`from_scvi_model`) |
| RNA+ADT (deep model) | totalVI |
| RNA+ATAC (deep model) | MultiVI |
| Model-based DE | `model.differential_expression(groupby=)` |
| Reference → query | ingest / scArches / MapQuery |
| Paired RNA+ADT | totalVI / WNN |
| Unpaired RNA+ATAC | GLUE |
| Linear trajectory | DPT |
| Branching | Palantir / Monocle3 |
| Direction from splicing | scVelo dynamical |
| GRN | SCENIC (+SCENIC+ multiome) |
| L-R plausibility | LIANA / CellPhoneDB |
| Ligand function | NicheNet |
| Spot spatial | cell2location / RCTD |
| Large data | zarr+dask / BPCells+sketch |

## Ecosystem translation

| Task | scanpy | Seurat |
|---|---|---|
| normalize | `normalize_total`+`log1p` | `NormalizeData` / `SCTransform` |
| HVG | `highly_variable_genes` | `FindVariableFeatures` |
| PCA | `tl.pca` | `RunPCA` |
| neighbor | `pp.neighbors` | `FindNeighbors` |
| cluster | `tl.leiden(flavor="igraph")` | `FindClusters(algorithm=4)` |
| markers | `rank_genes_groups` | `FindAllMarkers` |
| integration | `harmony_integrate` / scVI | `IntegrateLayers` |
| pseudobulk | `dc.pp.pseudobulk` | `AggregateExpression` |
| DE | PyDESeq2 | `FindMarkers(test.use="DESeq2")` |

## Red flags → fix

| Signal | Cause | Action |
|---|---|---|
| clusters by donor | no integration | m07 |
| one gene set everywhere | ambient RNA | CellBender/SoupX |
| p ≈ 1e-300 | pseudoreplication | pseudobulk |
| PC1 = depth | wrong normalization | m03/m04 |
| tiny clusters | doublets/over-clustering | m02/m05 |
| annotation all unknown | ontology mismatch | markers/m06 |
| disconnected trajectory | graph components | m10 |
| OOM | in-memory pipeline | m15 |
| Seurat DE fails | layers not joined | `JoinLayers` |
