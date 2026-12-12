# Module 05 — Clustering

## When to use

After PCA/integration: build the neighbor graph, run graph clustering at several resolutions, then choose the resolution your markers can resolve.

## Decisions

- **Leiden** over Louvain: better-connected communities, reproducible with fixed seed; use `flavor="igraph"` for speed.
- **Resolution is a dial, not a truth**: run a sweep (0.1 / 0.4–0.6 / 1.0–2.0), inspect marker dotplots, pick the level that separates biologically meaningful groups.
- `n_neighbors`: 10–30; default 15. Larger = smoother, fewer small clusters.
- `n_pcs`: match module 04 (default 30–50).
- **Sub-cluster** only clusters with mixed markers; re-run neighbors on the subset with the same framework.
- Integrate **before** clustering if batches drive structure; otherwise clusters encode donors.
- Fixed `random_state` for reproducibility.

## Python template (scanpy)

```python
import scanpy as sc

sc.pp.neighbors(adata, n_neighbors=15, n_pcs=30, use_rep="X_pca")
sc.tl.umap(adata)

# resolution sweep
for res in [0.1, 0.4, 0.6, 1.0, 1.5]:
    sc.tl.leiden(adata, resolution=res, key_added=f"leiden_{res}",
                 flavor="igraph", n_iterations=2, directed=False)

sc.pl.umap(adata, color=["leiden_0.1", "leiden_0.6", "leiden_1.5"], ncols=3)

# sub-cluster one group
sub = adata[adata.obs["leiden_0.6"] == "3"].copy()
sc.pp.neighbors(sub, n_neighbors=15, n_pcs=30)
sc.tl.leiden(sub, resolution=0.5, key_added="leiden_sub")
```

## R template (Seurat)

```r
obj <- FindNeighbors(obj, dims = 1:30)
obj <- FindClusters(obj, resolution = 0.5, algorithm = 4, random.seed = 0)  # 4 = Leiden

# resolution sweep
for (res in c(0.1, 0.4, 0.6, 1.0, 1.5)) {
  obj <- FindClusters(obj, resolution = res, algorithm = 4)
}
DimPlot(obj, group.by = grep("_snn_res", colnames(obj@meta.data), value = TRUE), ncol = 3)
# default cluster column: obj$seurat_clusters
```

## Data experience / pitfalls

- Over-clustering is visible as tiny clusters that split by a single marker or by QC metric; under-clustering merges T/NK or monocyte subsets.
- Clusters driven by `pct_counts_mt`, `nCount_RNA`, or donor → fix QC/integration, not resolution.
- `FindClusters` overwrites `seurat_clusters` each call; sweep results live in `*_snn_res.*` columns.
- UMAP distances are not quantitative; never test hypotheses on embedding coordinates.
- Leiden needs igraph/leidenalg: `pip install "scanpy[leiden]"`, `conda install python-igraph leidenalg`.
- Rare populations may need subclustering with fewer PCs/neighbors.

## Acceptance checks

- [ ] Neighbor graph and UMAP computed from the chosen representation.
- [ ] ≥3 resolutions available and visualized side by side.
- [ ] Chosen resolution justified by a marker dotplot.
- [ ] Cluster sizes have no single dominant "debris" cluster (>40%).
- [ ] Batch/donor distribution across clusters inspected.

## API quick reference

Python: `sc.pp.neighbors`, `sc.tl.umap`, `sc.tl.leiden`, `sc.tl.louvain` (legacy), `sc.pl.umap`, `sc.tl.dendrogram`.
R: `FindNeighbors`, `FindClusters(algorithm=4)`, `RunUMAP`, `DimPlot`, `BuildClusterTree`, `clustree` (optional).

## Connects to

- m06 annotation, m07 integration, m04 dimensionality.
