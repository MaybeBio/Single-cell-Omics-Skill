# scvi.dataloaders.AnnDataLoader

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html

# scvi.dataloaders.AnnDataLoader

class scvi.dataloaders.AnnDataLoader(*adata_manager*, *indices=None*, *batch_size=128*, *shuffle=False*, *sampler=None*, *drop_last=False*, *drop_dataset_tail=False*, *data_and_attributes=None*, *iter_ndarray=False*, *distributed_sampler=False*, *load_sparse_tensor=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_ann_dataloader.py#L21-L138)
Bases: [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

DataLoader for loading tensors from AnnData objects.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object with a registered AnnData object.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The indices of the observations in `adata_manager.adata` to load.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size to load each iteration. If `distributed_sampler` is `True`, refers to the minibatch size per replica. Thus, the effective minibatch size is `batch_size` \* `num_replicas`.

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether the dataset should be shuffled prior to sampling.

**sampler** [`Sampler`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.Sampler "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Defines the strategy to draw samples from the dataset. Can be any Iterable with \_\_len\_\_ implemented. If specified, shuffle must not be specified. By default, we use a custom sampler that is designed to get a minibatch of data with one call to \_\_getitem\_\_.

**drop_last** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True` and the dataset is not evenly divisible by `batch_size`, the last incomplete batch is dropped. If `False` and the dataset is not evenly divisible by `batch_size`, then the last batch will be smaller than `batch_size`.

**drop_dataset_tail** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Only used if `distributed_sampler` is `True`. If `True` the sampler will drop the tail of the dataset to make it evenly divisible by the number of replicas. If `False`, then the sampler will add extra indices to make the dataset evenly divisible by the number of replicas.

**data_and_attributes** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary with keys representing keys in data registry (`adata_manager.data_registry`) and value equal to desired numpy loading type (later made into torch tensor) or list of such keys. A list can be used to subset to certain keys in the event that more tensors than needed have been registered. If `None`, defaults to all registered data.

**iter_ndarray** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to iterate over numpy arrays instead of torch tensors

**distributed_sampler** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` Whether to use [`BatchDistributedSampler`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html#scvi.dataloaders.BatchDistributedSampler "scvi.dataloaders.BatchDistributedSampler") as the sampler. If `True`, `sampler` must be `None`.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads data with sparse CSR or CSC layout as a [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

**\*\*kwargs**
Additional keyword arguments passed into [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))").

Notes

If `sampler` is not specified, a [`BatchSampler`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.BatchSampler "(in PyTorch main (2.13.0a0+git7e49a76 ))") instance is passed in as the sampler, which retrieves a minibatch of data with one call to `__getitem__` on [`AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data.AnnTorchDataset"). This is useful for fast access to sparse matrices as retrieving single observations and then collating is inefficient.

## Attributes table

|                                                                                                                             |     |
|-----------------------------------------------------------------------------------------------------------------------------|-----|
| [`dataset`](#scvi.dataloaders.AnnDataLoader.dataset "scvi.dataloaders.AnnDataLoader.dataset")                               |     |
| [`batch_size`](#scvi.dataloaders.AnnDataLoader.batch_size "scvi.dataloaders.AnnDataLoader.batch_size")                      |     |
| [`num_workers`](#scvi.dataloaders.AnnDataLoader.num_workers "scvi.dataloaders.AnnDataLoader.num_workers")                   |     |
| [`pin_memory`](#scvi.dataloaders.AnnDataLoader.pin_memory "scvi.dataloaders.AnnDataLoader.pin_memory")                      |     |
| [`drop_last`](#scvi.dataloaders.AnnDataLoader.drop_last "scvi.dataloaders.AnnDataLoader.drop_last")                         |     |
| [`timeout`](#scvi.dataloaders.AnnDataLoader.timeout "scvi.dataloaders.AnnDataLoader.timeout")                               |     |
| [`sampler`](#scvi.dataloaders.AnnDataLoader.sampler "scvi.dataloaders.AnnDataLoader.sampler")                               |     |
| [`pin_memory_device`](#scvi.dataloaders.AnnDataLoader.pin_memory_device "scvi.dataloaders.AnnDataLoader.pin_memory_device") |     |
| [`prefetch_factor`](#scvi.dataloaders.AnnDataLoader.prefetch_factor "scvi.dataloaders.AnnDataLoader.prefetch_factor")       |     |

## Methods table

## Attributes

AnnDataLoader.dataset

<!-- -->

AnnDataLoader.batch_size

<!-- -->

AnnDataLoader.num_workers

<!-- -->

AnnDataLoader.pin_memory

<!-- -->

AnnDataLoader.drop_last

<!-- -->

AnnDataLoader.timeout

<!-- -->

AnnDataLoader.sampler

<!-- -->

AnnDataLoader.pin_memory_device

<!-- -->

AnnDataLoader.prefetch_factor

## Methods
