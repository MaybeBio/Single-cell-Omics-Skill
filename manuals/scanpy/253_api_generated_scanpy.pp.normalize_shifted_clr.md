# scanpy.pp.normalize_shifted_clr

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.normalize_shifted_clr.html

scanpy.pp.normalize_shifted_clr(*adata*, *\**, *alpha=None*, *use=None*, *out=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_normalization.py#L443-L514)  
Normalize counts with the shifted centered log-ratio (PFlog) transform.

If `alpha` is not provided, it is estimated from the input matrix. PFlog is then computed as

$$T(x)_{i} = {{\log}{(1 + 4\alpha x_{i})}} - \frac{1}{D}\sum\limits_{j = 1}^{D}{{\log}{(1 + 4\alpha x_{j})}},$$

which is equivalent to centering ${\log}{(x_{i} + 1/(4\alpha))}$ because the constant ${\log}{(4\alpha)}$ cancels during CLR centering.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ✅                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ✅                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Note

CLR centering generally maps zeros to non-zero values, so the resulting matrix is dense even when the input is sparse.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**alpha** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Negative-binomial overdispersion of the dataset (`var = μ + α·μ²`). If `None`, it is estimated from the input matrix. A positive numeric value uses that value directly. PFlog applies `log1p(4 * alpha * x)` before CLR centering.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to normalize. Given by an accessor, e.g. `A.X`, `A.layers['counts']` or `A.obsm['pca']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**out** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the result, e.g. `A.layers['scaled']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.scaled'`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the result is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to the place `use` reads from.

Return type:  
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
The normalized matrix if `out=True`, else `None`.

Example

    >>> import numpy as np
    >>> from anndata import AnnData
    >>> import scanpy as sc
    >>> adata = AnnData(np.array([[1, 2, 30], [4, 50, 6]], dtype="float32"))
    >>> sc.pp.normalize_shifted_clr(adata, alpha=0.5)
    >>> np.allclose(adata.X.sum(axis=1), 0, atol=1e-5)
    True
