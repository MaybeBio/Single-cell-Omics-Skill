# scvi.dataloaders.MappedCollectionDataModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.MappedCollectionDataModule.html

# scvi.dataloaders.MappedCollectionDataModule

class scvi.dataloaders.MappedCollectionDataModule(*collection*, *batch_key=None*, *label_key=None*, *unlabeled_category='Unknown'*, *sample_key=None*, *batch_size=128*, *collection_val=None*, *accelerator='auto'*, *device='auto'*, *shuffle=True*, *model_name='SCVI'*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L25-L438)
Bases: [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")

## Attributes table

|                                                                                                                                                                      |                                     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| [`batch_labels`](#scvi.dataloaders.MappedCollectionDataModule.batch_labels "scvi.dataloaders.MappedCollectionDataModule.batch_labels")                               |                                     |
| [`extra_categorical_covs`](#scvi.dataloaders.MappedCollectionDataModule.extra_categorical_covs "scvi.dataloaders.MappedCollectionDataModule.extra_categorical_covs") |                                     |
| [`extra_continuous_covs`](#scvi.dataloaders.MappedCollectionDataModule.extra_continuous_covs "scvi.dataloaders.MappedCollectionDataModule.extra_continuous_covs")    |                                     |
| [`label_keys`](#scvi.dataloaders.MappedCollectionDataModule.label_keys "scvi.dataloaders.MappedCollectionDataModule.label_keys")                                     |                                     |
| [`labels`](#scvi.dataloaders.MappedCollectionDataModule.labels "scvi.dataloaders.MappedCollectionDataModule.labels")                                                 |                                     |
| [`n_batch`](#scvi.dataloaders.MappedCollectionDataModule.n_batch "scvi.dataloaders.MappedCollectionDataModule.n_batch")                                              |                                     |
| [`n_labels`](#scvi.dataloaders.MappedCollectionDataModule.n_labels "scvi.dataloaders.MappedCollectionDataModule.n_labels")                                           |                                     |
| [`n_obs`](#scvi.dataloaders.MappedCollectionDataModule.n_obs "scvi.dataloaders.MappedCollectionDataModule.n_obs")                                                    |                                     |
| [`n_samples`](#scvi.dataloaders.MappedCollectionDataModule.n_samples "scvi.dataloaders.MappedCollectionDataModule.n_samples")                                        |                                     |
| [`n_vars`](#scvi.dataloaders.MappedCollectionDataModule.n_vars "scvi.dataloaders.MappedCollectionDataModule.n_vars")                                                 |                                     |
| [`registry`](#scvi.dataloaders.MappedCollectionDataModule.registry "scvi.dataloaders.MappedCollectionDataModule.registry")                                           |                                     |
| [`sample_keys`](#scvi.dataloaders.MappedCollectionDataModule.sample_keys "scvi.dataloaders.MappedCollectionDataModule.sample_keys")                                  |                                     |
| [`samples`](#scvi.dataloaders.MappedCollectionDataModule.samples "scvi.dataloaders.MappedCollectionDataModule.samples")                                              |                                     |
| [`unlabeled_category`](#scvi.dataloaders.MappedCollectionDataModule.unlabeled_category "scvi.dataloaders.MappedCollectionDataModule.unlabeled_category")             | String assigned to unlabeled cells. |
| [`var_names`](#scvi.dataloaders.MappedCollectionDataModule.var_names "scvi.dataloaders.MappedCollectionDataModule.var_names")                                        |                                     |

## Methods table

|                                                                                                                                                                                                   |                                                                                |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`close`](#scvi.dataloaders.MappedCollectionDataModule.close "scvi.dataloaders.MappedCollectionDataModule.close")()                                                                               |                                                                                |
| [`inference_dataloader`](#scvi.dataloaders.MappedCollectionDataModule.inference_dataloader "scvi.dataloaders.MappedCollectionDataModule.inference_dataloader")(\[shuffle, batch_size, ...\])      | Dataloader for inference with `on_before_batch_transfer` applied.              |
| [`on_before_batch_transfer`](#scvi.dataloaders.MappedCollectionDataModule.on_before_batch_transfer "scvi.dataloaders.MappedCollectionDataModule.on_before_batch_transfer")(batch, dataloader_idx) | Convert a lamindb MappedCollection batch to the dictionary scvi-tools expects. |
| [`train_dataloader`](#scvi.dataloaders.MappedCollectionDataModule.train_dataloader "scvi.dataloaders.MappedCollectionDataModule.train_dataloader")()                                              | Create the train data loader.                                                  |
| [`val_dataloader`](#scvi.dataloaders.MappedCollectionDataModule.val_dataloader "scvi.dataloaders.MappedCollectionDataModule.val_dataloader")()                                                    | Create the validation data loader.                                             |

## Attributes

MappedCollectionDataModule.batch_labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L378-L382)

<!-- -->

MappedCollectionDataModule.extra_categorical_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L265-L292)

<!-- -->

MappedCollectionDataModule.extra_continuous_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L294-L310)

<!-- -->

MappedCollectionDataModule.label_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L384-L388)

<!-- -->

MappedCollectionDataModule.labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L232-L241)

<!-- -->

MappedCollectionDataModule.n_batch[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L214-L218)

<!-- -->

MappedCollectionDataModule.n_labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L220-L224)

<!-- -->

MappedCollectionDataModule.n_obs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L202-L204)

<!-- -->

MappedCollectionDataModule.n_samples[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L226-L230)

<!-- -->

MappedCollectionDataModule.n_vars[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L210-L212)

<!-- -->

MappedCollectionDataModule.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L312-L376)

<!-- -->

MappedCollectionDataModule.sample_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L390-L394)

<!-- -->

MappedCollectionDataModule.samples[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L243-L250)

<!-- -->

MappedCollectionDataModule.unlabeled_category[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L252-L263)
String assigned to unlabeled cells.

<!-- -->

MappedCollectionDataModule.var_names[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L206-L208)

## Methods

MappedCollectionDataModule.close()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L128-L130)

<!-- -->

MappedCollectionDataModule.inference_dataloader(*shuffle=False*, *batch_size=4096*, *indices=None*, *parallel_cpu_count=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L140-L147)
Dataloader for inference with `on_before_batch_transfer` applied.

<!-- -->

MappedCollectionDataModule.on_before_batch_transfer(*batch*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L396-L424)
Convert a lamindb MappedCollection batch to the dictionary scvi-tools expects.

<!-- -->

MappedCollectionDataModule.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L132-L134)
Create the train data loader.

Return type:
[`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

MappedCollectionDataModule.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L136-L138)
Create the validation data loader.

Return type:
[`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")
