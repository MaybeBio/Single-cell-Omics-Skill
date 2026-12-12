# anndata.experimental.read_elem_lazy

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.read_elem_lazy.html

anndata.experimental.read_elem_lazy(*elem*, *chunks=None*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/specs/registry.py#L512-L591)

Read an element from a store lazily.

Assumes that the element is encoded using the anndata encoding. This function will determine the encoded type using the encoding metadata stored in elem’s attributes.

Parameters:**elem**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

The stored element.

**chunks**[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`int`](https://docs.python.org/3/builtins/functions.html#int) | [`None`](https://docs.python.org/3/builtins/constants.html#None), [`...`](https://docs.python.org/3/builtins/constants.html#Ellipsis)] | [`None`](https://docs.python.org/3/builtins/constants.html#None)

length `n`, the same `n` as the size of the underlying array. Note that the minor axis dimension must match the shape for sparse. Defaults to `(1000,adata.shape[1])` for CSR sparse, `(adata.shape[0],1000)` for CSC sparse, and the on-disk chunking otherwise for dense. Can use `-1` or `None` to indicate use of the size of the corresponding dimension.

Return type:

[`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array) | [`Dataset2D`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D) | [`CategoricalArray`](https://anndata.scverse.org/generated/anndata.experimental.backed.CategoricalArray.html#anndata.experimental.backed.CategoricalArray) | [`MaskedArray`](https://anndata.scverse.org/generated/anndata.experimental.backed.MaskedArray.html#anndata.experimental.backed.MaskedArray)

Returns:

A “lazy” elem

Examples

Setting up our example:

```
>>> from scanpy.datasets import pbmc3k
>>> import tempfile
>>> import anndata as ad
>>> import zarr
```

```
>>> tmp_path = tempfile.gettempdir()
>>> zarr_path = tmp_path + "/adata.zarr"
```

```
>>> adata = pbmc3k()
>>> adata.layers["dense"] = adata.X.toarray()
>>> adata.write_zarr(zarr_path)
```

Reading a sparse matrix from a zarr store lazily, with custom chunk size and default:

```
>>> g = zarr.open(zarr_path)
>>> adata.X = ad.experimental.read_elem_lazy(g["X"])
>>> adata.X
dask.array<make_dask_chunk, shape=(2700, 32738), dtype=float32, chunksize=(1000, 32738), chunktype=scipy.csr_matrix>
>>> adata.X = ad.experimental.read_elem_lazy(g["X"], chunks=(500, adata.shape[1]))
>>> adata.X
dask.array<make_dask_chunk, shape=(2700, 32738), dtype=float32, chunksize=(500, 32738), chunktype=scipy.csr_matrix>
```

Reading a dense matrix from a zarr store lazily:

```
>>> adata.layers["dense"] = ad.experimental.read_elem_lazy(g["layers/dense"])
>>> adata.layers["dense"]
dask.array<from-zarr, shape=(2700, 32738), dtype=float32, chunksize=(169, 2047), chunktype=numpy.ndarray>
```

Making a new anndata object from on-disk, with custom chunks:

```
>>> adata = ad.AnnData(
...     obs=ad.io.read_elem(g["obs"]),
...     var=ad.io.read_elem(g["var"]),
...     uns=ad.io.read_elem(g["uns"]),
...     obsm=ad.io.read_elem(g["obsm"]),
...     varm=ad.io.read_elem(g["varm"]),
... )
>>> adata.X = ad.experimental.read_elem_lazy(g["X"], chunks=(500, adata.shape[1]))
>>> adata.layers["dense"] = ad.experimental.read_elem_lazy(g["layers/dense"])
```

We also support using -1 and None as a chunk size to signify the reading the whole axis:

```
>>> adata.X = ad.experimental.read_elem_lazy(g["X"], chunks=(500, -1))
>>> adata.X = ad.experimental.read_elem_lazy(g["X"], chunks=(500, None))
```
