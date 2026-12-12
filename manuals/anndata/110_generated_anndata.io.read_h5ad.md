# anndata.io.read_h5ad

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_h5ad.html

anndata.io.read_h5ad(*filename*, *backed=None*, ***, *as_sparse=()*, *as_sparse_fmt=&lt;class'scipy.sparse._csr.csr_matrix'&gt;*, *chunk_size=6000*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/h5ad.py#L245-L347)

Read `.h5ad`-formatted hdf5 file.

Parameters:**filename**[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

File name of data file.

**backed**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'r'`, `'r+'`] | [`bool`](https://docs.python.org/3/builtins/functions.html#bool) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

If `'r'`, load [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) in `backed` mode instead of fully loading it into memory (`memory` mode). If you want to modify backed attributes of the AnnData object, you need to choose `'r+'`.

Currently, `backed` only support updates to `X`. That means any changes to other slots like `obs` will not be written to disk in `backed` mode. If you would like save changes made to these slots of a `backed`[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData), write them to a new file (see [`write()`](https://anndata.scverse.org/generated/anndata.AnnData.write.html#anndata.AnnData.write)). For an example, see [Partial reading of large data](https://anndata.scverse.org/tutorials/notebooks/getting-started.html#read-partial).

**as_sparse**[`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

If an array was saved as dense, passing its name here will read it as a sparse_matrix, by chunk of size `chunk_size`.

**as_sparse_fmt**[`type`](https://docs.python.org/3/builtins/functions.html#type)[[`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix) | [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix)]

Sparse format class to read elements from `as_sparse` in as.

**chunk_size**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Used only when loading sparse dataset that is stored as dense. Loading iterates through chunks of the dataset of this row size until it reads the whole dataset. Higher size means higher memory consumption and higher (to a point) loading speed.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
