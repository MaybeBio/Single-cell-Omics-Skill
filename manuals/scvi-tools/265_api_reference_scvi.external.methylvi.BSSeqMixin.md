# scvi.external.methylvi.BSSeqMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.BSSeqMixin.html

# scvi.external.methylvi.BSSeqMixin

class scvi.external.methylvi.BSSeqMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L50-L423)
Bases:

General purpose methods for BS-seq analysis.

## Methods table

|                                                                                                                                                                                                         |                                                                                    |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`differential_methylation`](#scvi.external.methylvi.BSSeqMixin.differential_methylation "scvi.external.methylvi.BSSeqMixin.differential_methylation")(\[mdata, groupby, ...\])                         | .                                                                                  |
| [`get_normalized_methylation`](#scvi.external.methylvi.BSSeqMixin.get_normalized_methylation "scvi.external.methylvi.BSSeqMixin.get_normalized_methylation")(\[mdata, indices, ...\])                   | Returns the normalized (decoded) methylation.                                      |
| [`get_specific_normalized_methylation`](#scvi.external.methylvi.BSSeqMixin.get_specific_normalized_methylation "scvi.external.methylvi.BSSeqMixin.get_specific_normalized_methylation")(\[mdata, ...\]) | Convenience function to obtain normalized methylation values for a single context. |

## Methods

BSSeqMixin.differential_methylation(*mdata=None*, *groupby=None*, *group1=None*, *group2=None*, *idx1=None*, *idx2=None*, *mode='vanilla'*, *delta=0.05*, *batch_size=None*, *all_stats=True*, *batch_correction=False*, *batchid1=None*, *batchid2=None*, *fdr_target=0.05*, *silent=False*, *two_sided=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L292-L423)
.

A unified method for differential methylation analysis.

Implements `"vanilla"` DE \[[Lopez *et al.*, 2018](https://docs.scvi-tools.org/en/stable/references.html#id24 "Romain Lopez, Jeffrey Regier, Michael B. Cole, Michael I. Jordan, and Nir Yosef. Deep generative modeling for single-cell transcriptomics. Nature Methods, 15(12):1053–1058, November 2018. doi:10.1038/s41592-018-0229-2.")\]. and `"change"` mode DE \[[Boyeau *et al.*, 2019](https://docs.scvi-tools.org/en/stable/references.html#id14 "Pierre Boyeau, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Deep generative models for detecting differential expression in single cells. Machine Learning in Computational Biology, October 2019. doi:10.1101/794289.")\].

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
MuData object with equivalent structure to initial MuData. If None, defaults to the MuData object used to initialize the model.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The key of the observations grouping to consider.

**group1** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of groups, e.g. \[`'g1'`, `'g2'`, `'g3'`\], to which comparison shall be restricted, or all groups in `groupby` (default).

**group2** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If `None`, compare each group in `group1` to the union of the rest of the groups in `groupby`. If a group identifier, compare with respect to this group.

**idx1** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`idx1` and `idx2` can be used as an alternative to the AnnData keys. Custom identifier for `group1` that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on `adata.obs`, as described in [`pandas.DataFrame.query()`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.query.html#pandas.DataFrame.query "(in pandas v3.1)") If `idx1` is not `None`, this option overrides `group1` and `group2`.

**idx2** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Custom identifier for `group2` that has the same properties as `idx1`. By default, includes all cells not specified in `idx1`.

**mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'vanilla'`, `'change'`\] (default: `'vanilla'`)
Method for differential expression. See user guide for full explanation.

**delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
specific case of region inducing differential expression. In this case, we suppose that \\R \setminus \[-\delta, \delta\]\\ does not induce differential expression (change model default case).

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**all_stats** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Concatenate count statistics (e.g., mean expression group 1) to DE results.

**batch_correction** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to correct for batch effects in DE inference.

**batchid1** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of categories from `batch_key` registered in `setup_anndata`, e.g. \[`'batch1'`, `'batch2'`, `'batch3'`\], for `group1`. Only used if `batch_correction` is `True`, and by default all categories are used.

**batchid2** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Same as `batchid1` for group2. `batchid2` must either have null intersection with `batchid1`, or be exactly equal to `batchid1`. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from `group1` and `group2` are decoded on each group in `group1` and `group2`, respectively.

**fdr_target** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Tag features as DE based on posterior expected false discovery rate.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, disables the progress bar. Default: False.

**two_sided** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to perform a two-sided test, or a one-sided test.

**\*\*kwargs**
Keyword args for [`scvi.model.base.DifferentialComputation.get_bayes_factors()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.DifferentialComputation.html#scvi.model.base.DifferentialComputation.get_bayes_factors "scvi.model.base.DifferentialComputation.get_bayes_factors")

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\] \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
Differential methylation DataFrame with the following columns:

proba_de
the probability of the region being differentially methylated

is_de_fdr
whether the region passes a multiple hypothesis correction procedure with the target_fdr threshold

bayes_factor
Bayes Factor indicating the level of significance of the analysis

effect_size
the effect size, computed as (accessibility in population 2) - (accessibility in population 1)

emp_effect
the empirical effect, based on observed detection rates instead of the estimated accessibility scores from the methylVI model

scale1
the estimated methylation level in population 1

scale2
the estimated methylation level in population 2

emp_mean1
the empirical (observed) methylation level in population 1

emp_mean2
the empirical (observed) methylation level in population 2

<!-- -->

BSSeqMixin.get_normalized_methylation(*mdata=None*, *indices=None*, *region_list=None*, *n_samples=1*, *n_samples_overall=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*, *context=None*, *transform_batch=None*, *\*\*importance_weighting_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L53-L209)
Returns the normalized (decoded) methylation.

This is denoted as \\\mu_n\\ in the methylVI paper.

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
MuData object with equivalent structure to initial Mudata. If `None`, defaults to the MuData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in mdata to use. If `None`, all cells are used.

**region_list** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of regions. This can save memory when working with large datasets and few regions are of interest.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Number of posterior samples to use for estimation. Overrides `n_samples`.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") instead of a [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"). DataFrame includes region names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**context** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If not `None`, returns normalized methylation levels for the specified methylation context. Otherwise, a dictionary with contexts as keys and normalized methylation levels as values is returned.

**transform_batch** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition the decoder on; the encoder always sees the observed batch. If transform_batch is:

- None, then real observed batch is used.

- int or str, then batch transform_batch is used.

- list of int or str, then the decoded methylation is averaged over these batches.

**importance_weighting_kwargs**
Has no effect. Passing any emits a `FutureWarning`; they will no longer be accepted from scvi-tools 1.6.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\]

Returns:
If `n_samples` is provided and `return_mean` is False,
this method returns a 3d tensor of shape (n_samples, n_cells, n_regions). If `n_samples` is provided and `return_mean` is True, it returns a 2d tensor of shape (n_cells, n_regions). In this case, return type is [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") unless `return_numpy` is True. Otherwise, the method expects `n_samples_overall` to be provided and returns a 2d tensor of shape (n_samples_overall, n_regions).

If model was set up using a MuData object, a dictionary is returned with keys corresponding to individual methylation contexts with values determined as described above.

<!-- -->

BSSeqMixin.get_specific_normalized_methylation(*mdata=None*, *context=None*, *indices=None*, *transform_batch=None*, *region_list=None*, *n_samples=1*, *n_samples_overall=None*, *weights=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*, *\*\*importance_weighting_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L211-L290)
Convenience function to obtain normalized methylation values for a single context.

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
MuData object with equivalent structure to initial MuData. If `None`, defaults to the MuData object used to initialize the model.

**context** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `None`)
Methylation context for which to obtain normalized methylation levels.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in mdata to use. If `None`, all cells are used.

**transform_batch** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is:

- None, then real observed batch is used.

- int, then batch transform_batch is used.

**region_list** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of regions. This can save memory when working with large datasets and few regions are of interest.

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
Return a [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") instead of a [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"). DataFrame includes region names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**importance_weighting_kwargs**
Has no effect. Passing any emits a `FutureWarning`; they will no longer be accepted from scvi-tools 1.6.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\]

Returns:
If `n_samples` is provided and `return_mean` is False, this method returns a 3d tensor of shape (n_samples, n_cells, n_regions). If `n_samples` is provided and `return_mean` is True, it returns a 2d tensor of shape (n_cells, n_regions). In this case, return type is [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") unless `return_numpy` is True. Otherwise, the method expects `n_samples_overall` to be provided and returns a 2d tensor of shape (n_samples_overall, n_regions).
