# scvi.model.base.SemisupervisedTrainingMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.SemisupervisedTrainingMixin.html

# scvi.model.base.SemisupervisedTrainingMixin

class scvi.model.base.SemisupervisedTrainingMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L205-L708)
General purpose semisupervised train, predict, and interoperability methods.

## Methods table

|                                                                                                                                                                               |                                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`get_ranked_features`](#scvi.model.base.SemisupervisedTrainingMixin.get_ranked_features "scvi.model.base.SemisupervisedTrainingMixin.get_ranked_features")(\[adata, attrs\]) | Get the ranked gene list based on highest attributions.             |
| [`predict`](#scvi.model.base.SemisupervisedTrainingMixin.predict "scvi.model.base.SemisupervisedTrainingMixin.predict")(\[adata, indices, soft, batch_size, ...\])            | Return cell label predictions.                                      |
| [`shap_adata_predict`](#scvi.model.base.SemisupervisedTrainingMixin.shap_adata_predict "scvi.model.base.SemisupervisedTrainingMixin.shap_adata_predict")(X)                   | SHAP Operator (gives soft predictions gives data X)                 |
| [`shap_predict`](#scvi.model.base.SemisupervisedTrainingMixin.shap_predict "scvi.model.base.SemisupervisedTrainingMixin.shap_predict")(\[adata, indices, shap_args\])         | Run SHAP interpreter for a trained model and gives back shap values |
| [`train`](#scvi.model.base.SemisupervisedTrainingMixin.train "scvi.model.base.SemisupervisedTrainingMixin.train")(\[max_epochs, n_samples_per_label, ...\])                   | Train the model.                                                    |

## Methods

SemisupervisedTrainingMixin.get_ranked_features(*adata=None*, *attrs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L545-L644)
Get the ranked gene list based on highest attributions.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData or MuData object that has been registered via the corresponding setup method in the model class.

**attrs** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Attributions matrix.

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
pandas.DataFrame A pandas dataframe containing the ranked attributions for each gene

Examples

    >>> attrs_df = model.get_ranked_features(attrs)

<!-- -->

SemisupervisedTrainingMixin.predict(*adata=None*, *indices=None*, *soft=False*, *batch_size=None*, *use_posterior_mean=True*, *ig_interpretability=False*, *ig_args=None*, *dataloader=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L247-L399)
Return cell label predictions.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData or MuData object that has been registered via the corresponding setup method in the model class.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return probabilities for each class label.

**soft** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, returns per-class probabilities

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into a model. Defaults to `scvi.settings.batch_size`.

**use_posterior_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, uses the mean of the posterior distribution to predict celltype labels. Otherwise, uses a sample from the posterior distribution - this means that the predictions will be stochastic.

**ig_interpretability** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, run the integrated circuits interpretability per sample and returns a score matrix, in which for each sample we score each gene for its contribution to the sample prediction

**ig_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for IntegratedGradients

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

Return type:
([`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"))

<!-- -->

SemisupervisedTrainingMixin.shap_adata_predict(*X*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L646-L666)
SHAP Operator (gives soft predictions gives data X)

Return type:
([`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"))

<!-- -->

SemisupervisedTrainingMixin.shap_predict(*adata=None*, *indices=None*, *shap_args=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L668-L708)
Run SHAP interpreter for a trained model and gives back shap values

Return type:
([`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"))

<!-- -->

SemisupervisedTrainingMixin.train(*max_epochs=None*, *n_samples_per_label=None*, *check_val_every_n_epoch=None*, *train_size=0.9*, *validation_size=None*, *shuffle_set_split=True*, *batch_size=128*, *accelerator='auto'*, *devices='auto'*, *adversarial_classifier=None*, *datasplitter_kwargs=None*, *plan_config=None*, *plan_kwargs=None*, *datamodule=None*, *trainer_config=None*, *\*\*trainer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_training_mixin.py#L401-L543)
Train the model.

Parameters:
**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of passes through the dataset for semisupervised training.

**n_samples_per_label** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of subsamples for each label class to sample per epoch. By default, there is no label subsampling.

**check_val_every_n_epoch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Frequency with which metrics are computed on the data for the validation set for both the unsupervised and semisupervised trainers. If you’d like a different frequency for the semisupervised trainer, set check_val_every_n_epoch in semisupervised_train_kwargs.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.9`)
Size of the training set in the range \[0.0, 1.0\].

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Size of the test set. If `None`, defaults to 1 - `train_size`. If `train_size + validation_size < 1`, the remaining cells belong to a test set.

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle indices before splitting. If `False`, the val, train, and test set are split in the sequential order of the data according to `validation_size` and `train_size` percentages.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size to use during training.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**devices** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The devices to use. Can be set to a non-negative index (`int` or `str`), a sequence of device indices (`list` or comma-separated `str`), the value `-1` to indicate all available devices, or `"auto"` for automatic selection based on the chosen `accelerator`. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `devices` will be set to the first available device.

**adversarial_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Whether to use adversarial classifier in the latent space. This helps mixing when there are missing proteins in any of the batches. Defaults to `True` is missing proteins are detected.

**datasplitter_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders.SemiSupervisedDataSplitter").

**plan_kwargs** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`KwargsConfig`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.KwargsConfig.html#scvi.train.KwargsConfig "scvi.train._config.KwargsConfig") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for [`SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan"). Keyword arguments passed to `train()` will overwrite values present in `plan_kwargs`, when appropriate.

**plan_config** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`KwargsConfig`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.KwargsConfig.html#scvi.train.KwargsConfig "scvi.train._config.KwargsConfig") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Configuration object or mapping used to build [`SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan"). Values in `plan_kwargs` and explicit arguments take precedence.

**datamodule** [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

**trainer_config** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`KwargsConfig`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.KwargsConfig.html#scvi.train.KwargsConfig "scvi.train._config.KwargsConfig") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Configuration object or mapping used to build [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer"). Values in `trainer_kwargs` and explicit arguments take precedence.

**\*\*trainer_kwargs**
Other keyword args for [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer").
