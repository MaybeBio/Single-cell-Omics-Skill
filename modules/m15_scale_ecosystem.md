# Module 15 — Large-Scale Data, IO & Ecosystem Choice

## When to use

Datasets that exceed RAM (~>1M cells), cloud/remote data, or when choosing the ecosystem (Python vs R) and acceleration path.

## Decisions

- **Format**: zarr + `read_lazy` (Python) is the scalable default; `.h5ad` for exchange; `.rds` for R-only.
- **Out-of-core**:
  - Python: dask-backed `X`, `AnnCollection`/`annbatch.Loader`, incremental PCA.
  - R: BPCells on-disk matrices + `SketchData` (leverage-score subsampling for integration/clustering).
- **GPU**: `rapids-singlecell` mirrors scanpy API; scVI/scANVI/totalVI need GPU for large data.
- **Ecosystem**: pick Python (scanpy/anndata/muon) or R (Seurat/Bioconductor) per project; exchange via `.h5ad` + `anndataR`/`zellkonverter`.
- For massive objects, **sketch first, analyse, then project** back (Seurat `ProjectData`; scanpy `ingest`/scArches).
- Validate scalability decisions: runtime, peak RAM, and result stability against a full-data subset.

## Python template (zarr + lazy + AnnCollection)

```python
import anndata as ad, zarr, scanpy as sc
from anndata.experimental import read_lazy
from anndata.experimental.multi_files import AnnCollection
from sklearn.decomposition import IncrementalPCA

# lazy access to remote/local zarr
adata = read_lazy(zarr.open("s3://bucket/adata.zarr", mode="r"),
                  load_annotation_index=True)
adata.obs = adata.obs.to_memory(); adata.var = adata.var.to_memory()

# joint PCA without in-memory concat
ac = AnnCollection([a, b], join_vars="inner", join_obs="outer",
                   label="dataset", convert={"X": lambda x: x.toarray()})
ipca = IncrementalPCA(n_components=50)
for batch, _ in ac.iterate_axis(20_000):
    ipca.partial_fit(batch.X)

# GPU acceleration
import rapids_singlecell as rsc
rsc.pp.normalize_total(adata); rsc.pp.log1p(adata)
rsc.tl.leiden(adata, resolution=0.5)
```

## R template (BPCells + sketch)

```r
library(Seurat); library(BPCells)

# on-disk counts -> Seurat
counts <- open_matrix_dir("counts_bpcells")
obj <- CreateSeuratObject(counts = counts, assay = "RNA")

# sketch for scalable integration/clustering
obj <- SketchData(object = obj, ncells = 50000, method = "LeverageScore",
                  sketched.assay = "sketch")
DefaultAssay(obj) <- "sketch"
obj <- FindVariableFeatures(obj) |> ScaleData() |> RunPCA() |>
       FindNeighbors(dims = 1:30) |> FindClusters(algorithm = 4) |>
       RunUMAP(dims = 1:30)

# project back to full data
obj <- ProjectData(object = obj, assay = "RNA",
                   full.reduction = "pca.full", sketched.assay = "sketch",
                   sketched.reduction = "pca")
```

## Data experience / pitfalls

- `read_lazy` gives lazy `obs`/`var`: materialize them before scanpy calls.
- dask + scipy.sparse is fragile; go through scanpy/anndata or densify per chunk.
- Sketching changes cluster resolution: re-tune resolution on the sketch.
- BPCells matrices are read-only for some operations; convert when a function needs in-memory.
- Remote zarr needs consolidated metadata; mutating the store invalidates it.
- Benchmark claims (10x) depend on threads: `setThreads()` (Seurat v6) / `OMP_NUM_THREADS`.

## Acceptance checks

- [ ] Peak RAM and runtime recorded; pipeline completes without full in-memory load.
- [ ] Sketch-based clusters validated against a full-data subset (ARI or label agreement).
- [ ] Lazy `obs`/`var` materialized before analysis.
- [ ] Ecosystem exchange round-trip tested if mixing Python/R.
- [ ] Integration benchmarked with scIB when method choice is contested.

## API quick reference

Python: `ad.experimental.read_lazy`, `read_elem_lazy`, `AnnCollection`, `annbatch.Loader`, `IncrementalPCA`, `rapids_singlecell`, `scib-metrics`.
R: `BPCells::open_matrix_dir`, `SketchData`, `ProjectData`, `setThreads`, `future`/`BiocParallel`.

## Connects to

- m01 IO, m07 integration, m12 spatial, appendix/a03 resources.
