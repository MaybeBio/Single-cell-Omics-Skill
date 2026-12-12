# scanpy.experimental.pp.recipe_pearson_residuals

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.experimental.pp.recipe_pearson_residuals.html

scanpy.experimental.pp.recipe_pearson_residuals(*adata*, *\**, *theta=100*, *clip=None*, *n_top_genes=1000*, *batch=None*, *chunksize=1000*, *n_comps=50*, *rng=None*, *kwargs_pca=mappingproxy({})*, *check_values=True*, *use=None*, *out=False*, *inplace=True*, *batch_key=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/experimental/pp/_recipes.py#L41-L190)  
Full pipeline for HVG selection and normalization by analytic Pearson residuals \[[Lause *et al.*, 2021](https://scanpy.scverse.org/en/stable/references.html#id38 "Jan Lause, Philipp Berens, and Dmitry Kobak. Analytic pearson residuals for normalization of single-cell rna-seq umi data. Genome Biology, sep 2021. URL: https://doi.org/10.1186/s13059-021-02451-7, doi:10.1186/s13059-021-02451-7.")\].

Applies gene selection based on Pearson residuals. On the resulting subset, Pearson residual normalization and PCA are performed.

Expects raw count input.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**theta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100`)  
The negative binomial overdispersion parameter `theta` for Pearson residuals. Higher values correspond to less overdispersion (`var = mean + mean^2/theta`), and `theta=np.inf` corresponds to a Poisson model.

**clip** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Determines if and how residuals are clipped:

- If `None`, residuals are clipped to the interval `[-sqrt(n_obs), sqrt(n_obs)]`, where `n_obs` is the number of cells in the dataset (default behavior).

- If any scalar `c`, residuals are clipped to the interval `[-c, c]`. Set `clip=np.inf` for no clipping.

**n_top_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)  
Number of highly-variable genes to keep. Mandatory if `flavor='seurat_v3'` or `flavor='pearson_residuals'`.

**batch** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If specified (e.g. `A.obs['batch']`), highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. Genes are first sorted by how many batches they are a HVG. If `flavor='pearson_residuals'`, ties are broken by the median rank (across batches) based on within-batch residual variance.

**chunksize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)  
If `flavor='pearson_residuals'`, this dertermines how many genes are processed at once while computing the residual variance. Choosing a smaller value will reduce the required memory.

**n_comps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `50`)  
Number of principal components to compute in the PCA step.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generator for setting the initial states for the optimization in the PCA step.

**kwargs_pca** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Dictionary of further keyword arguments passed on to `scanpy.pp.pca()`.

**check_values** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to `False` can speed up code for large datasets.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which count matrix to use as input. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the gene selection and Pearson residual-based PCA results. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the gene selection and Pearson residual-based PCA results is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `adata` (see below).

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Use `out=True` instead of `inplace=False`.

`inplace=False` is `out=True`.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `batch` instead, e.g. `batch=A.obs['b']` for `batch_key='b'`.

The name of a `.obs` column, i.e. `batch_key='b'` is `batch=A.obs['b']`.

Return type:  
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)"), [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `out=True`, separately returns the Pearson residual-based PCA results (as [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")) and the gene selection results (as [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")). Otherwise, updates `adata` with the following fields for gene selection results:

`.var['highly_variable']`bool  
boolean indicator of highly-variable genes.

`.var['means']`float  
means per gene.

`.var['variances']`float  
variances per gene.

`.var['residual_variances']`float  
Pearson residual variance per gene. Averaged in the case of multiple batches.

`.var['highly_variable_rank']`float  
Rank of the gene according to residual variance, median rank in the case of multiple batches.

`.var['highly_variable_nbatches']`int  
If `batch` is given, this denotes in how many batches genes are detected as HVG.

`.var['highly_variable_intersection']`bool  
If `batch` is given, this denotes the genes that are highly variable in all batches.

The following fields contain Pearson residual-based PCA results and normalization settings:

`.uns['pearson_residuals_normalization']['pearson_residuals_df']`  
The subset of highly variable genes, normalized by Pearson residuals.

`.uns['pearson_residuals_normalization']['theta']`  
The used value of the overdisperion parameter theta.

`.uns['pearson_residuals_normalization']['clip']`  
The used value of the clipping parameter.

By default, the PCA results are stored in these fields (see `out` of [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca"), which can be passed via `kwargs_pca`):

`.obsm['X_pca']`  
PCA representation of data after gene selection and Pearson residual normalization.

`.varm['PCs']`  
The principal components containing the loadings. This will contain empty rows for the genes not selected during HVG selection.

`.uns['pca']['variance_ratio']`  
Ratio of explained variance.

`.uns['pca']['variance']`  
Explained variance, equivalent to the eigenvalues of the covariance matrix.
