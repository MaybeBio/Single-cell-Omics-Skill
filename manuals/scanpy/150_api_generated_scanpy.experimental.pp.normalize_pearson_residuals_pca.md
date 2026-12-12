# scanpy.experimental.pp.normalize_pearson_residuals_pca

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.experimental.pp.normalize_pearson_residuals_pca.html

scanpy.experimental.pp.normalize_pearson_residuals_pca(*adata*, *\**, *theta=100*, *clip=None*, *n_comps=50*, *rng=None*, *kwargs_pca=mappingproxy({})*, *mask=adata.var.get('highly_variable')*, *check_values=True*, *use=None*, *out=False*, *inplace=True*, *mask_var=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/experimental/pp/_normalization.py#L236-L340)  
Apply analytic Pearson residual normalization and PCA, based on Lause *et al.* \[[2021](https://scanpy.scverse.org/en/stable/references.html#id38 "Jan Lause, Philipp Berens, and Dmitry Kobak. Analytic pearson residuals for normalization of single-cell rna-seq umi data. Genome Biology, sep 2021. URL: https://doi.org/10.1186/s13059-021-02451-7, doi:10.1186/s13059-021-02451-7.")\].

The residuals are based on a negative binomial offset model with overdispersion `theta` shared across genes. By default, residuals are clipped to `sqrt(n_obs)`, overdispersion `theta=100` is used, and PCA is run with 50 components.

Operates on the subset of highly variable genes in `adata.var['highly_variable']` by default. Expects raw count input.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**theta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100`)  
The negative binomial overdispersion parameter `theta` for Pearson residuals. Higher values correspond to less overdispersion (`var = mean + mean^2/theta`), and `theta=np.inf` corresponds to a Poisson model.

**clip** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Determines if and how residuals are clipped:

- If `None`, residuals are clipped to the interval `[-sqrt(n_obs), sqrt(n_obs)]`, where `n_obs` is the number of cells in the dataset (default behavior).

- If any scalar `c`, residuals are clipped to the interval `[-c, c]`. Set `clip=np.inf` for no clipping.

**n_comps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `50`)  
Number of principal components to compute in the PCA step.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generator for setting the initial states for the optimization in the PCA step.

**kwargs_pca** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Dictionary of further keyword arguments passed on to `scanpy.pp.pca()`.

**mask** [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[`bool`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.bool "(in NumPy v2.5)")\] \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `adata.var.get('highly_variable')`)  
To run only on a certain set of genes. Given by a boolean array or a reference to one, e.g. `A.var['selected']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'var.selected'`. By default, uses `.var['highly_variable']` if available, else everything.

**mask_var** [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[`bool`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.bool "(in NumPy v2.5)")\] \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `mask` instead.

A boolean array, or a column of [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "(in anndata v0.13.3.post0)") named by a [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), i.e. `mask_var='selected'` is `mask=A.var['selected']`.

**check_values** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to `False` can speed up code for large datasets.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which count matrix to use as input. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the Pearson residual-based PCA results. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the Pearson residual-based PCA results is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `adata` (see below).

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Use `out=True` instead of `inplace=False`.

`inplace=False` is `out=True`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `out=True`, returns the Pearson residual-based PCA results (as [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object). Otherwise, updates `adata` with the following fields:

`.uns['pearson_residuals_normalization']['pearson_residuals_df']`  
The subset of highly variable genes, normalized by Pearson residuals.

`.uns['pearson_residuals_normalization']['theta']`  
The used value of the overdisperion parameter theta.

`.uns['pearson_residuals_normalization']['clip']`  
The used value of the clipping parameter.

By default, the PCA results are stored in these fields (see `out` of [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca"), which can be passed via `kwargs_pca`):

`.obsm['X_pca']`  
PCA representation of data after gene selection (if applicable) and Pearson residual normalization.

`.varm['PCs']`  
The principal components containing the loadings. If `mask` selects genes, this will contain empty rows for the genes not selected.

`.uns['pca']['variance_ratio']`  
Ratio of explained variance.

`.uns['pca']['variance']`  
Explained variance, equivalent to the eigenvalues of the covariance matrix.
