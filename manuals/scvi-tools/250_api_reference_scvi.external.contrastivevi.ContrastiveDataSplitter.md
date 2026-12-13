# scvi.external.contrastivevi.ContrastiveDataSplitter

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataSplitter.html

# scvi.external.contrastivevi.ContrastiveDataSplitter

class scvi.external.contrastivevi.ContrastiveDataSplitter(*adata_manager*, *background_indices*, *target_indices*, *train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *load_sparse_tensor=False*, *pin_memory=False*, *external_indexing=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_data_splitting.py#L14-L218)
Bases: [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders._data_splitting.DataSplitter")

Creates ContrastiveDataLoader for training, validation, and test set.

If `train_size + validation_set < 1` then `test_set` is non-empty.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object that has been created via `setup_anndata`.

**background_indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Indices for background samples in adata.

**target_indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Indices for target samples in adata.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is 0.9)

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
float, or None (default is None)

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle indices before splitting. If `False`, the val, train, and test set are split in the sequential order of the data according to `validation_size` and `train_size` percentages.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, loads sparse CSR or CSC arrays in the input dataset as sparse [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to significant speedups in transferring data to GPUs, depending on the sparsity of the data. Passed into [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

**pin_memory** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to copy tensors into device-pinned memory before returning them. Passed into [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

**external_indexing** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of data split indices in the order of training, validation, and test sets. Validation and test set are not required and can be left empty. Note that per group (train,valid,test) it will cover both the background and target indices

**\*\*kwargs**
Keyword args for data loader. Data loader class is [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader").

## Attributes table

## Methods table

|                                                                                                                                                                      |                                                               |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| [`setup`](#scvi.external.contrastivevi.ContrastiveDataSplitter.setup "scvi.external.contrastivevi.ContrastiveDataSplitter.setup")(\[stage\])                         | Split background and target indices into train/val/test sets. |
| [`test_dataloader`](#scvi.external.contrastivevi.ContrastiveDataSplitter.test_dataloader "scvi.external.contrastivevi.ContrastiveDataSplitter.test_dataloader")()    | Create a test data loader.                                    |
| [`train_dataloader`](#scvi.external.contrastivevi.ContrastiveDataSplitter.train_dataloader "scvi.external.contrastivevi.ContrastiveDataSplitter.train_dataloader")() | Create a train data loader.                                   |
| [`val_dataloader`](#scvi.external.contrastivevi.ContrastiveDataSplitter.val_dataloader "scvi.external.contrastivevi.ContrastiveDataSplitter.val_dataloader")()       | Create validation data loader.                                |

## Attributes

## Methods

ContrastiveDataSplitter.setup(*stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_data_splitting.py#L145-L176)
Split background and target indices into train/val/test sets.

<!-- -->

ContrastiveDataSplitter.test_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_data_splitting.py#L205-L218)
Create a test data loader.

Return type:
[`ContrastiveDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataLoader.html#scvi.external.contrastivevi.ContrastiveDataLoader "scvi.external.contrastivevi._contrastive_dataloader.ContrastiveDataLoader")

<!-- -->

ContrastiveDataSplitter.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_data_splitting.py#L178-L188)
Create a train data loader.

Return type:
[`ContrastiveDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataLoader.html#scvi.external.contrastivevi.ContrastiveDataLoader "scvi.external.contrastivevi._contrastive_dataloader.ContrastiveDataLoader")

<!-- -->

ContrastiveDataSplitter.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_contrastive_data_splitting.py#L190-L203)
Create validation data loader.

Return type:
[`ContrastiveDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataLoader.html#scvi.external.contrastivevi.ContrastiveDataLoader "scvi.external.contrastivevi._contrastive_dataloader.ContrastiveDataLoader")
