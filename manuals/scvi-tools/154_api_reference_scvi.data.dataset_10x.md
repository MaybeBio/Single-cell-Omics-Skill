# scvi.data.dataset_10x

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.dataset_10x.html

# scvi.data.dataset_10x

scvi.data.dataset_10x(*dataset_name=None*, *filename=None*, *save_path='data/10X'*, *url=None*, *return_filtered=True*, *remove_extracted_data=False*, *\*\*scanpy_read_10x_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L70-L125)
Loads a file from [10x](http://cf.10xgenomics.com/) website.

Parameters:
**dataset_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the dataset file. Has to be one of: “frozen_pbmc_donor_a”, “frozen_pbmc_donor_b”, “frozen_pbmc_donor_c”, “fresh_68k_pbmc_donor_a”, “cd14_monocytes”, “b_cells”, “cd34”, “cd56_nk”, “cd4_t_helper”, “regulatory_t”, “naive_t”, “memory_t”, “cytotoxic_t”, “naive_cytotoxic”, “pbmc8k”, “pbmc4k”, “t_3k”, “t_4k”, “neuron_9k”, “pbmc_1k_protein_v3”, “pbmc_10k_protein_v3”, “malt_10k_protein_v3”, “pbmc_1k_v2”, “pbmc_1k_v3”, “pbmc_10k_v3”, “hgmm_1k_v2”, “hgmm_1k_v3”, “hgmm_5k_v3”, “hgmm_10k_v3”, “neuron_1k_v2”, “neuron_1k_v3”, “neuron_10k_v3”, “heart_1k_v2”, “heart_1k_v3”, “heart_10k_v3”, 5k_pbmc_protein_v3”, “5k_pbmc_protein_v3_nextgem”, 1M_neurons”.

**filename** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
manually overrides of the filename to write to.

**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/10X'`)
Location to use when saving/loading the data.

**url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `None`)
manual override of the download remote location. Note that we already provide urls for most 10X datasets, which are automatically formed only using the `dataset_name`.

**return_filtered** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Either `filtered` data or `raw` data.

**remove_extracted_data** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to remove extracted archives in the case of `.tar.gz` downloads.

**\*\*scanpy_read_10x_kwargs**
Kwargs for scanpy’s read_10x function

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
adata initialized with 10x data

Examples

    >>> import scvi
    >>> neuron = scvi.data.dataset10X("neuron_9k")
