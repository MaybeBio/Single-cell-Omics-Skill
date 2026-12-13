# scvi.dataloaders.TileDBDataModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.TileDBDataModule.html

# scvi.dataloaders.TileDBDataModule

class scvi.dataloaders.TileDBDataModule(*query*, *\*args*, *batch_column_names=None*, *batch_labels=None*, *label_keys=None*, *unlabeled_category='Unknown'*, *sample_key=None*, *train_size=1.0*, *split_seed=None*, *dataloader_kwargs=None*, *accelerator='auto'*, *device='auto'*, *model_name='SCVI'*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L441-L988)
Bases: [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")

PyTorch Lightning DataModule for training scVI models from SOMA data

Wraps a `tiledbsoma_ml.ExperimentDataset` to stream the results of a SOMA `ExperimentAxisQuery`, exposing a `DataLoader` to generate tensors ready for scVI model training. Also handles deriving the scVI batch label as a tuple of obs columns.

## Attributes table

|                                                                                                                                                  |                                         |
|--------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| [`extra_categorical_covs`](#scvi.dataloaders.TileDBDataModule.extra_categorical_covs "scvi.dataloaders.TileDBDataModule.extra_categorical_covs") |                                         |
| [`extra_continuous_covs`](#scvi.dataloaders.TileDBDataModule.extra_continuous_covs "scvi.dataloaders.TileDBDataModule.extra_continuous_covs")    |                                         |
| [`labels_mapping`](#scvi.dataloaders.TileDBDataModule.labels_mapping "scvi.dataloaders.TileDBDataModule.labels_mapping")                         |                                         |
| [`n_batch`](#scvi.dataloaders.TileDBDataModule.n_batch "scvi.dataloaders.TileDBDataModule.n_batch")                                              |                                         |
| [`n_labels`](#scvi.dataloaders.TileDBDataModule.n_labels "scvi.dataloaders.TileDBDataModule.n_labels")                                           |                                         |
| [`n_obs`](#scvi.dataloaders.TileDBDataModule.n_obs "scvi.dataloaders.TileDBDataModule.n_obs")                                                    |                                         |
| [`n_samples`](#scvi.dataloaders.TileDBDataModule.n_samples "scvi.dataloaders.TileDBDataModule.n_samples")                                        |                                         |
| [`n_vars`](#scvi.dataloaders.TileDBDataModule.n_vars "scvi.dataloaders.TileDBDataModule.n_vars")                                                 |                                         |
| [`registry`](#scvi.dataloaders.TileDBDataModule.registry "scvi.dataloaders.TileDBDataModule.registry")                                           |                                         |
| [`samples_mapping`](#scvi.dataloaders.TileDBDataModule.samples_mapping "scvi.dataloaders.TileDBDataModule.samples_mapping")                      |                                         |
| [`split_seed`](#scvi.dataloaders.TileDBDataModule.split_seed "scvi.dataloaders.TileDBDataModule.split_seed")                                     | Seed for data split.                    |
| [`train_size`](#scvi.dataloaders.TileDBDataModule.train_size "scvi.dataloaders.TileDBDataModule.train_size")                                     | Fraction of data to use for training.   |
| [`unlabeled_category`](#scvi.dataloaders.TileDBDataModule.unlabeled_category "scvi.dataloaders.TileDBDataModule.unlabeled_category")             | String assigned to unlabeled cells.     |
| [`validation_size`](#scvi.dataloaders.TileDBDataModule.validation_size "scvi.dataloaders.TileDBDataModule.validation_size")                      | Fraction of data to use for validation. |

## Methods table

|                                                                                                                                                                               |                                                                                |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`inference_dataloader`](#scvi.dataloaders.TileDBDataModule.inference_dataloader "scvi.dataloaders.TileDBDataModule.inference_dataloader")()                                  | Dataloader for inference with `on_before_batch_transfer` applied.              |
| [`on_before_batch_transfer`](#scvi.dataloaders.TileDBDataModule.on_before_batch_transfer "scvi.dataloaders.TileDBDataModule.on_before_batch_transfer")(batch, dataloader_idx) | Convert a tiledbsoma batch to the dictionary scvi-tools expects.               |
| [`setup`](#scvi.dataloaders.TileDBDataModule.setup "scvi.dataloaders.TileDBDataModule.setup")(\[stage\])                                                                      | Called at the beginning of fit (train + validate), validate, test, or predict. |
| [`train_dataloader`](#scvi.dataloaders.TileDBDataModule.train_dataloader "scvi.dataloaders.TileDBDataModule.train_dataloader")()                                              | Create the train data loader.                                                  |
| [`val_dataloader`](#scvi.dataloaders.TileDBDataModule.val_dataloader "scvi.dataloaders.TileDBDataModule.val_dataloader")()                                                    | Create the validation data loader.                                             |

## Attributes

TileDBDataModule.extra_categorical_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L858-L885)

<!-- -->

TileDBDataModule.extra_continuous_covs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L887-L903)

<!-- -->

TileDBDataModule.labels_mapping[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L836-L842)

<!-- -->

TileDBDataModule.n_batch[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L825-L827)

<!-- -->

TileDBDataModule.n_labels[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L829-L834)

<!-- -->

TileDBDataModule.n_obs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L817-L819)

<!-- -->

TileDBDataModule.n_samples[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L844-L849)

<!-- -->

TileDBDataModule.n_vars[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L821-L823)

<!-- -->

TileDBDataModule.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L905-L969)

<!-- -->

TileDBDataModule.samples_mapping[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L851-L856)

<!-- -->

TileDBDataModule.split_seed[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L782-L793)
Seed for data split.

<!-- -->

TileDBDataModule.train_size[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L795-L808)
Fraction of data to use for training.

<!-- -->

TileDBDataModule.unlabeled_category[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L769-L780)
String assigned to unlabeled cells.

<!-- -->

TileDBDataModule.validation_size[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L810-L815)
Fraction of data to use for validation.

## Methods

TileDBDataModule.inference_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L971-L974)
Dataloader for inference with `on_before_batch_transfer` applied.

<!-- -->

TileDBDataModule.on_before_batch_transfer(*batch*, *dataloader_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L716-L765)
Convert a tiledbsoma batch to the dictionary scvi-tools expects.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]

<!-- -->

TileDBDataModule.setup(*stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L604-L640)
Called at the beginning of fit (train + validate), validate, test, or predict. This is a good hook when you need to build models dynamically or adjust something about them. This hook is called on every process when using DDP.

Parameters:
**stage** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
either `'fit'`, `'validate'`, `'test'`, or `'predict'`

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Example:

    class LitModel(...):
        def __init__(self):
            self.l1 = None

        def prepare_data(self):
            download_data()
            tokenize()

            # don't do this
            self.something = else

        def setup(self, stage):
            data = load_data(...)
            self.l1 = nn.Linear(28, data.num_classes)

<!-- -->

TileDBDataModule.train_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L642-L650)
Create the train data loader.

Return type:
[`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

TileDBDataModule.val_dataloader()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_custom_dataloaders.py#L652-L663)
Create the validation data loader.

Return type:
[`DataLoader`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.DataLoader "(in PyTorch main (2.13.0a0+git7e49a76 ))")
