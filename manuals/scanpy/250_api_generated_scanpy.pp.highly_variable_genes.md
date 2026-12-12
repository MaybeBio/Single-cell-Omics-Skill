# scanpy.pp.highly_variable_genes

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.highly_variable_genes.html

scanpy.pp.highly_variable_genes(*adata*, *\**, *use=None*, *layer=None*, *n_top_genes=None*, *min_disp=0.5*, *max_disp=inf*, *min_mean=0.0125*, *max_mean=3*, *span=0.3*, *n_bins=20*, *flavor='seurat' (sc.settings.preset='scanpy-v1' – changes in 2.0)*, *subset=False*, *batch=None*, *filter_unexpressed_genes=None*, *check_values=True*, *out=False*, *inplace=True*, *batch_key=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_highly_variable_genes.py#L669-L924)  
Annotate highly variable genes \[[Satija *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id57 "Rahul Satija, Jeffrey A Farrell, David Gennert, Alexander F Schier, and Aviv Regev. Spatial reconstruction of single-cell gene expression data. Nature Biotechnology, 33(5):495–502, apr 2015. URL: https://doi.org/10.1038/nbt.3192, doi:10.1038/nbt.3192."), [Stuart *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id65 "Tim Stuart, Andrew Butler, Paul Hoffman, Christoph Hafemeister, Efthymia Papalexi, William M. Mauck, Yuhan Hao, Marlon Stoeckius, Peter Smibert, and Rahul Satija. Comprehensive integration of single-cell data. Cell, 177(7):1888–1902.e21, jun 2019. URL: https://doi.org/10.1016/j.cell.2019.05.031, doi:10.1016/j.cell.2019.05.031."), [Zheng *et al.*, 2017](https://scanpy.scverse.org/en/stable/references.html#id81 "Grace X. Y. Zheng, Jessica M. Terry, Phillip Belgrader, Paul Ryvkin, Zachary W. Bent, Ryan Wilson, Solongo B. Ziraldo, Tobias D. Wheeler, Geoff P. McDermott, Junjie Zhu, Mark T. Gregory, Joe Shuga, Luz Montesclaros, Jason G. Underwood, Donald A. Masquelier, Stefanie Y. Nishimura, Michael Schnall-Levin, Paul W. Wyatt, Christopher M. Hindson, Rajiv Bharadwaj, Alexander Wong, Kevin D. Ness, Lan W. Beppu, H. Joachim Deeg, Christopher McFarland, Keith R. Loeb, William J. Valente, Nolan G. Ericson, Emily A. Stevens, Jerald P. Radich, Tarjei S. Mikkelsen, Benjamin J. Hindson, and Jason H. Bielas. Massively parallel digital transcriptional profiling of single cells. Nature Communications, jan 2017. URL: https://doi.org/10.1038/ncomms14049, doi:10.1038/ncomms14049.")\].

Expects logarithmized data, except when `flavor='seurat_v3'`/`'seurat_v3_paper'`, in which count data is expected.

Depending on `flavor`, this reproduces the R-implementations of Seurat \[[Satija *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id57 "Rahul Satija, Jeffrey A Farrell, David Gennert, Alexander F Schier, and Aviv Regev. Spatial reconstruction of single-cell gene expression data. Nature Biotechnology, 33(5):495–502, apr 2015. URL: https://doi.org/10.1038/nbt.3192, doi:10.1038/nbt.3192.")\], Cell Ranger \[[Zheng *et al.*, 2017](https://scanpy.scverse.org/en/stable/references.html#id81 "Grace X. Y. Zheng, Jessica M. Terry, Phillip Belgrader, Paul Ryvkin, Zachary W. Bent, Ryan Wilson, Solongo B. Ziraldo, Tobias D. Wheeler, Geoff P. McDermott, Junjie Zhu, Mark T. Gregory, Joe Shuga, Luz Montesclaros, Jason G. Underwood, Donald A. Masquelier, Stefanie Y. Nishimura, Michael Schnall-Levin, Paul W. Wyatt, Christopher M. Hindson, Rajiv Bharadwaj, Alexander Wong, Kevin D. Ness, Lan W. Beppu, H. Joachim Deeg, Christopher McFarland, Keith R. Loeb, William J. Valente, Nolan G. Ericson, Emily A. Stevens, Jerald P. Radich, Tarjei S. Mikkelsen, Benjamin J. Hindson, and Jason H. Bielas. Massively parallel digital transcriptional profiling of single cells. Nature Communications, jan 2017. URL: https://doi.org/10.1038/ncomms14049, doi:10.1038/ncomms14049.")\], and Seurat v3 \[[Stuart *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id65 "Tim Stuart, Andrew Butler, Paul Hoffman, Christoph Hafemeister, Efthymia Papalexi, William M. Mauck, Yuhan Hao, Marlon Stoeckius, Peter Smibert, and Rahul Satija. Comprehensive integration of single-cell data. Cell, 177(7):1888–1902.e21, jun 2019. URL: https://doi.org/10.1016/j.cell.2019.05.031, doi:10.1016/j.cell.2019.05.031.")\].

`'seurat_v3'`/`'seurat_v3_paper'` requires `scikit-misc` package. If you plan to use this flavor, consider installing `scanpy` with this optional dependency: `scanpy[skmisc]`.

For the dispersion-based methods (`flavor='seurat'` Satija *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id57 "Rahul Satija, Jeffrey A Farrell, David Gennert, Alexander F Schier, and Aviv Regev. Spatial reconstruction of single-cell gene expression data. Nature Biotechnology, 33(5):495–502, apr 2015. URL: https://doi.org/10.1038/nbt.3192, doi:10.1038/nbt.3192.")\] and `flavor='cell_ranger'` Zheng *et al.* \[[2017](https://scanpy.scverse.org/en/stable/references.html#id81 "Grace X. Y. Zheng, Jessica M. Terry, Phillip Belgrader, Paul Ryvkin, Zachary W. Bent, Ryan Wilson, Solongo B. Ziraldo, Tobias D. Wheeler, Geoff P. McDermott, Junjie Zhu, Mark T. Gregory, Joe Shuga, Luz Montesclaros, Jason G. Underwood, Donald A. Masquelier, Stefanie Y. Nishimura, Michael Schnall-Levin, Paul W. Wyatt, Christopher M. Hindson, Rajiv Bharadwaj, Alexander Wong, Kevin D. Ness, Lan W. Beppu, H. Joachim Deeg, Christopher McFarland, Keith R. Loeb, William J. Valente, Nolan G. Ericson, Emily A. Stevens, Jerald P. Radich, Tarjei S. Mikkelsen, Benjamin J. Hindson, and Jason H. Bielas. Massively parallel digital transcriptional profiling of single cells. Nature Communications, jan 2017. URL: https://doi.org/10.1038/ncomms14049, doi:10.1038/ncomms14049.")\]), the normalized dispersion is obtained by scaling with the mean and standard deviation of the dispersions for genes falling into a given bin for mean expression of genes. This means that for each bin of mean expression, highly variable genes are selected.

For `flavor='seurat_v3'`/`'seurat_v3_paper'` \[[Stuart *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id65 "Tim Stuart, Andrew Butler, Paul Hoffman, Christoph Hafemeister, Efthymia Papalexi, William M. Mauck, Yuhan Hao, Marlon Stoeckius, Peter Smibert, and Rahul Satija. Comprehensive integration of single-cell data. Cell, 177(7):1888–1902.e21, jun 2019. URL: https://doi.org/10.1016/j.cell.2019.05.031, doi:10.1016/j.cell.2019.05.031.")\], a normalized variance for each gene is computed. First, the data are standardized (i.e., z-score normalization per feature) with a regularized standard deviation. Next, the normalized variance is computed as the variance of each gene after the transformation. Genes are ranked by the normalized variance. Only if `batch` is not `None`, the two flavors differ: For `flavor='seurat_v3'`, genes are first sorted by the median (across batches) rank, with ties broken by the number of batches a gene is a HVG. For `flavor='seurat_v3_paper'`, genes are first sorted by the number of batches a gene is a HVG, with ties broken by the median (across batches) rank.

The following may help when comparing to Seurat’s naming: If `batch=None` and `flavor='seurat'`, this mimics Seurat’s `FindVariableFeatures(…, method='mean.var.plot')`. If `batch=None` and `flavor='seurat_v3'`/`flavor='seurat_v3_paper'`, this mimics Seurat’s `FindVariableFeatures(..., method='vst')`. If `batch` is not `None` and `flavor='seurat_v3_paper'`, this mimics Seurat’s `SelectIntegrationFeatures`.

See also `scanpy.experimental.pp._highly_variable_genes` for additional flavors (e.g. Pearson residuals).

| Array type                                                                                                                                                                                                                                                                                                | supported                                              | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                    | ✅                                                     | ✅                                                                                                                               |
| [`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") / [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") | ✅                                                     | ✅                                                                                                                               |
| [`scipy.sparse.csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") / [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") | ✅                                                     | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                      | ✅[\[\*\]](#array-support-pp-highly-variable-genes-xp) | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

\[[\*](#array-support-pp-highly-variable-genes-xp-ref-0)\]

Except for `flavor='seurat_v3'` with a `batch_key`.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to use for expression values. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

**n_top_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of highly-variable genes to keep. Mandatory if `flavor='seurat_v3'`.

**min_mean** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0125`)  
If `n_top_genes` unequals `None`, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if `flavor='seurat_v3'`.

**max_mean** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `3`)  
If `n_top_genes` unequals `None`, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if `flavor='seurat_v3'`.

**min_disp** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.5`)  
If `n_top_genes` unequals `None`, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if `flavor='seurat_v3'`.

**max_disp** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `inf`)  
If `n_top_genes` unequals `None`, this and all other cutoffs for the means and the normalized dispersions are ignored. Ignored if `flavor='seurat_v3'`.

**span** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.3`)  
The fraction of the data (cells) used when estimating the variance in the loess model fit if `flavor='seurat_v3'`.

**n_bins** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)  
Number of bins for binning the mean gene expression. Normalization is done with respect to each bin. If just a single gene falls into a bin, the normalized dispersion is artificially set to 1. You’ll be informed about this if you set `settings.verbosity = 4`.

**flavor** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'seurat'`, `'cell_ranger'`, `'seurat_v3'`, `'seurat_v3_paper'`\] \| `Default` (default: `'seurat' (sc.settings.preset='scanpy-v1' – changes in 2.0)`)  
Choose the flavor for identifying highly variable genes (default depends on [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset") property [`highly_variable_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.highly_variable_genes.html#scanpy.Preset.highly_variable_genes "scanpy.Preset.highly_variable_genes")). For the dispersion based methods in their default workflows, `'seurat'` passes the cutoffs whereas `'cell_ranger'` passes `n_top_genes`.

**subset** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Inplace subset to highly-variable genes if `True` otherwise merely indicate highly variable genes.

**batch** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If specified (e.g. `A.obs['batch']`), highly-variable genes are selected within each batch separately and merged. This simple process avoids the selection of batch-specific genes and acts as a lightweight batch correction method. For all flavors, except `seurat_v3`, genes are first sorted by how many batches they are a HVG. For dispersion-based flavors ties are broken by normalized dispersion. For `flavor = 'seurat_v3_paper'`, ties are broken by the median (across batches) rank based on within-batch normalized variance.

**filter_unexpressed_genes** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True`, remove genes that are not expressed in at least one cell from highly variable genes computation (does NOT remove the gene in-place). Disabled by default and ignored if `batch` is set, since filtering always enabled for batch-aware mode.

**check_values** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Check if counts in selected layer are integers. A Warning is returned if set to True. Only used if `flavor='seurat_v3'`/`'seurat_v3_paper'`.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the metrics. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the metrics is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to the `.var` columns and `.uns['hvg']` listed below.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Use `out=True` instead of `inplace=False`.

Whether to place calculated metrics in `.var` or return them.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `batch` instead, e.g. `batch=A.obs['b']` for `batch_key='b'`.

The name of a `.obs` column, i.e. `batch_key='b'` is `batch=A.obs['b']`.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns a [`pandas.DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") with calculated metrics if `out=True`, else `None`. Otherwise sets the following fields:

`adata.uns['hvg']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
`{'flavor': flavor}`

`adata.var['highly_variable']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `bool`)  
boolean indicator of highly-variable genes

`adata.var['means']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
means per gene

`adata.var['dispersions']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
For dispersion-based flavors, dispersions per gene

`adata.var['dispersions_norm']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
For dispersion-based flavors, normalized dispersions per gene

`adata.var['variances']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
For `flavor='seurat_v3'`/`'seurat_v3_paper'`, variance per gene

`adata.var['variances_norm']`/`'seurat_v3_paper'`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
For `flavor='seurat_v3'`/`'seurat_v3_paper'`, normalized variance per gene, averaged in the case of multiple batches

`adata.var['highly_variable_rank']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
For `flavor='seurat_v3'`/`'seurat_v3_paper'`, rank of the gene according to normalized variance, in case of multiple batches description above

`adata.var['highly_variable_nbatches']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `int`)  
If `batch` is given, this denotes in how many batches genes are detected as HVG

`adata.var['highly_variable_intersection']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `bool`)  
If `batch` is given, this denotes the genes that are highly variable in all batches

`adata.uns['hvg']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
Dictionary with a `'flavor'` entry recording the `flavor` used. [`scanpy.pl.highly_variable_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.highly_variable_genes.html#scanpy.pl.highly_variable_genes "scanpy.pl.highly_variable_genes") reads it to decide whether to plot dispersions or variances
