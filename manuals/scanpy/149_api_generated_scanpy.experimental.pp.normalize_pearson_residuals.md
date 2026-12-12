# scanpy.experimental.pp.normalize_pearson_residuals

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.experimental.pp.normalize_pearson_residuals.html

scanpy.experimental.pp.normalize_pearson_residuals(*adata*, *\**, *theta=100*, *clip=None*, *check_values=True*, *use=None*, *out=False*, *layer=None*, *obsm=None*, *inplace=True*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/experimental/pp/_normalization.py#L104-L198)  
Apply analytic Pearson residual normalization, based on Lause *et al.* \[[2021](https://scanpy.scverse.org/en/stable/references.html#id38 "Jan Lause, Philipp Berens, and Dmitry Kobak. Analytic pearson residuals for normalization of single-cell rna-seq umi data. Genome Biology, sep 2021. URL: https://doi.org/10.1186/s13059-021-02451-7, doi:10.1186/s13059-021-02451-7.")\].

The residuals are based on a negative binomial offset model with overdispersion `theta` shared across genes. By default, residuals are clipped to `sqrt(n_obs)` and overdispersion `theta=100` is used.

Expects raw count input. Cells or genes with zero total counts receive zero residuals, including when the entire input consists of zeros.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**theta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100`)  
The negative binomial overdispersion parameter `theta` for Pearson residuals. Higher values correspond to less overdispersion (`var = mean + mean^2/theta`), and `theta=np.inf` corresponds to a Poisson model.

**clip** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Determines if and how residuals are clipped:

- If `None`, residuals are clipped to the interval `[-sqrt(n_obs), sqrt(n_obs)]`, where `n_obs` is the number of cells in the dataset (default behavior).

- If any scalar `c`, residuals are clipped to the interval `[-c, c]`. Set `clip=np.inf` for no clipping.

**check_values** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to `False` can speed up code for large datasets.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to use as input. Given by an accessor, e.g. `A.X`, `A.layers['counts']` or `A.obsm['pca']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

**obsm** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `obsm='k'` is `use=A.obsm['k']`.

**out** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the result, e.g. `A.layers['scaled']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.scaled'`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the result is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to the place `use` reads from.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Use `out=True` instead of `inplace=False`.

`inplace=False` is `out=True`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Whether to return a modified copy instead of modifying `adata` in place.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `out=True`, returns the normalized values.  
Otherwise, writes them to `out` (by default where `use` reads from), and updates `adata.uns` with the following fields. That `.uns` entry is named after the key `out` writes to (e.g. `'k'` for `out=A.layers['k']`), and `'pearson_residuals_normalization'` by default. The deprecated `inplace=False` returns these fields as dictionary with the normalized values in `results_dict['X']`.

`.uns['pearson_residuals_normalization']['theta']`  
The used value of the overdisperion parameter theta.

`.uns['pearson_residuals_normalization']['clip']`  
The used value of the clipping parameter.

`.uns['pearson_residuals_normalization']['computed_on']`  
Where the residuals were computed on, e.g. `"A.layers['counts']"` or `'adata.X'`.
