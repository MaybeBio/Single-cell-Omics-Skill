# Module 03 — Normalization & Variance Stabilization

## When to use

After QC. Choose the representation that downstream steps consume: log-normalized `X` for visualization/DE, Pearson residuals or SCT for variance stabilization, CLR/dsb for ADT.

## Decisions

- **Default RNA**: `normalize_total(target_sum=1e4)` → `log1p`; keep raw in `layers["counts"]`.
- **Variance-stabilized alternative**: analytic Pearson residuals (`sc.experimental.pp`, Lause 2021) or Seurat `SCTransform` (v2 flavor). Use when depth/mean-variance confounds matter; output is dense → subset HVG first.
- **DE**: pseudobulk counts + DESeq2 is the reference; scran size factors are a valid alternative for per-cell DE.
- **ADT**: `dsb` (empty droplets + isotype controls) > `CLR` > plain log. Never log-normalize ADT like RNA.
- **ATAC**: TF-IDF + LSI, not log-normalization.
- **Do not** scale before HVG/clustering selection; `scale` for PCA only.

## Python template (scanpy)

```python
import scanpy as sc
adata.layers["counts"] = adata.X.copy()

# log-normalize (visualization, DE, clustering)
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.layers["lognorm"] = adata.X.copy()

# variance-stabilized alternative (Pearson residuals, dense!)
hvg = adata.var_names  # subset to HVG first in practice
adata_p = adata[:, hvg].copy()
sc.experimental.pp.normalize_pearson_residuals(adata_p)

# ADT (loaded as a separate AnnData with raw counts)
import muon as mu
mu.prot.pp.dsb(mdata, mdata_raw, isotype_controls=["IgG1", "IgG2a"])
```

## R template (Seurat)

```r
# log-normalize
obj <- NormalizeData(obj, normalization.method = "LogNormalize", scale.factor = 1e4)

# SCTransform v2 (replaces NormalizeData/FindVariableFeatures/ScaleData)
obj <- SCTransform(obj, vst.flavor = "v2", vars.to.regress = "percent.mt", verbose = FALSE)

# ADT (multi-assay object)
obj <- NormalizeData(obj, assay = "ADT", normalization.method = "CLR")
```

## Data experience / pitfalls

- `target_sum` matters for cross-sample comparability: use the same value everywhere; 1e4 is CP10K, 1e6 is CPM.
- Log-normalization inflates variance for highly expressed genes; HVG selection may then pick housekeeping genes — check `highly_variable_genes` plot.
- Pearson residuals output is **dense**; on 1M cells, subset to 2–3k HVG before calling it, and tune `chunksize`.
- SCTransform stores corrected counts in `SCT` assay; `FindMarkers` defaults to the active assay — set `DefaultAssay(obj) <- "SCT"` deliberately.
- dsb needs raw (unfiltered) droplets and isotype controls; without them CLR is the fallback, not "equivalent".
- Never re-normalize an already normalized matrix; re-load from `layers["counts"]`.

## Acceptance checks

- [ ] Raw counts intact in `layers["counts"]` / `counts` layer.
- [ ] Library-size distribution of normalized `X` is flat (no depth trend in PCA).
- [ ] ADT normalized by dsb/CLR only; isotype controls excluded from downstream.
- [ ] Pearson-residual / SCT run recorded in `uns`/`misc` with parameters.

## API quick reference

Python: `sc.pp.normalize_total`, `sc.pp.log1p`, `sc.pp.scale`, `sc.experimental.pp.normalize_pearson_residuals`, `mu.prot.pp.dsb`, `mu.prot.pp.clr`.
R: `NormalizeData`, `SCTransform`, `GetResidual`, `PercentageFeatureSet`, `NormalizeData(method="CLR")`.

## Connects to

- m04 HVG/PCA, m08 DE (pseudobulk counts), m13 ADT normalization.
