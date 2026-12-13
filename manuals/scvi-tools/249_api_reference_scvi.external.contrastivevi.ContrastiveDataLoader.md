# scvi.external.contrastivevi.ContrastiveDataLoader

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataLoader.html

# scvi.external.contrastivevi.ContrastiveDataLoader

class scvi.external.contrastivevi.ContrastiveDataLoader(*adata_manager*, *background_indices*, *target_indices*, *shuffle=False*, *batch_size=128*, *data_and_attributes=None*, *drop_last=False*, *distributed_sampler=False*, *load_sparse_tensor=False*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_dataloader.py#L30-L123)
Bases: [`ConcatDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.ConcatDataLoader.html#scvi.dataloaders.ConcatDataLoader "scvi.dataloaders._concat_dataloader.ConcatDataLoader")

Dataloader to load background and target data for contrastive analysis.

Each iteration of the dataloader returns a dictionary containing background and target data points, indexed by “background” and “target”, respectively.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**background_indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Indices for background samples in the adata.

**target_indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Indices for target samples in the adata.

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether the data should be shuffled.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Mini-batch size to load for background and target data.

**data_and_attributes** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary with keys representing keys in data registry (`adata_manager.data_registry`) and value equal to desired numpy loading type (later made into torch tensor). If `None`, defaults to all registered data.

**drop_last** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `False`)
If `int`, drops the last batch if its length is less than `drop_last`. If `drop_last == True`, drops last non-full batch. If `drop_last == False`, iterate over all batches.

**distributed_sampler** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` Whether to use [`BatchDistributedSampler`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html#scvi.dataloaders.BatchDistributedSampler "scvi.dataloaders.BatchDistributedSampler") as the sampler. If `True`, `sampler` must be `None`. Not applicable here.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads data with sparse CSR or CSC layout as a [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data. Not applicable here.

**\*\*data_loader_kwargs** Keyword arguments for `torch.utils.data.DataLoader`.

## Attributes table

|                                                                                                                                                                   |     |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`dataset`](#scvi.external.contrastivevi.ContrastiveDataLoader.dataset "scvi.external.contrastivevi.ContrastiveDataLoader.dataset")                               |     |
| [`batch_size`](#scvi.external.contrastivevi.ContrastiveDataLoader.batch_size "scvi.external.contrastivevi.ContrastiveDataLoader.batch_size")                      |     |
| [`num_workers`](#scvi.external.contrastivevi.ContrastiveDataLoader.num_workers "scvi.external.contrastivevi.ContrastiveDataLoader.num_workers")                   |     |
| [`pin_memory`](#scvi.external.contrastivevi.ContrastiveDataLoader.pin_memory "scvi.external.contrastivevi.ContrastiveDataLoader.pin_memory")                      |     |
| [`drop_last`](#scvi.external.contrastivevi.ContrastiveDataLoader.drop_last "scvi.external.contrastivevi.ContrastiveDataLoader.drop_last")                         |     |
| [`timeout`](#scvi.external.contrastivevi.ContrastiveDataLoader.timeout "scvi.external.contrastivevi.ContrastiveDataLoader.timeout")                               |     |
| [`sampler`](#scvi.external.contrastivevi.ContrastiveDataLoader.sampler "scvi.external.contrastivevi.ContrastiveDataLoader.sampler")                               |     |
| [`pin_memory_device`](#scvi.external.contrastivevi.ContrastiveDataLoader.pin_memory_device "scvi.external.contrastivevi.ContrastiveDataLoader.pin_memory_device") |     |
| [`prefetch_factor`](#scvi.external.contrastivevi.ContrastiveDataLoader.prefetch_factor "scvi.external.contrastivevi.ContrastiveDataLoader.prefetch_factor")       |     |

## Methods table

## Attributes

ContrastiveDataLoader.dataset

<!-- -->

ContrastiveDataLoader.batch_size

<!-- -->

ContrastiveDataLoader.num_workers

<!-- -->

ContrastiveDataLoader.pin_memory

<!-- -->

ContrastiveDataLoader.drop_last

<!-- -->

ContrastiveDataLoader.timeout

<!-- -->

ContrastiveDataLoader.sampler

<!-- -->

ContrastiveDataLoader.pin_memory_device

<!-- -->

ContrastiveDataLoader.prefetch_factor

## Methods
