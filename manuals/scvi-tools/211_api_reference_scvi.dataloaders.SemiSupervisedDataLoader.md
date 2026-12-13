# scvi.dataloaders.SemiSupervisedDataLoader

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html

# scvi.dataloaders.SemiSupervisedDataLoader

class scvi.dataloaders.SemiSupervisedDataLoader(*adata_manager*, *n_samples_per_label=None*, *indices=None*, *shuffle=False*, *batch_size=128*, *data_and_attributes=None*, *drop_last=False*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_semi_dataloader.py#L11-L114)
Bases: [`ConcatDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.ConcatDataLoader.html#scvi.dataloaders.ConcatDataLoader "scvi.dataloaders._concat_dataloader.ConcatDataLoader")

DataLoader that supports semisupervised training.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**n_samples_per_label** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The indices of the observations in the adata to load

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether the data should be shuffled

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
minibatch size to load each iteration

**data_and_attributes** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary with keys representing keys in data registry (`adata_manager.data_registry`) and value equal to desired numpy loading type (later made into torch tensor). If `None`, defaults to all registered data.

**data_loader_kwargs**
Keyword arguments for [`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

## Attributes table

|                                                                                                                                                   |     |
|---------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`dataset`](#scvi.dataloaders.SemiSupervisedDataLoader.dataset "scvi.dataloaders.SemiSupervisedDataLoader.dataset")                               |     |
| [`batch_size`](#scvi.dataloaders.SemiSupervisedDataLoader.batch_size "scvi.dataloaders.SemiSupervisedDataLoader.batch_size")                      |     |
| [`num_workers`](#scvi.dataloaders.SemiSupervisedDataLoader.num_workers "scvi.dataloaders.SemiSupervisedDataLoader.num_workers")                   |     |
| [`pin_memory`](#scvi.dataloaders.SemiSupervisedDataLoader.pin_memory "scvi.dataloaders.SemiSupervisedDataLoader.pin_memory")                      |     |
| [`drop_last`](#scvi.dataloaders.SemiSupervisedDataLoader.drop_last "scvi.dataloaders.SemiSupervisedDataLoader.drop_last")                         |     |
| [`timeout`](#scvi.dataloaders.SemiSupervisedDataLoader.timeout "scvi.dataloaders.SemiSupervisedDataLoader.timeout")                               |     |
| [`sampler`](#scvi.dataloaders.SemiSupervisedDataLoader.sampler "scvi.dataloaders.SemiSupervisedDataLoader.sampler")                               |     |
| [`pin_memory_device`](#scvi.dataloaders.SemiSupervisedDataLoader.pin_memory_device "scvi.dataloaders.SemiSupervisedDataLoader.pin_memory_device") |     |
| [`prefetch_factor`](#scvi.dataloaders.SemiSupervisedDataLoader.prefetch_factor "scvi.dataloaders.SemiSupervisedDataLoader.prefetch_factor")       |     |

## Methods table

|                                                                                                                                                  |                                                                                    |
|--------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`resample_labels`](#scvi.dataloaders.SemiSupervisedDataLoader.resample_labels "scvi.dataloaders.SemiSupervisedDataLoader.resample_labels")()    | Resamples the labeled data.                                                        |
| [`subsample_labels`](#scvi.dataloaders.SemiSupervisedDataLoader.subsample_labels "scvi.dataloaders.SemiSupervisedDataLoader.subsample_labels")() | Subsamples each label class by taking up to n_samples_per_label samples per class. |

## Attributes

SemiSupervisedDataLoader.dataset

<!-- -->

SemiSupervisedDataLoader.batch_size

<!-- -->

SemiSupervisedDataLoader.num_workers

<!-- -->

SemiSupervisedDataLoader.pin_memory

<!-- -->

SemiSupervisedDataLoader.drop_last

<!-- -->

SemiSupervisedDataLoader.timeout

<!-- -->

SemiSupervisedDataLoader.sampler

<!-- -->

SemiSupervisedDataLoader.pin_memory_device

<!-- -->

SemiSupervisedDataLoader.prefetch_factor

## Methods

SemiSupervisedDataLoader.resample_labels()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_semi_dataloader.py#L85-L99)
Resamples the labeled data.

<!-- -->

SemiSupervisedDataLoader.subsample_labels()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_semi_dataloader.py#L101-L114)
Subsamples each label class by taking up to n_samples_per_label samples per class.
