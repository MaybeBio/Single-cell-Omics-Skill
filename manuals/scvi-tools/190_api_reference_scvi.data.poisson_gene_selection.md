# scvi.data.poisson_gene_selection

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.poisson_gene_selection.html

# scvi.data.poisson_gene_selection

scvi.data.poisson_gene_selection(*adata*, *layer=None*, *n_top_genes=4000*, *accelerator='auto'*, *device='auto'*, *subset=False*, *inplace=True*, *n_samples=10000*, *batch_key=None*, *silent=False*, *minibatch_size=5000*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_preprocessing.py#L33-L250)
Rank and select genes based on the enrichment of zero counts.

Enrichment is considered by comparing data to a Poisson count model. This is based on M3Drop: [tallulandrews/M3Drop](https://github.com/tallulandrews/M3Drop) The method accounts for library size internally, a raw count matrix should be provided.

Instead of Z-test, enrichment of zeros is quantified by posterior probabilities from a binomial model, computed through sampling.

Parameters:
**adata**
AnnData object (with sparse X matrix).

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If provided, use `adata.layers[layer]` for expression values instead of `adata.X`.

**n_top_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `4000`)
How many variable genes to select.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**device** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**subset** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Inplace subset to highly-variable genes if `True` otherwise merely indicates highly variable genes.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to place calculated metrics in `.var` or return them.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10000`)
The number of Binomial samples to use to estimate the posterior probability of enrichment of zeros for each gene.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `None`)
key in adata.obs that contains batch info. If None, do not use batch info. Default: `None`.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, disables the progress bar.

**minibatch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5000`)
Size of temporary matrix for incremental calculation. Larger is faster but requires more RAM or GPU memory. (The default should be fine unless there are hundreds of millions cells or millions of genes.)

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Depending on `inplace` returns calculated metrics ([`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")) or updates `.var` with the following fields

-highly_variable ([`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)"))
boolean indicator of highly-variable genes

**observed_fraction_zeros**
fraction of observed zeros per gene

**expected_fraction_zeros**
expected fraction of observed zeros per gene

-prob_zero_enrichment ([`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"))
Probability of zero enrichment, median across batches in the case of multiple batches

-prob_zero_enrichment_rank ([`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"))
Rank of the gene according to probability of zero enrichment, median rank in the case of multiple batches

-prob_zero_enriched_nbatches ([`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"))
If batch_key is given, this denotes in how many batches genes are detected as zero enriched
