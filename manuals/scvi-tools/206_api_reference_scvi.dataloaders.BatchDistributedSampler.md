# scvi.dataloaders.BatchDistributedSampler

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html

# scvi.dataloaders.BatchDistributedSampler

class scvi.dataloaders.BatchDistributedSampler(*dataset*, *batch_size=128*, *drop_last=False*, *drop_dataset_tail=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_samplers.py#L6-L89)
Bases: [`DistributedSampler`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.distributed.DistributedSampler "(in PyTorch main (2.13.0a0+git7e49a76 ))")

`EXPERIMENTAL` Sampler that restricts to loading from a subset of the dataset.

In contrast to [`DistributedSampler`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.distributed.DistributedSampler "(in PyTorch main (2.13.0a0+git7e49a76 ))"), retrieves a minibatch of data with one call to the dataset’s `__getitem__` for efficient access to sparse data.

Parameters:
**dataset** [`Dataset`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.Dataset "(in PyTorch main (2.13.0a0+git7e49a76 ))")
[`Dataset`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.Dataset "(in PyTorch main (2.13.0a0+git7e49a76 ))") instance to sample from.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size to load each iteration for each replica. Thus, the effective minibatch size is `batch_size` \* `num_replicas`.

**drop_last** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True` and the dataset is not evenly divisible by `batch_size`, the last incomplete batch is dropped. If `False` and the dataset is not evenly divisible by `batch_size`, then the last batch will be smaller than `batch_size`.

**drop_dataset_tail** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True` the sampler will drop the tail of the dataset to make it evenly divisible by the number of replicas. If `False`, then the sampler will add extra indices to make the dataset evenly divisible by the number of replicas.

**\*\*kwargs**
Additional keyword arguments passed into [`DistributedSampler`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.distributed.DistributedSampler "(in PyTorch main (2.13.0a0+git7e49a76 ))").

## Methods table

## Methods
