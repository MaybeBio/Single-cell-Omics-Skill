# Module 01 — Data Structures & IO

## When to use

Starting any project: read 10x output into AnnData / Seurat, attach metadata, keep raw counts, persist with the right format. Everything downstream depends on where `X`/`counts` live.

## Decisions

- **Python**: AnnData is the contract. `X` = working matrix; `layers["counts"]` = raw counts; `obs`/`var` = metadata; `obsm` = embeddings/QC; `uns` = params.
- **R**: Seurat object. v5+ uses **layers** (`pbmc[["RNA"]]$counts`), not slots; `DefaultAssay()` controls context; multi-assay = multimodal.
- **File format**: zarr + `read_lazy` for large/remote (Python); `.rds` for R; `.h5ad` for cross-language (anndataR / zellkonverter).
- **Always** preserve raw counts before any normalization (`layers["counts"]` / `counts` layer).
- Use **Categorical** everywhere (Python) and factor (R) for group columns.

## Python template (scanpy / anndata)

```python
import scanpy as sc, anndata as ad

# 10x output: directory with matrix.mtx/barcodes/features, or .h5
adata = sc.read_10x_mtx("filtered_feature_bc_matrix/", var_names="gene_symbols", cache=True)
# adata = sc.read_10x_h5("filtered_feature_bc_matrix.h5")
adata.var_names_make_unique()

# attach per-cell metadata (index must match obs_names)
import pandas as pd
meta = pd.read_csv("sample_metadata.csv", index_col=0)
adata.obs = adata.obs.join(meta, how="left")

# preserve counts, then work on a copy
adata.layers["counts"] = adata.X.copy()

# persist: zarr preferred for large/remote
adata.write_zarr("data/adata.zarr")
adata.write_h5ad("data/adata.h5ad", compression="gzip")
```

## R template (Seurat v6)

```r
library(Seurat); library(dplyr)
setThreads(4)                          # v6 multithreading

counts <- Read10X(data.dir = "filtered_feature_bc_matrix/")
# counts <- Read10X_h5("filtered_feature_bc_matrix.h5")

obj <- CreateSeuratObject(counts = counts, project = "pbmc",
                          min.cells = 3, min.features = 200)
obj$donor <- "d1"                      # metadata column

# multi-sample: merge keeps counts split into layers
obj <- merge(x = s1, y = list(s2, s3), add.cell.ids = c("s1","s2","s3"))
obj[["RNA"]] <- JoinLayers(obj[["RNA"]])   # only if NOT integrating

saveRDS(obj, "data/obj.rds")
```

## Data experience / pitfalls

- 10x `features.tsv.gz` has Ensembl IDs + symbols; choose `var_names="gene_symbols"` and dedupe.
- `.h5ad` written by scanpy may not round-trip through Seurat without `zellkonverter`/`anndataR`; prefer zarr + `anndataR` for R↔Python.
- In Seurat v5+, `GetAssayData(slot=)` is legacy; use `layer=` (`counts`, `data`, `scale.data`).
- `merge()` in Seurat v5+ leaves per-sample layers; forgetting `JoinLayers()` breaks `FindMarkers` for many workflows.
- AnnData integer index vs string index: constructor coerces to string; subset with strings (`loc`) and integers (`iloc`) accordingly.

## Acceptance checks

- [ ] `adata.shape` / `dim(obj)` match expected cell × gene counts.
- [ ] `adata.layers["counts"]` exists and equals the pre-normalization matrix (spot-check sums).
- [ ] `obs`/`meta.data` has sample, donor, condition columns with no NAs.
- [ ] Round-trip: write → read → shape and a gene's counts identical.

## API quick reference

Python: `sc.read_10x_mtx`, `sc.read_10x_h5`, `sc.read_h5ad`, `sc.read_zarr`, `AnnData.write_zarr`, `obs_names_make_unique`, `var_names_make_unique`.
R: `Read10X`, `Read10X_h5`, `CreateSeuratObject`, `CreateAssayObject`, `merge`, `JoinLayers`, `SplitObject`, `LayerData`, `Assays`, `DefaultAssay`.

## Connects to

- m02 QC (needs raw counts), m15 scale (zarr/dask), reference/anndata_io.md, reference/seurat_api.md.
