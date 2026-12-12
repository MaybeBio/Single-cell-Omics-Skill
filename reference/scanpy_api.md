# Scanpy API Quick Reference (≥1.10)

Conventions: `sc.pp` transforms the matrix; `sc.tl` adds annotations; results live in `adata.obs/obsm/uns/obsp`; in-place unless `copy=True`.

## IO

| Function | Purpose | Key args |
|---|---|---|
| `sc.read_10x_mtx` | 10x mtx dir | `var_names="gene_symbols"`, `cache` |
| `sc.read_10x_h5` | 10x .h5 | `gex_only=True` |
| `sc.read_h5ad` / `sc.read_zarr` | native | `backed="r"` for h5ad |
| `sc.read_visium` | Visium dir | `count_file=` |
| `adata.write_zarr` / `write_h5ad` | persist | `compat=` |

## Preprocessing (`sc.pp`)

| Function | Output | Notes |
|---|---|---|
| `calculate_qc_metrics(adata, qc_vars=[...], log1p=True)` | `obs/var` metrics | |
| `filter_cells(min_genes=)` / `filter_genes(min_cells=)` | subset | |
| `scrublet(batch_key=)` | `obs["predicted_doublet"]`, `doublet_score` | per batch |
| `normalize_total(target_sum=1e4)` | `X` | keep `layers["counts"]` first |
| `log1p()` | `X` | |
| `scale(max_value=10)` | dense `X` | HVG only |
| `regress_out(["S_score","G2M_score"])` | `X` | known covariates |
| `highly_variable_genes(n_top_genes=2000, flavor=, layer=, batch_key=)` | `var["highly_variable"]` | `seurat_v3` needs counts |
| `pca(n_comps=50, svd_solver="arpack")` | `obsm["X_pca"]`, `varm["PCs"]` | |
| `neighbors(n_neighbors=15, n_pcs=30, use_rep=)` | `obsp`, `uns["neighbors"]` | |
| `harmony_integrate(key=)` | `obsm["X_pca_harmony"]` | |
| `bbknn(batch_key=)` | graph only | |
| `combat` / `scanorama_integrate` | corrected `X` | |

## Tools (`sc.tl`)

| Function | Output |
|---|---|
| `umap()` / `tsne()` / `diffmap()` / `draw_graph()` | `obsm["X_*"]` |
| `leiden(resolution=, flavor="igraph", n_iterations=2, directed=False, key_added=)` | `obs[...]` |
| `louvain()` (legacy) | `obs["louvain"]` |
| `rank_genes_groups(groupby=, method="wilcoxon")` | `uns["rank_genes_groups"]` |
| `dendrogram(groupby=)` | `uns["dendrogram_*"]` |
| `paga(groups=)` | `uns["paga"]` |
| `dpt()` after `uns["iroot"]` | `obs["dpt_pseudotime"]` |
| `ingest(adata_ref, obs=)` | mapped labels/embeddings |
| `score_genes(...)` / `score_genes_cell_cycle(...)` | `obs` scores |
| `embedding_density(groupby=)` | `obs["*_density"]` |

## Extraction & metrics

| Function | Purpose |
|---|---|
| `sc.get.rank_genes_groups_df(adata, group=)` | DE → DataFrame |
| `sc.get.aggregate(adata, by=, func=)` | group aggregation (pseudobulk-like) |
| `sc.get.pca`, `sc.get.var_df` | component / var tables |
| `sc.metrics.morans_i`, `gearys_c` | spatial autocorrelation |
| `sc.metrics.confusion_matrix` | label agreement |
| `sc.queries.mitochondrial_genes` | mito symbols by organism |

## Experimental

`sc.experimental.pp.normalize_pearson_residuals`, `highly_variable_genes(flavor="pearson_residuals")`, `recipe_pearson_residuals` (dense output).

## Plotting (`sc.pl`)

`dotplot`, `violin`, `stacked_violin`, `matrixplot`, `heatmap`, `tracksplot`, `umap/tsne/pca`, `embedding`, `paga`, `paga_path`, `dendrogram`, `correlation_matrix`, `rank_genes_groups_*` variants. `show=False` → Axes; `return_fig=True` → Figure; `ax=` to compose.

## Array support

Most `pp/tl` accept ndarray, csr/csc; a subset accept dask (⚡ in docs). `flavor="seurat_v3"` with `batch_key` is not dask-supported.
