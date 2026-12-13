# scvi.model.base.RNASeqMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html

# scvi.model.base.RNASeqMixin

class scvi.model.base.RNASeqMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L45-L968)
General purpose methods for RNA-seq analysis.

## Methods table

|                                                                                                                                                                              |                                                                              |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| [`differential_expression`](#scvi.model.base.RNASeqMixin.differential_expression "scvi.model.base.RNASeqMixin.differential_expression")(\[adata, groupby, ...\])             | A unified method for differential expression analysis.                       |
| [`get_feature_correlation_matrix`](#scvi.model.base.RNASeqMixin.get_feature_correlation_matrix "scvi.model.base.RNASeqMixin.get_feature_correlation_matrix")(\[adata, ...\]) | Generate gene-gene correlation matrix using scvi uncertainty and expression. |
| [`get_importance_weights`](#scvi.model.base.RNASeqMixin.get_importance_weights "scvi.model.base.RNASeqMixin.get_importance_weights")(adata, indices, qz, ...)                | Computes importance weights for the given samples.                           |
| [`get_latent_library_size`](#scvi.model.base.RNASeqMixin.get_latent_library_size "scvi.model.base.RNASeqMixin.get_latent_library_size")(\[adata, indices, ...\])             | Returns the latent library size for each cell.                               |
| [`get_likelihood_parameters`](#scvi.model.base.RNASeqMixin.get_likelihood_parameters "scvi.model.base.RNASeqMixin.get_likelihood_parameters")(\[adata, indices, ...\])       | Estimates for the parameters of the likelihood \\p(x \mid z)\\.              |
| [`get_normalized_expression`](#scvi.model.base.RNASeqMixin.get_normalized_expression "scvi.model.base.RNASeqMixin.get_normalized_expression")(\[adata, indices, ...\])       | Returns the normalized (decoded) gene expression.                            |
| [`posterior_predictive_sample`](#scvi.model.base.RNASeqMixin.posterior_predictive_sample "scvi.model.base.RNASeqMixin.posterior_predictive_sample")(\[adata, ...\])          | Generate predictive samples from the posterior predictive distribution.      |

## Methods

RNASeqMixin.differential_expression(*adata=None*, *groupby=None*, *group1=None*, *group2=None*, *idx1=None*, *idx2=None*, *mode='vanilla'*, *delta=0.25*, *batch_size=None*, *all_stats=True*, *batch_correction=False*, *batchid1=None*, *batchid2=None*, *fdr_target=0.05*, *silent=False*, *weights='uniform'*, *filter_outlier_cells=False*, *importance_weighting_kwargs=None*, *dataloader=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L369-L500)
A unified method for differential expression analysis.

Implements `'vanilla'` DE \[[Lopez *et al.*, 2018](https://docs.scvi-tools.org/en/stable/references.html#id24 "Romain Lopez, Jeffrey Regier, Michael B. Cole, Michael I. Jordan, and Nir Yosef. Deep generative modeling for single-cell transcriptomics. Nature Methods, 15(12):1053–1058, November 2018. doi:10.1038/s41592-018-0229-2.")\] and `'change'` mode DE \[[Boyeau *et al.*, 2019](https://docs.scvi-tools.org/en/stable/references.html#id14 "Pierre Boyeau, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Deep generative models for detecting differential expression in single cells. Machine Learning in Computational Biology, October 2019. doi:10.1101/794289.")\].

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If None, defaults to the AnnData object used to initialize the model.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The key of the observations grouping to consider.

**group1** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of groups, e.g. \[`'g1'`, `'g2'`, `'g3'`\], to which comparison shall be restricted, or all groups in `groupby` (default).

**group2** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If `None`, compare each group in `group1` to the union of the rest of the groups in `groupby`. If a group identifier, compare with respect to this group.

**idx1** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`idx1` and `idx2` can be used as an alternative to the AnnData keys. Custom identifier for `group1` that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on `adata.obs`, as described in [`pandas.DataFrame.query()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.query.html#pandas.DataFrame.query "(in pandas v3.1)") If `idx1` is not `None`, this option overrides `group1` and `group2`.

**idx2** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Custom identifier for `group2` that has the same properties as `idx1`. By default, includes all cells not specified in `idx1`.

**mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'vanilla'`, `'change'`\] (default: `'vanilla'`)
Method for differential expression. See user guide for full explanation.

**delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.25`)
specific case of region inducing differential expression. In this case, we suppose that \\R \setminus \[-\delta, \delta\]\\ does not induce differential expression (change model default case).

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**all_stats** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Concatenate count statistics (e.g., mean expression group 1) to DE results.

**batch_correction** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to correct for batch effects in DE inference.

**batchid1** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of categories from `batch_key` registered in `setup_anndata`, e.g. \[`'batch1'`, `'batch2'`, `'batch3'`\], for `group1`. Only used if `batch_correction` is `True`, and by default all categories are used.

**batchid2** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Same as `batchid1` for group2. `batchid2` must either have null intersection with `batchid1`, or be exactly equal to `batchid1`. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from `group1` and `group2` are decoded on each group in `group1` and `group2`, respectively.

**fdr_target** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Tag features as DE based on posterior expected false discovery rate.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, disables the progress bar. Default: False.

**weights** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'uniform'`, `'importance'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'uniform'`)
Weights to use for sampling. If `None`, defaults to `"uniform"`.

**filter_outlier_cells** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to filter outlier cells with [`filter_outlier_cells()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.DifferentialComputation.html#scvi.model.base.DifferentialComputation.filter_outlier_cells "scvi.model.base.DifferentialComputation.filter_outlier_cells").

**importance_weighting_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`get_importance_weights()`](#scvi.model.base.RNASeqMixin.get_importance_weights "scvi.model.base.RNASeqMixin.get_importance_weights").

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Inference dataloader to materialize when the model was initialized without AnnData.

**\*\*kwargs**
Keyword args for [`scvi.model.base.DifferentialComputation.get_bayes_factors()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.DifferentialComputation.html#scvi.model.base.DifferentialComputation.get_bayes_factors "scvi.model.base.DifferentialComputation.get_bayes_factors")

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
Differential expression DataFrame.

<!-- -->

RNASeqMixin.get_feature_correlation_matrix(*adata=None*, *indices=None*, *n_samples=10*, *batch_size=64*, *rna_size_factor=1000*, *transform_batch=None*, *correlation_type='spearman'*, *silent=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L715-L795)
Generate gene-gene correlation matrix using scvi uncertainty and expression.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of posterior samples to use for estimation.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `64`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**rna_size_factor** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)
size factor for RNA prior to sampling gamma distribution.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batches to condition on. If transform_batch is:

- None, then real observed batch is used.

- int, then batch transform_batch is used.

- list of int, then values are averaged over provided batches.

**correlation_type** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'spearman'`, `'pearson'`\] (default: `'spearman'`)
One of “pearson”, “spearman”.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, disables the progress bar. Default: False.

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
Gene-gene correlation matrix

<!-- -->

RNASeqMixin.get_importance_weights(*adata*, *indices*, *qz*, *px*, *zs*, *max_cells=1024*, *truncation=False*, *n_mc_samples=500*, *n_mc_samples_per_pass=250*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L54-L159)
Computes importance weights for the given samples.

This method computes importance weights for every latent code in `zs` as a way to encourage latent codes providing high likelihoods across many cells in the considered subpopulation.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Data to use for computing importance weights.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Indices of cells in adata to use.

**distributions**
Dictionary of distributions associated with `indices`.

**qz** [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Variational posterior distributions of the cells, aligned with `indices`.

**px** [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Count distributions of the cells, aligned with `indices`.

**zs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Samples associated with `indices`.

**max_cells** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1024`)
Maximum number of cells used to estimated the importance weights

**truncation** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether importance weights should be truncated. If True, the importance weights are truncated as described in \[[Ionides, 2008](https://docs.scvi-tools.org/en/stable/references.html#id23 "Edward L. Ionides. Truncated importance sampling. Journal of Computational and Graphical Statistics, 17(2):295–311, 2008.")\]. In particular, the provided value is used to threshold importance weights as a way to reduce the variance of the estimator.

**n_mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `500`)
Number of Monte Carlo samples to use for estimating the importance weights, by default 500

**n_mc_samples_per_pass** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `250`)
Number of Monte Carlo samples to use for each pass, by default 250

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
importance_weights Numpy array containing importance weights aligned with the provided `indices`.

Notes

This method assumes a normal prior on the latent space.

<!-- -->

RNASeqMixin.get_latent_library_size(*adata=None*, *indices=None*, *give_mean=True*, *batch_size=None*, *dataloader=None*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L897-L968)
Returns the latent library size for each cell.

This is denoted as \\\ell_n\\ in the scVI paper.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Return the mean or a sample from the posterior distribution.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

RNASeqMixin.get_likelihood_parameters(*adata=None*, *indices=None*, *n_samples=1*, *give_mean=False*, *batch_size=None*, *dataloader=None*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L797-L895)
Estimates for the parameters of the likelihood \\p(x \mid z)\\.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `False`)
Return expected value of parameters or a samples

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

<!-- -->

RNASeqMixin.get_normalized_expression(*adata=None*, *indices=None*, *transform_batch=None*, *gene_list=None*, *library_size=1*, *n_samples=1*, *n_samples_overall=None*, *weights=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*, *silent=True*, *dataloader=None*, *data_loader_kwargs=None*, *\*\*importance_weighting_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L161-L367)
Returns the normalized (decoded) gene expression.

This is denoted as \\\rho_n\\ in the scVI paper.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

**gene_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

**library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'latent'`\] (default: `1`)
Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to `"latent"`, use the latent library size.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Number of posterior samples to use for estimation. Overrides `n_samples`.

**weights** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'uniform'`, `'importance'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Weights to use for sampling. If `None`, defaults to `"uniform"`.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") instead of a [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"). DataFrame includes gene names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, disables the progress bar. Default: False.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**data_loader_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for data loader, in dict form.

**importance_weighting_kwargs**
Keyword arguments passed into [`get_importance_weights()`](#scvi.model.base.RNASeqMixin.get_importance_weights "scvi.model.base.RNASeqMixin.get_importance_weights").

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
If `n_samples` is provided and `return_mean` is False, this method returns a 3d tensor of shape (n_samples, n_cells, n_genes). If `n_samples` is provided and `return_mean` is True, it returns a 2d tensor of shape (n_cells, n_genes). In this case, return type is [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") unless `return_numpy` is True. Otherwise, the method expects `n_samples_overall` to be provided and returns a 2d tensor of shape (n_samples_overall, n_genes).

<!-- -->

RNASeqMixin.posterior_predictive_sample(*adata=None*, *indices=None*, *transform_batch=None*, *n_samples=1*, *gene_list=None*, *batch_size=None*, *dataloader=None*, *silent=True*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L502-L612)
Generate predictive samples from the posterior predictive distribution.

The posterior predictive distribution is denoted as \\p(\hat{x} \mid x)\\, where \\x\\ is the input data and \\\hat{x}\\ is the sampled data.

We sample from this distribution by first sampling `n_samples` times from the posterior distribution \\q(z \mid x)\\ for a given observation, and then sampling from the likelihood \\p(\hat{x} \mid z)\\ for each of these.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object with an equivalent structure to the model’s dataset. If `None`, defaults to the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of the observations in `adata` to use. If `None`, defaults to all the observations.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of Monte Carlo samples to draw from the posterior predictive distribution for each observation.

**gene_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Names of the genes to which to subset. If `None`, defaults to all genes.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size to use for data loading and model inference. Defaults to `scvi.settings.batch_size`. Passed into `BaseModelClass._make_data_loader`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`GCXS`](https://sparse.pydata.org/en/stable/api/GCXS/#sparse.GCXS "(in sparse v0.0.0)")

Returns:
Sparse multidimensional array of shape `(n_obs, n_vars)` if `n_samples == 1`, else `(n_obs, n_vars, n_samples)`.
