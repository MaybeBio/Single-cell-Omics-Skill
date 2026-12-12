# scanpy.pp.subsample

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.subsample.html

scanpy.pp.subsample(*data*, *fraction=None*, *\**, *n_obs=None*, *random_state=0*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_deprecated/sampling.py#L17-L56)  
Subsample to a fraction of the number of observations.

Deprecated since version 1.11.0: Use [`sample()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.sample.html#scanpy.pp.sample "scanpy.pp.sample") instead.

Parameters:  
**data** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")  
The (annotated) data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**fraction** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Subsample to this `fraction` of the number of observations.

**n_obs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Subsample to this number of observations.

**random_state** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`RandomState`](https://numpy.org/doc/stable/reference/random/legacy.html#numpy.random.RandomState "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0`)  
Random seed to change subsampling.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") is passed, determines whether a copy is returned.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)"), [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[`int64`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.int64 "(in NumPy v2.5)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns `X[obs_indices], obs_indices` if data is array-like, otherwise subsamples the passed [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") (`copy == False`) or returns a subsampled copy of it (`copy == True`).
