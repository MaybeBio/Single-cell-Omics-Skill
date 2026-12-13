# scvi.dataloaders.SemiSupervisedDataSplitter

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html

# scvi.dataloaders.SemiSupervisedDataSplitter

class scvi.dataloaders.SemiSupervisedDataSplitter(*adata_manager=None*, *datamodule=None*, *train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *n_samples_per_label=None*, *pin_memory=False*, *external_indexing=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L381-L624)
Bases: [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")

Creates data loaders `train_set`, `validation_set`, `test_set`.

If ``` train_size + validation_set < 1 ``, then ``test_set ``` is non-empty. The ratio between labeled and unlabeled data in adata will be preserved in the train/test/val sets.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is None, which is practically 0.9 and potentially adding a small last batch to validation cells)

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is None)

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle indices before splitting. If `False`, the val, train, and test set are split in the sequential order of the data according to `validation_size` and `train_size` percentages.

**n_samples_per_label** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of subsamples for each label class to sample per epoch

**pin_memory** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to copy tensors into device-pinned memory before returning them. Passed into [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

**external_indexing** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty. Note that per group (train,valid,test) it will cover both the labeled and unlebeled parts

**\*\*kwargs**
Keyword args for data loader. If adata has labeled data, the data loader class is [`SemiSupervisedDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html#scvi.dataloaders.SemiSupervisedDataLoader "scvi.dataloaders.SemiSupervisedDataLoader"), else the data loader class is [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

Examples

    >>> adata = scvi.data.synthetic_iid()
    >>> scvi.model.SCVI.setup_anndata(adata, labels_key="labels")
    >>> adata_manager = scvi.model.SCVI(adata).adata_manager
    >>> unknown_label = "label_0"
    >>> splitter = SemiSupervisedDataSplitter(adata, unknown_label)
    >>> splitter.setup()
    >>> train_dl = splitter.train_dataloader()

## Attributes table

## Methods table

|                                                                                                                                                      |                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [`setup`](#scvi.dataloaders.SemiSupervisedDataSplitter.setup "scvi.dataloaders.SemiSupervisedDataSplitter.setup")(\[stage\])                         | Split indices in train/test/val sets. |
| [`test_dataloader`](#scvi.dataloaders.SemiSupervisedDataSplitter.test_dataloader "scvi.dataloaders.SemiSupervisedDataSplitter.test_dataloader")()    | Create the test data loader.          |
| [`train_dataloader`](#scvi.dataloaders.SemiSupervisedDataSplitter.train_dataloader "scvi.dataloaders.SemiSupervisedDataSplitter.train_dataloader")() | Create the train data loader.         |
| [`val_dataloader`](#scvi.dataloaders.SemiSupervisedDataSplitter.val_dataloader "scvi.dataloaders.SemiSupervisedDataSplitter.val_dataloader")()       | Create the validation data loader.    |

## Attributes

## Methods

SemiSupervisedDataSplitter.setup(*stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L479-L585)
Split indices in train/test/val sets.

<!-- -->

SemiSupervisedDataSplitter.test_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L612-L624)
Create the test data loader.

<!-- -->

SemiSupervisedDataSplitter.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L587-L596)
Create the train data loader.

<!-- -->

SemiSupervisedDataSplitter.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_data_splitting.py#L598-L610)
Create the validation data loader.
