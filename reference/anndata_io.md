# AnnData IO Quick Reference

## Object slots

| Slot | Shape | Holds |
|---|---|---|
| `X` | n_obs × n_vars | working matrix (counts or normalized) |
| `layers["counts"]` | n_obs × n_vars | raw counts (preserve) |
| `obs` / `var` | DataFrame | cell / gene metadata |
| `obsm` / `varm` | n_obs×d / n_vars×d | `X_pca`, `X_umap`, `PCs` |
| `obsp` / `varp` | square | `connectivities`, `distances` |
| `uns` | dict | params, colors, rank_genes_groups |
| `raw` | AnnData | legacy pre-normalization snapshot |

Subsetting returns a **view**; mutating a view auto-copies. String index = `.loc`, integer = `.iloc`.

## Reading / writing

| Task | Call |
|---|---|
| 10x dir | `sc.read_10x_mtx(dir, var_names="gene_symbols")` |
| 10x h5 | `sc.read_10x_h5(path)` |
| h5ad | `ad.read_h5ad(path)` / `adata.write_h5ad(path)` |
| zarr | `ad.read_zarr(path)` / `adata.write_zarr(path)` |
| backed | `ad.read_h5ad(path, backed="r")` → `adata.file.close()` |
| lazy | `ad.experimental.read_lazy(store)` → dask-backed `X` |
| concat | `ad.concat([...], label=, join=, merge=, index_unique=)` |
| write compat | `adata.write_h5ad(path, compat="0.13")` |
| check writeable | `adata.unwriteable(compat="0.13")` |
| accessor refs | `from anndata.acc import A; A.obsm["pca"][:, 0]` |

## On-disk encoding (h5ad / zarr)

Root group `encoding-type="anndata"`; children tag `array`, `csr_matrix`/`csc_matrix`, `dataframe` (`_index`, `column-order`), `categorical` (`categories`,`codes`,`ordered`), `string-array`, `nullable-*` (`values`,`mask`), `dict`, `awkward-array`, `accessor`.

Zarr v3: consolidated metadata by default (store immutable); mutate with `zarr.open_group(..., use_consolidated=False)` then `zarr.consolidate_metadata()`.

## Interoperability

| Language | Library |
|---|---|
| R | anndataR (h5ad + zarr → Seurat/SCE), zellkonverter |
| Julia | Muon.jl |
| JS | Vitessce |
| Rust | anndata-rs |

## Practical rules

- Save `layers["counts"]` immediately after loading.
- Prefer zarr for large/remote; h5ad for single-file exchange.
- Materialize lazy `obs`/`var` (`to_memory()`) before scanpy.
- Keep raw + normalized + scaled in separate layers/slots; never overwrite counts.
