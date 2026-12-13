# scvi.dataloaders.AnnbatchDataModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnbatchDataModule.html

# scvi.dataloaders.AnnbatchDataModule

class scvi.dataloaders.AnnbatchDataModule(*dataset*, *batch_size=None*, *batch_key=None*, *label_key=None*, *sample_key=None*, *unlabeled_category='Unknown'*, *model_name='SCVI'*, *train_size=1.0*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *var_names=None*, *layer=None*, *chunk_size=256*, *preload_nchunks=32*, *preload_to_gpu=True*, *shuffle=False*, *class_sampler_key=None*, *class_weights=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L991-L1521)
Bases: [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")

LightningDataModule for annbatch.Loader with full scvi-tools integration.

Parameters:
**dataset** [*annbatch.Loader*](https://annbatch.readthedocs.io/en/latest/generated/annbatch.Loader.html#annbatch.Loader "(in Project name not set v0.4.1.dev1+gcf3cc36e1)")
The Loader configured with a DatasetCollection.

**batch_size** int, optional (default: `None`)
Not used directly — the Loader already handles batching internally.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column name in obs to use as batch identity.

**label_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column name in obs to use as labels.

**sample_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column name in obs to use as sample identity.

**unlabeled_category** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'Unknown'`)
Value used for unlabeled cells. Default is `"Unknown"`.

**model_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'SCVI'`)
The scvi-tools model name. Default is `"SCVI"`.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Fraction of data to use for training. Default is `1.0`.

**categorical_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column names in obs to use as categorical covariates.

**continuous_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column names in obs to use as continuous covariates.

## Attributes table

|                                                                                                                                                      |                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [`batch_labels`](#scvi.dataloaders.AnnbatchDataModule.batch_labels "scvi.dataloaders.AnnbatchDataModule.batch_labels")                               |                                       |
| [`extra_categorical_covs`](#scvi.dataloaders.AnnbatchDataModule.extra_categorical_covs "scvi.dataloaders.AnnbatchDataModule.extra_categorical_covs") |                                       |
| [`extra_continuous_covs`](#scvi.dataloaders.AnnbatchDataModule.extra_continuous_covs "scvi.dataloaders.AnnbatchDataModule.extra_continuous_covs")    |                                       |
| [`labels_mapping`](#scvi.dataloaders.AnnbatchDataModule.labels_mapping "scvi.dataloaders.AnnbatchDataModule.labels_mapping")                         |                                       |
| [`n_batch`](#scvi.dataloaders.AnnbatchDataModule.n_batch "scvi.dataloaders.AnnbatchDataModule.n_batch")                                              |                                       |
| [`n_labels`](#scvi.dataloaders.AnnbatchDataModule.n_labels "scvi.dataloaders.AnnbatchDataModule.n_labels")                                           |                                       |
| [`n_obs`](#scvi.dataloaders.AnnbatchDataModule.n_obs "scvi.dataloaders.AnnbatchDataModule.n_obs")                                                    |                                       |
| [`n_obs_per_sample`](#scvi.dataloaders.AnnbatchDataModule.n_obs_per_sample "scvi.dataloaders.AnnbatchDataModule.n_obs_per_sample")                   |                                       |
| [`n_samples`](#scvi.dataloaders.AnnbatchDataModule.n_samples "scvi.dataloaders.AnnbatchDataModule.n_samples")                                        |                                       |
| [`n_vars`](#scvi.dataloaders.AnnbatchDataModule.n_vars "scvi.dataloaders.AnnbatchDataModule.n_vars")                                                 |                                       |
| [`registry`](#scvi.dataloaders.AnnbatchDataModule.registry "scvi.dataloaders.AnnbatchDataModule.registry")                                           |                                       |
| [`samples_mapping`](#scvi.dataloaders.AnnbatchDataModule.samples_mapping "scvi.dataloaders.AnnbatchDataModule.samples_mapping")                      |                                       |
| [`train_size`](#scvi.dataloaders.AnnbatchDataModule.train_size "scvi.dataloaders.AnnbatchDataModule.train_size")                                     | Fraction of data to use for training. |
| [`unlabeled_category`](#scvi.dataloaders.AnnbatchDataModule.unlabeled_category "scvi.dataloaders.AnnbatchDataModule.unlabeled_category")             | String assigned to unlabeled cells.   |

## Methods table

|                                                                                                                                                                                   |                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`inference_dataloader`](#scvi.dataloaders.AnnbatchDataModule.inference_dataloader "scvi.dataloaders.AnnbatchDataModule.inference_dataloader")()                                  | Dataloader for inference with `on_before_batch_transfer` applied.             |
| [`on_before_batch_transfer`](#scvi.dataloaders.AnnbatchDataModule.on_before_batch_transfer "scvi.dataloaders.AnnbatchDataModule.on_before_batch_transfer")(batch, dataloader_idx) | Convert an annbatch Loader batch to the dictionary required by scvi-tools.    |
| [`set_batch_size`](#scvi.dataloaders.AnnbatchDataModule.set_batch_size "scvi.dataloaders.AnnbatchDataModule.set_batch_size")(\[batch_size\])                                      | Update the annbatch sampler batch size used for train and validation.         |
| [`set_split`](#scvi.dataloaders.AnnbatchDataModule.set_split "scvi.dataloaders.AnnbatchDataModule.set_split")(\[train_size, validation_size, ...\])                               | Configure disjoint train/validation ranges over the same annbatch collection. |
| [`train_dataloader`](#scvi.dataloaders.AnnbatchDataModule.train_dataloader "scvi.dataloaders.AnnbatchDataModule.train_dataloader")()                                              | Create the train data loader.                                                 |
| [`val_dataloader`](#scvi.dataloaders.AnnbatchDataModule.val_dataloader "scvi.dataloaders.AnnbatchDataModule.val_dataloader")()                                                    | Create the validation data loader.                                            |

## Attributes

AnnbatchDataModule.batch_labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1377-L1381)

<!-- -->

AnnbatchDataModule.extra_categorical_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1404-L1425)

<!-- -->

AnnbatchDataModule.extra_continuous_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1427-L1439)

<!-- -->

AnnbatchDataModule.labels_mapping[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1383-L1391)

<!-- -->

AnnbatchDataModule.n_batch[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1359-L1363)

<!-- -->

AnnbatchDataModule.n_labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1365-L1369)

<!-- -->

AnnbatchDataModule.n_obs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1351-L1353)

<!-- -->

AnnbatchDataModule.n_obs_per_sample[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1400-L1402)

<!-- -->

AnnbatchDataModule.n_samples[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1371-L1375)

<!-- -->

AnnbatchDataModule.n_vars[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1355-L1357)

<!-- -->

AnnbatchDataModule.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1441-L1506)

<!-- -->

AnnbatchDataModule.samples_mapping[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1393-L1398)

<!-- -->

AnnbatchDataModule.train_size[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1329-L1338)
Fraction of data to use for training.

<!-- -->

AnnbatchDataModule.unlabeled_category[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1340-L1349)
String assigned to unlabeled cells.

## Methods

AnnbatchDataModule.inference_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1508-L1510)
Dataloader for inference with `on_before_batch_transfer` applied.

<!-- -->

AnnbatchDataModule.on_before_batch_transfer(*batch*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1231-L1325)
Convert an annbatch Loader batch to the dictionary required by scvi-tools.

Follows the same encoding pattern as [`TileDBDataModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.TileDBDataModule.html#scvi.dataloaders.TileDBDataModule "scvi.dataloaders.TileDBDataModule") and [`MappedCollectionDataModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.MappedCollectionDataModule.html#scvi.dataloaders.MappedCollectionDataModule "scvi.dataloaders.MappedCollectionDataModule").

<!-- -->

AnnbatchDataModule.set_batch_size(*batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1164-L1180)
Update the annbatch sampler batch size used for train and validation.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

AnnbatchDataModule.set_split(*train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1126-L1162)
Configure disjoint train/validation ranges over the same annbatch collection.

<!-- -->

AnnbatchDataModule.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1214-L1218)
Create the train data loader.

<!-- -->

AnnbatchDataModule.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L1220-L1224)
Create the validation data loader.
