# Module 02 — Quality Control, Ambient RNA & Doublets

## When to use

Immediately after loading counts, **per sample**. Goal: remove empty droplets, dying cells, doublets and ambient contamination without deleting real biology (plasma cells, erythroid, large cells).

## Decisions

- Compute QC **per sample**, not on the merged object — thresholds vary by library chemistry and depth.
- **MAD-based filtering** is the default: flag `log1p_total_counts`, `log1p_n_genes`, `pct_counts_mt` at 5 MAD (3 MAD + hard cap for mito).
- Start **permissive** (`min_genes=100–200`, `min_cells=3`), cluster, then re-inspect QC on the UMAP and remove bad clusters.
- Mito threshold is **organism/chemistry specific**: ~5–10% for 10x v3 PBMC, up to 20% for v2; never use one global number.
- **Doublets**: scDblFinder (R) is the default; Scrublet (Python) is acceptable; run per sample, before integration.
- **Ambient RNA**: CellBender (GPU) or SoupX (fast) when contamination is visible; 10% is common for PBMC.
- Do **not** filter on total counts for ADT (protein abundance ≠ quality).

## Python template (scanpy)

```python
import scanpy as sc, numpy as np

adata.var["mt"] = adata.var_names.str.startswith("MT-")   # mouse: "mt-"
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], percent_top=None, log1p=True, inplace=True)

# per-sample MAD filter
def mad_flag(s, nmads=5):
    med = s.median(); mad = (s - med).abs().median()
    return (s < med - nmads*1.4826*mad) | (s > med + nmads*1.4826*mad)

adata.obs["qc_fail"] = (
    mad_flag(adata.obs["log1p_total_counts"])
    | mad_flag(adata.obs["log1p_n_genes_by_counts"])
)
adata.obs["qc_fail"] |= adata.obs["pct_counts_mt"] > 8          # hard cap
print(adata.obs["qc_fail"].mean())
adata = adata[~adata.obs["qc_fail"]].copy()
sc.pp.filter_genes(adata, min_cells=3)

# doublets (simulation-based)
sc.pp.scrublet(adata, batch_key="sample")
adata = adata[~adata.obs["predicted_doublet"]].copy()
```

## R template (Seurat)

```r
obj[["percent.mt"]] <- PercentageFeatureSet(obj, pattern = "^MT-")

# per-object MAD filtering (repeat per sample, then merge)
qc <- obj$nFeature_RNA
med <- median(qc); mad <- mad(qc)
keep <- qc > med - 5*mad & qc < med + 5*mad & obj$percent.mt < 8
obj <- subset(obj, cells = colnames(obj)[keep])

# doublets
library(scDblFinder)
sce <- scDblFinder(as.SingleCellExperiment(obj))
obj$scDblFinder.class <- sce$scDblFinder.class
obj <- subset(obj, subset = scDblFinder.class == "singlet")
```

## Data experience / pitfalls

- Merged-object MAD filtering is the classic mistake: a deep sample dominates and other samples lose most cells.
- High mito + low genes = dying cells; high counts + high genes + doublet score = doublets; high counts + low genes = ambient/nuclei.
- Ribosomal and hemoglobin fractions matter for tissue (e.g. whole blood): compute `ribo`, `hb`, inspect but do not blindly remove.
- Scrublet on merged data mislabels batch-specific doublet rates; always pass `batch_key`/run per sample.
- Filtering genes with `min_cells=3` changes `var_names`; do it before HVG and keep a record.

## Acceptance checks

- [ ] QC metrics computed with `qc_vars=["mt"]` and log1p.
- [ ] Filtering applied per sample; per-sample cell loss printed and plausible (<30%).
- [ ] `pct_counts_mt` distribution after filtering has no long right tail.
- [ ] Doublet rate 5–15% for 10x; doublets removed before normalization.
- [ ] Raw counts of retained cells preserved.

## Parameter reference (source-level)

### `sc.pp.calculate_qc_metrics` (Scanpy)

`calculate_qc_metrics(adata, *, expr_type='counts', var_type='genes', qc_vars=(), percent_top=(50,100,200,500), use=None, out=True, log1p=True, parallel=None, layer=None, use_raw=False, inplace=None)`

| Param | Default | Effect / guidance |
|---|---|---|
| `expr_type` | `'counts'` | suffix of generated metric names (`total_counts`) |
| `var_type` | `'genes'` | suffix for per-gene metric (`n_cells_by_counts`) |
| `qc_vars` | `()` | boolean `var` columns to compute `pct_counts_*` / `total_counts_*` |
| `percent_top` | `(50,100,200,500)` | per-cell fraction in top-N genes; `None` disables (recommended for speed) |
| `log1p` | `True` | adds `log1p_*` metrics used by MAD filtering |
| `layer` | `None` | compute on a layer instead of `X` (e.g. `"counts"`) |
| `use_raw` | `False` | use `adata.raw` (legacy) |
| `parallel` | `None` | `"auto"` or int; only for large data |
| `inplace` | `None` | `True` writes to `obs`/`var`; `False` returns a result object |

### `sc.pp.filter_cells` / `filter_genes`

`filter_cells(data, *, min_counts=None, min_genes=None, max_counts=None, max_genes=None, out=False, copy=False, inplace=True)`
`filter_genes(data, *, min_counts=None, min_cells=None, max_counts=None, max_cells=None, ...)`

| Param | Default | Guidance |
|---|---|---|
| `min_genes` | `None` | permissive 100–200; per sample |
| `min_cells` | `None` | 3 for gene filtering |
| `max_genes`/`max_counts` | `None` | optional upper bounds (doublets/high-depth) |
| `inplace` | `True` | filters `adata` directly; count changes are logged |

### `sc.pp.scrublet` (Scanpy 1.13 signature)

`scrublet(adata, adata_sim=None, *, batch=None, sim_doublet_ratio=2.0, expected_doublet_rate=0.05, stdev_doublet_rate=0.02, synthetic_doublet_umi_subsampling=1.0, knn_dist_metric='euclidean', normalize_variance=True, log_transform=False, mean_center=True, n_prin_comps=30, use_approx_neighbors=None, get_doublet_neighbor_parents=False, n_neighbors=None, threshold=None, verbose=True, rng=None, batch_key=None)`

| Param | Default | Guidance |
|---|---|---|
| `expected_doublet_rate` | `0.05` | set from 10x loading table (≈0.8%/1000 cells recovered) |
| `sim_doublet_ratio` | `2.0` | simulated:observed ratio; raise for rare doublets |
| `n_prin_comps` | `30` | PCs before kNN; 20–50 |
| `n_neighbors` | `None` (auto) | auto = round(0.5·√n_obs) |
| `threshold` | `None` | auto threshold; set manually only with evidence |
| `batch_key` / `batch` | `None` | run per batch — essential |
| `log_transform` | `False` | keep False; input should be raw counts |
| `use_approx_neighbors` | `None` | `True` (annoy) for large data |

### `scDblFinder` (R, external)

Key args: `dbr` (expected doublet rate; `NULL` = estimated), `nfeatures` (HVG, default 1000), `dims`, `k`, `ntree`, `pc.approx`, `BPPARAM`. Output columns: `scDblFinder.class`, `scDblFinder.score`; run on `SingleCellExperiment`.

### `PercentageFeatureSet` (Seurat)

`PercentageFeatureSet(object, pattern = NULL, features = NULL, col.name = NULL, assay = NULL)`

| Param | Default | Guidance |
|---|---|---|
| `pattern` | `NULL` | regex on feature names, e.g. `"^MT-"` (human) / `"^mt-"` (mouse) |
| `features` | `NULL` | explicit feature vector (alternative to pattern) |
| `col.name` | `NULL` | metadata column name; defaults to `percent.<pattern>` |
| `assay` | `NULL` | active assay; set explicitly in multimodal objects |

### `subset` (Seurat, QC usage)

`subset(x, subset = nFeature_RNA > 200 & percent.mt < 8, cells = NULL, idents = NULL, downsample = NULL, invert = FALSE)`
QC predicates read metadata columns directly; `downsample` caps cells per identity.

## API quick reference

Python: `sc.pp.calculate_qc_metrics`, `sc.pp.filter_cells`, `sc.pp.filter_genes`, `sc.pp.scrublet`, `sc.pl.violin`, `sc.pl.scatter`.
R: `PercentageFeatureSet`, `subset`, `scDblFinder`, `as.SingleCellExperiment`, `VlnPlot`, `FeatureScatter`.

## Connects to

- m03 normalization, m05 clustering (re-assess QC there), appendix/a01 ATAC QC (different metrics).
