# anndata.io.sparse_dataset

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.sparse_dataset.html

anndata.io.sparse_dataset(*group*, ***, *should_cache_indptr=True*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/sparse_dataset.py#L654-L722)

Generates a backed mode-compatible sparse dataset class.

Parameters:**group**[`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group)

The backing group store.

**should_cache_indptr**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether or not to cache the indptr for repeated reuse as a [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray). The default is `True` but one might set it to false if the dataset is repeatedly reopened using this command, and then only a subset is read in before closing again. See [scverse/anndata](https://github.com/scverse/anndata/blob/3c489b979086c39c59d3eb5dad90ebacce3b9a80/src/anndata/_io/specs/lazy_methods.py#L85-L95) for the target use-case.

Return type:

[`CSRDataset`](https://anndata.scverse.org/generated/anndata.abc.CSRDataset.html#anndata.abc.CSRDataset) | [`CSCDataset`](https://anndata.scverse.org/generated/anndata.abc.CSCDataset.html#anndata.abc.CSCDataset)

Returns:

Sparse dataset class.

Example

First we’ll need a stored dataset:

```
>>> import scanpy as sc
>>> import h5py
>>> from anndata.io import sparse_dataset
>>> from anndata.io import read_elem
>>> sc.datasets.pbmc68k_reduced().raw.to_adata().write_h5ad("pbmc.h5ad")
```

Initialize a sparse dataset from storage

```
>>> f = h5py.File("pbmc.h5ad")
>>> X = sparse_dataset(f["X"])
>>> X
CSRDataset: backend hdf5, shape (700, 765), data_dtype float32
```

Indexing returns sparse matrices

```
>>> X[100:200]
<...sparse matrix of...float32...with 25003 stored elements...>
```

These can also be used inside of an AnnData object, no need for backed mode

```
>>> from anndata import AnnData
>>> adata = AnnData(
...     layers={"backed": X}, obs=read_elem(f["obs"]), var=read_elem(f["var"])
... )
>>> adata.layers["backed"]
CSRDataset: backend hdf5, shape (700, 765), data_dtype float32
```

Indexing access (i.e., from views) brings selection into memory

```
>>> adata[adata.obs["bulk_labels"] == "CD56+ NK"].layers[
...     "backed"
... ]
<...sparse matrix of...float32...with 7340 stored elements...>
```
