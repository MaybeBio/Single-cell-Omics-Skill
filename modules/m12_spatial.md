# Module 12 — Spatial Transcriptomics

## When to use

Visium / Visium HD / Xenium / CosMx / MERFISH / Stereo-seq / Slide-seq. The **resolution tier** decides the pipeline before any tool choice.

## Decisions

| Tier | Platforms | Core step |
|---|---|---|
| Spot (multi-cell) | Visium, Slide-seq, Curio | deconvolution (cell2location / RCTD) |
| Single-cell bins | Visium HD, Stereo-seq | binning → scRNA-like pipeline |
| Subcellular | Xenium, CosMx, MERFISH | segmentation (Baysor/Cellpose) → per-cell counts |
- **SVGs**: Moran's I (fast) → nnSVG/SpatialDE (covariates).
- **Domains**: SpaGCN/STAGATE/BANKSY — incorporate the spatial graph; pure expression clustering misses tissue structure.
- **Neighbourhoods**: squidpy `nhood_enrichment`, `co_occurrence`.
- Always check coordinate alignment and tissue orientation before analysis; rotate/flip errors are common.

## Python template (scanpy + squidpy)

```python
import scanpy as sc, squidpy as sq

adata = sc.read_visium("visium_out/")          # loads coordinates + image
adata.var_names_make_unique()
sc.pp.calculate_qc_metrics(adata, inplace=True)
sc.pp.normalize_total(adata); sc.pp.log1p(adata)

sq.gr.spatial_neighbors(adata, coord_type="grid", n_neighs=6)   # Visium hex
sq.gr.nhood_enrichment(adata, cluster_key="cell_type")
sq.gr.spatial_autocorr(adata, mode="moran", genes=adata.var_names, n_perms=100)
sq.pl.spatial_scatter(adata, color=["total_counts", "cluster"], shape=None)

# deconvolution (spot data): train reference model with cell2location
import cell2location
# 1) regression model on scRNA reference -> signatures
# 2) Cell2location model on spatial -> obsm["q05_cell_abundance_w_sf"]
```

## R template (Seurat spatial)

```r
library(Seurat); library(spacexr)

counts <- Read10X("visium_out/filtered_feature_bc_matrix/")
img <- Read10X_Image("visium_out/spatial", image.name = "tissue_lowres_image.png")
obj <- CreateSeuratObject(counts, assay = "Spatial")
obj[["slice1"]] <- img
DefaultAssay(obj[["slice1"]]) <- "Spatial"

obj <- SCTransform(obj, assay = "Spatial", verbose = FALSE)
SpatialFeaturePlot(obj, features = c("nCount_Spatial", "MS4A1"))
SpatialDimPlot(obj, group.by = "seurat_clusters")

# RCTD deconvolution
# reference: scRNA Seurat -> Reference(); spatial: SpatialRNA(coords, counts)
# rctd <- create.RCTD(spatialRNA, reference); rctd <- run.RCTD(rctd, doublet_mode="full")
```

## Data experience / pitfalls

- Visium spot ≠ cell: never interpret per-spot DE as per-cell expression without deconvolution.
- Coordinates must match barcode order; verify with `sq.pl.spatial_scatter` lowres image overlay.
- Xenium/CosMx: segmentation errors create doublets/false cells; inspect cell area and transcript counts.
- Moran's I on HVG-only matrices biases toward highly expressed genes; use all expressed genes.
- Tissue sections are not independent replicates; pseudobulk by section and donor.
- `Read10X_Image` must load the correct resolution image (lowres for plotting, hires for coordinates).

## Acceptance checks

- [ ] Coordinates align with H&E/immunofluorescence image.
- [ ] QC metrics appropriate for spatial (counts per spot/cell, genes, area).
- [ ] Deconvolution applied for spot-level data, with reference quality reported.
- [ ] SVGs/domains computed with a spatial-aware method and FDR.
- [ ] Section/donor treated as the replicate unit.

## Parameter reference (source-level)

### `sc.read_visium` (Scanpy)

`read_visium(path, genome=None, *, count_file='filtered_feature_bc_matrix.h5', library_id=None, load_images=True, source_image_path=None)`

| Param | Default | Guidance |
|---|---|---|
| `path` | — | Space Ranger `outs/` directory |
| `count_file` | `'filtered_feature_bc_matrix.h5'` | use raw for ambient diagnostics |
| `library_id` | `None` | required for multi-section objects |
| `load_images` | `True` | sets `uns["spatial"]` image |
| `source_image_path` | `None` | override the H&E image file |

### `squidpy.gr.spatial_neighbors`

`spatial_neighbors(adata, spatial_key='spatial', coord_type='grid', n_neighs=6, n_rings=1, delaunay=False, radius=None, key_added='spatial', set_diag=False)`

| Param | Default | Guidance |
|---|---|---|
| `coord_type` | `'grid'` | `"grid"` for Visium hex/square; `"generic"` for Xenium/MERFISH coordinates |
| `n_neighs` | `6` | Visium hex = 6; square grid = 4/8 |
| `n_rings` | `1` | expand neighbourhood radius |
| `delaunay` | `False` | `True` for non-grid point clouds |
| `radius` | `None` | distance cutoff for `coord_type="generic"` |
| `key_added` | `'spatial'` | graph key in `obsp` |

### `squidpy.gr.nhood_enrichment`

`nhood_enrichment(adata, cluster_key, *, n_perms=1000, n_jobs=1, seed=0, copy=False)`

| Param | Default | Guidance |
|---|---|---|
| `cluster_key` | — | obs column |
| `n_perms` | `1000` | permutation count; lower bound on p-values |
| `seed` | `0` | reproducibility |
| `n_jobs` | `1` | parallel permutations |

Output: `uns[f"{cluster_key}_nhood_enrichment"]` with `zscore`, `count`, `pvalues`.

### `squidpy.gr.spatial_autocorr`

`spatial_autocorr(adata, mode='moran', genes=None, *, layer=None, n_perms=100, n_jobs=1, copy=False)`

| Param | Default | Guidance |
|---|---|---|
| `mode` | `'moran'` | `"moran"` or `"geary"` |
| `genes` | `None` | default all genes; restrict to expressed genes |
| `n_perms` | `100` | `None` = analytic p-values (uncapped); permutation gives empirical p |
| `layer` | `None` | run on `X`; specify `"counts"`/`"lognorm"` deliberately |

### `squidpy.gr.co_occurrence`

`co_occurrence(adata, cluster_key, intervals=50, *, n_splits=10, n_jobs=1, copy=False)` — quadrat-based co-occurrence of cluster pairs across distance intervals.

### `cell2location` (external; key params)

- `RegressionModel(adata_ref, X_data, labels, n_hidden=128, dropout_rate=0.1, batch_key=...)` → `model.train(max_epochs=250)` → `export_posterior()` → cell-type signatures.
- `Cell2location(adata_sp, cell_state_df=signatures, N_cells_per_location=30, detection_alpha=20)` → `train(max_epochs=30000)` → `export_posterior()`.
- `N_cells_per_location` = expected cells per spot (Visium ≈ 20–40); `detection_alpha` 20 = technical noise prior.
- Output: `obsm["q05_cell_abundance_w_sf"]` (5% quantile abundance, per cell type per spot).

### `Read10X_Image` (Seurat)

`Read10X_Image(image.dir, image.name='tissue_lowres_image.png', assay='Spatial', slice='slice1', filter.matrix=TRUE, image.type='VisiumV2', cells=NULL)`

| Param | Default | Guidance |
|---|---|---|
| `image.name` | `'tissue_lowres_image.png'` | lowres for plotting; hires for coordinates |
| `slice` | `'slice1'` | must match `obj[["slice1"]]` |
| `filter.matrix` | `TRUE` | keep only in-tissue spots |
| `image.type` | `'VisiumV2'` | `VisiumV1` for older datasets |

### `SpatialFeaturePlot` / `SpatialDimPlot` (Seurat)

`SpatialFeaturePlot(object, features, images=NULL, slice=NULL, combine=TRUE, pt.size.factor=1.6, alpha=1, ...)`; `SpatialDimPlot(object, group.by=NULL, label=FALSE, label.size=4, repel=TRUE, ...)`.
`pt.size.factor` controls spot size; `alpha` reveals underlying H&E; `label=TRUE` annotates clusters on tissue.

### `spacexr` RCTD

`create.RCTD(spatialRNA, reference, max_cores=4, test_mode=FALSE)` → `run.RCTD(rctd, doublet_mode='full'|'doublet'|'none', max_iter=30)` → `rctd@results$weights` (spot × cell type).

### Thresholds & checks

- Visium: ≥500 counts/spot typical; low-count spots are edge/necrotic.
- Moran's I: >0.3 + FDR <0.05 is a common SVG cutoff; report both analytic and permutation p-values.
- nhood enrichment: |z| > 2 with FDR correction.
- Deconvolution: report reference marker coverage and total abundance sanity per spot.

## API quick reference

Python: `sc.read_visium`, `sq.gr.spatial_neighbors`, `sq.gr.nhood_enrichment`, `sq.gr.co_occurrence`, `sq.gr.spatial_autocorr`, `sq.pl.spatial_scatter`, `cell2location`.
R: `Read10X_Image`, `CreateSeuratObject(assay="Spatial")`, `SpatialFeaturePlot`, `SpatialDimPlot`, `spacexr::create.RCTD`, `Banksy`.

## Connects to

- m02 QC, m04 dimred, m07 integration (spatial + scRNA), m13 multimodal, appendix/a02.
