# scanpy.experimental.pp.highly_variable_genes

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.experimental.pp.highly_variable_genes.html

scanpy.experimental.pp.highly_variable_genes(*adata*, *\**, *theta=100*, *clip=None*, *n_top_genes=None*, *batch=None*, *chunksize=1000*, *flavor='pearson_residuals'*, *check_values=True*, *use=None*, *subset=False*, *out=False*, *inplace=True*, *batch_key=None*, *layer=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/experimental/pp/_highly_variable_genes.py#L295-L419)  
Select highly variable genes using analytic Pearson residuals \[[Lause *et al.*, 2021](https://scanpy.scverse.org/en/stable/references.html#id38 "Jan Lause, Philipp Berens, and Dmitry Kobak. Analytic pearson residuals for normalization of single-cell rna-seq umi data. Genome Biology, sep 2021. URL: https://doi.org/10.1186/s13059-021-02451-7, doi:10.1186/s13059-021-02451-7.")\].

In Lause *et al.* \[[2021](https://scanpy.scverse.org/en/stable/references.html#id38 "Jan Lause, Philipp Berens, and Dmitry Kobak. Analytic pearson residuals for normalization of single-cell rna-seq umi data. Genome Biology, sep 2021. URL: https://doi.org/10.1186/s13059-021-02451-7, doi:10.1186/s13059-021-02451-7.")\], Pearson residuals of a negative binomial offset model are computed (with overdispersion `theta` shared across genes). By default, overdispersion `theta=100` is used and residuals are clipped to `sqrt(n_obs)`. Finally, genes are ranked by residual variance.

Expects raw count input.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**theta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100`)  
The negative binomial overdispersion parameter `theta` for Pearson residuals. Higher values correspond to less overdispersion (`var = mean + mean^2/theta`), and `theta=np.inf` corresponds to a Poisson model.

**clip** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Determines if and how residuals are clipped:

- If `None`, residuals are clipped to the interval `[-sqrt(n_obs), sqrt(n_obs)]`, where `n_obs` is the number of cells in the dataset (default behavior).

- If any scalar `c`, residuals are clipped to the interval `[-c, c]`. Set `clip=np.inf` for no clipping.

**n_top_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of highly-variable genes to keep. Mandatory if `flavor='seurat_v3'` or `flavor='pearson_residuals'`.

**batch** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If specified (e.g. `A.obs['batch']`), highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. Genes are first sorted by how many batches they are a HVG. If `flavor='pearson_residuals'`, ties are broken by the median rank (across batches) based on within-batch residual variance.

**chunksize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)  
If `flavor='pearson_residuals'`, this dertermines how many genes are processed at once while computing the residual variance. Choosing a smaller value will reduce the required memory.

**flavor** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'pearson_residuals'`\] (default: `'pearson_residuals'`)  
Choose the flavor for identifying highly variable genes. In this experimental version, only ‘pearson_residuals’ is functional.

**check_values** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, checks if counts in selected layer are integers as expected by this function, and return a warning if non-integers are found. Otherwise, proceed without checking. Setting this to `False` can speed up code for large datasets.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to use as input. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

**subset** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `True`, subset the data to highly-variable genes after finding them. Otherwise merely indicate highly variable genes in `adata.var` (see below).

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the metrics. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the metrics is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to the `.var` columns and `.uns['hvg']` listed below.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Use `out=True` instead of `inplace=False`.

If `True`, update `adata` with results. Otherwise, return results. See below for details of what is returned.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `batch` instead, e.g. `batch=A.obs['b']` for `batch_key='b'`.

The name of a `.obs` column, i.e. `batch_key='b'` is `batch=A.obs['b']`.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `out=True`, returns the following fields as [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)").  
Otherwise, `adata.var` is updated with them, and `adata.uns['hvg']` is set to `{'flavor': 'pearson_residuals', 'computed_on': …}`.

highly_variable[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
boolean indicator of highly-variable genes.

means[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")  
means per gene.

variances[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")  
variance per gene.

residual_variances[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")  
For `flavor='pearson_residuals'`, residual variance per gene. Averaged in the case of multiple batches.

highly_variable_rank[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")  
For `flavor='pearson_residuals'`, rank of the gene according to residual. variance, median rank in the case of multiple batches.

highly_variable_nbatches[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")  
If `batch` given, denotes in how many batches genes are detected as HVG.

highly_variable_intersection[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
If `batch` given, denotes the genes that are highly variable in all batches.

Notes

Experimental version of `sc.pp.highly_variable_genes()`
