# scvi.external.gimvi._task.CyclicMultiDataLoader

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.gimvi._task.CyclicMultiDataLoader.html

# scvi.external.gimvi.\_task.CyclicMultiDataLoader

class scvi.external.gimvi.\_task.CyclicMultiDataLoader(*data_loaders*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_task.py#L156-L195)
Bases: [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Combine multiple data loaders by cycling shorter loaders to match the longest one.

## Attributes table

|                                                                                                                                                               |     |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`dataset`](#scvi.external.gimvi._task.CyclicMultiDataLoader.dataset "scvi.external.gimvi._task.CyclicMultiDataLoader.dataset")                               |     |
| [`batch_size`](#scvi.external.gimvi._task.CyclicMultiDataLoader.batch_size "scvi.external.gimvi._task.CyclicMultiDataLoader.batch_size")                      |     |
| [`num_workers`](#scvi.external.gimvi._task.CyclicMultiDataLoader.num_workers "scvi.external.gimvi._task.CyclicMultiDataLoader.num_workers")                   |     |
| [`pin_memory`](#scvi.external.gimvi._task.CyclicMultiDataLoader.pin_memory "scvi.external.gimvi._task.CyclicMultiDataLoader.pin_memory")                      |     |
| [`drop_last`](#scvi.external.gimvi._task.CyclicMultiDataLoader.drop_last "scvi.external.gimvi._task.CyclicMultiDataLoader.drop_last")                         |     |
| [`timeout`](#scvi.external.gimvi._task.CyclicMultiDataLoader.timeout "scvi.external.gimvi._task.CyclicMultiDataLoader.timeout")                               |     |
| [`sampler`](#scvi.external.gimvi._task.CyclicMultiDataLoader.sampler "scvi.external.gimvi._task.CyclicMultiDataLoader.sampler")                               |     |
| [`pin_memory_device`](#scvi.external.gimvi._task.CyclicMultiDataLoader.pin_memory_device "scvi.external.gimvi._task.CyclicMultiDataLoader.pin_memory_device") |     |
| [`prefetch_factor`](#scvi.external.gimvi._task.CyclicMultiDataLoader.prefetch_factor "scvi.external.gimvi._task.CyclicMultiDataLoader.prefetch_factor")       |     |

## Methods table

## Attributes

CyclicMultiDataLoader.dataset

<!-- -->

CyclicMultiDataLoader.batch_size

<!-- -->

CyclicMultiDataLoader.num_workers

<!-- -->

CyclicMultiDataLoader.pin_memory

<!-- -->

CyclicMultiDataLoader.drop_last

<!-- -->

CyclicMultiDataLoader.timeout

<!-- -->

CyclicMultiDataLoader.sampler

<!-- -->

CyclicMultiDataLoader.pin_memory_device

<!-- -->

CyclicMultiDataLoader.prefetch_factor

## Methods
