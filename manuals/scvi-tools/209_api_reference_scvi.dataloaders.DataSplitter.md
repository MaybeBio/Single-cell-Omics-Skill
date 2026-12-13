# scvi.dataloaders.DataSplitter

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html

# scvi.dataloaders.DataSplitter

class scvi.dataloaders.DataSplitter(*adata_manager*, *train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *load_sparse_tensor=False*, *pin_memory=False*, *external_indexing=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L202-L378)
Bases: [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")

Creates data loaders `train_set`, `validation_set`, `test_set`.

If `train_size + validation_set < 1`, then `test_set` is non-empty.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is None, which is practically 0.9 and potentially adding a small last batch to validation cells)

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is None)

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle indices before splitting. If `False`, the val, train, and test set are split in the sequential order of the data according to `validation_size` and `train_size` percentages.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads sparse CSR or CSC arrays in the input dataset as sparse [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to significant speedups in transferring data to GPUs, depending on the sparsity of the data.

**pin_memory** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to copy tensors into device-pinned memory before returning them. Passed into [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

**external_indexing** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty.

**\*\*kwargs**
Keyword args for data loader. If adata has labeled data, the data loader class is [`SemiSupervisedDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html#scvi.dataloaders.SemiSupervisedDataLoader "scvi.dataloaders.SemiSupervisedDataLoader"), else the data loader class is [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

Examples

    >>> adata = scvi.data.synthetic_iid()
    >>> scvi.model.SCVI.setup_anndata(adata)
    >>> adata_manager = scvi.model.SCVI(adata).adata_manager
    >>> splitter = DataSplitter(adata)
    >>> splitter.setup()
    >>> train_dl = splitter.train_dataloader()

## Attributes table

## Methods table

|                                                                                                                                                                    |                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`on_after_batch_transfer`](#scvi.dataloaders.DataSplitter.on_after_batch_transfer "scvi.dataloaders.DataSplitter.on_after_batch_transfer")(batch, dataloader_idx) | Converts sparse tensors to dense if necessary.                              |
| [`setup`](#scvi.dataloaders.DataSplitter.setup "scvi.dataloaders.DataSplitter.setup")(\[stage\])                                                                   | Split indices in train/test/val sets.                                       |
| [`test_dataloader`](#scvi.dataloaders.DataSplitter.test_dataloader "scvi.dataloaders.DataSplitter.test_dataloader")()                                              | Create a test data loader.                                                  |
| [`train_dataloader`](#scvi.dataloaders.DataSplitter.train_dataloader "scvi.dataloaders.DataSplitter.train_dataloader")()                                           | Create a train data loader.                                                 |
| [`transfer_batch_to_device`](#scvi.dataloaders.DataSplitter.transfer_batch_to_device "scvi.dataloaders.DataSplitter.transfer_batch_to_device")(batch, device, ...) | Densifies sparse tensors before the transfer if the device can't hold them. |
| [`val_dataloader`](#scvi.dataloaders.DataSplitter.val_dataloader "scvi.dataloaders.DataSplitter.val_dataloader")()                                                 | Create validation data loader.                                              |

## Attributes

## Methods

DataSplitter.on_after_batch_transfer(*batch*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L370-L378)
Converts sparse tensors to dense if necessary.

<!-- -->

DataSplitter.setup(*stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L287-L307)
Split indices in train/test/val sets.

<!-- -->

DataSplitter.test_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L336-L349)
Create a test data loader.

<!-- -->

DataSplitter.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L309-L319)
Create a train data loader.

<!-- -->

DataSplitter.transfer_batch_to_device(*batch*, *device*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L351-L368)
Densifies sparse tensors before the transfer if the device can’t hold them.

MPS has no sparse CSR/CSC tensor support at all (unlike a missing single-op kernel, the whole layout is unimplemented there), so the default transfer would crash trying to move the still-sparse tensor onto the device; densify first in that case.

<!-- -->

DataSplitter.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L321-L334)
Create validation data loader.
