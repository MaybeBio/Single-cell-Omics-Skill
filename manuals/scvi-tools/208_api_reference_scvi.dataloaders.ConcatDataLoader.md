# scvi.dataloaders.ConcatDataLoader

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.ConcatDataLoader.html

# scvi.dataloaders.ConcatDataLoader

class scvi.dataloaders.ConcatDataLoader(*adata_manager*, *indices_list*, *shuffle=False*, *batch_size=128*, *data_and_attributes=None*, *drop_last=False*, *distributed_sampler=False*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_concat_dataloader.py#L11-L95)
Bases: [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

DataLoader that supports a list of list of indices to load.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**indices_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\]
List where each element is a list of indices in the adata to load

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether the data should be shuffled

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
minibatch size to load each iteration

**data_and_attributes** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary with keys representing keys in data registry (`adata_manager.data_registry`) and value equal to desired numpy loading type (later made into torch tensor). If `None`, defaults to all registered data.

**drop_last** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `False`)
If `True` and the dataset is not evenly divisible by `batch_size`, the last incomplete batch is dropped. If `False` and the dataset is not evenly divisible by `batch_size`, then the last batch will be smaller than `batch_size`.

**distributed_sampler** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` Whether to use [`BatchDistributedSampler`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html#scvi.dataloaders.BatchDistributedSampler "scvi.dataloaders.BatchDistributedSampler") as the sampler. If `True`, `sampler` must be `None`.

**data_loader_kwargs**
Keyword arguments for [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

## Attributes table

|                                                                                                                                   |     |
|-----------------------------------------------------------------------------------------------------------------------------------|-----|
| [`dataset`](#scvi.dataloaders.ConcatDataLoader.dataset "scvi.dataloaders.ConcatDataLoader.dataset")                               |     |
| [`batch_size`](#scvi.dataloaders.ConcatDataLoader.batch_size "scvi.dataloaders.ConcatDataLoader.batch_size")                      |     |
| [`num_workers`](#scvi.dataloaders.ConcatDataLoader.num_workers "scvi.dataloaders.ConcatDataLoader.num_workers")                   |     |
| [`pin_memory`](#scvi.dataloaders.ConcatDataLoader.pin_memory "scvi.dataloaders.ConcatDataLoader.pin_memory")                      |     |
| [`drop_last`](#scvi.dataloaders.ConcatDataLoader.drop_last "scvi.dataloaders.ConcatDataLoader.drop_last")                         |     |
| [`timeout`](#scvi.dataloaders.ConcatDataLoader.timeout "scvi.dataloaders.ConcatDataLoader.timeout")                               |     |
| [`sampler`](#scvi.dataloaders.ConcatDataLoader.sampler "scvi.dataloaders.ConcatDataLoader.sampler")                               |     |
| [`pin_memory_device`](#scvi.dataloaders.ConcatDataLoader.pin_memory_device "scvi.dataloaders.ConcatDataLoader.pin_memory_device") |     |
| [`prefetch_factor`](#scvi.dataloaders.ConcatDataLoader.prefetch_factor "scvi.dataloaders.ConcatDataLoader.prefetch_factor")       |     |

## Methods table

## Attributes

ConcatDataLoader.dataset

<!-- -->

ConcatDataLoader.batch_size

<!-- -->

ConcatDataLoader.num_workers

<!-- -->

ConcatDataLoader.pin_memory

<!-- -->

ConcatDataLoader.drop_last

<!-- -->

ConcatDataLoader.timeout

<!-- -->

ConcatDataLoader.sampler

<!-- -->

ConcatDataLoader.pin_memory_device

<!-- -->

ConcatDataLoader.prefetch_factor

## Methods
