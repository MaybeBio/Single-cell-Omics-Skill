# Module 04 — Feature Selection & Dimensionality Reduction

## When to use

After normalization, before neighbors/clustering/integration: select informative genes, scale, run PCA, choose the number of components.

## Decisions

- **HVG method**: `seurat_v3` (on raw counts, batch-aware) is the safe default; `cell_ranger` for 10x-like data; `pearson_residuals` when using residual normalization; `deviance` for well-behaved alternatives. R: `vst` (or SCT's built-in selection).
- **Batch-aware HVG**: pass `batch_key` so genes variable only in one batch aren't over-weighted.
- **Scale only the HVG** and only for PCA; cap values (`max_value=10`) to stop outliers dominating.
- **n_pcs**: 30–50 is a good default; use the elbow/variance-ratio plot. Slight overestimation is safer than underestimation.
- **Regress out** only known technical covariates (mito%, cell cycle); avoid regressing biology.
- For integration, compute PCA **after** merging/splitting layers (R) or on the merged object with batch key (Python).

## Python template (scanpy)

```python
import scanpy as sc

sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat_v3",
                            layer="counts", batch_key="sample")
sc.pl.highly_variable_genes(adata)

# scale HVG only (dense; keep raw elsewhere)
adata_hvg = adata[:, adata.var.highly_variable].copy()
sc.pp.scale(adata_hvg, max_value=10)
sc.tl.pca(adata_hvg, n_comps=50, svd_solver="arpack")
sc.pl.pca_variance_ratio(adata_hvg, n_pcs=50, log=True)

# copy PCA back onto the full object
adata.obsm["X_pca"] = adata_hvg.obsm["X_pca"]
adata.uns["pca"] = adata_hvg.uns["pca"]
adata.varm["PCs"] = adata_hvg.varm["PCs"]
```

## R template (Seurat)

```r
obj <- FindVariableFeatures(obj, selection.method = "vst", nfeatures = 2000)
VariableFeaturePlot(obj)

obj <- ScaleData(obj, features = VariableFeatures(obj), vars.to.regress = "percent.mt")
obj <- RunPCA(obj, features = VariableFeatures(obj), npcs = 50)
ElbowPlot(obj, ndims = 50)
DimHeatmap(obj, dims = 1:10, cells = 500, balanced = TRUE)
```

## Data experience / pitfalls

- Selecting HVG on normalized `X` with `flavor="seurat_v3"` is wrong — that flavor expects counts; use `layer="counts"`.
- Scaling the full matrix is memory-expensive and unnecessary; scale HVG only.
- PCA on unscaled data is dominated by highly expressed genes.
- PC1 sometimes encodes depth/chemistry: inspect `sc.pl.pca(color=["pct_counts_mt","sample"])`.
- In Seurat v5, `ScaleData` on split layers is per-layer; for integration run the standard workflow before `IntegrateLayers`.
- `npcs` must be ≥ the `dims` used later (`FindNeighbors(dims=1:30)` needs 30 PCs).

## Acceptance checks

- [ ] HVG count as expected (default 2000) and marker genes present in the list.
- [ ] PCA variance-ratio elbow identifiable; chosen `n_pcs` recorded.
- [ ] PC1/PC2 plots show no single batch/QC metric driving the whole manifold.
- [ ] `varm["PCs"]` / `Loadings` available for downstream.

## API quick reference

Python: `sc.pp.highly_variable_genes`, `sc.pp.scale`, `sc.tl.pca`, `sc.pl.pca_variance_ratio`, `sc.pl.highly_variable_genes`.
R: `FindVariableFeatures`, `VariableFeaturePlot`, `ScaleData`, `RunPCA`, `ElbowPlot`, `DimHeatmap`, `JackStraw` (optional).

## Connects to

- m05 clustering, m07 integration, m15 scale (incremental PCA for out-of-core).
