# scvi.model.base.BaseMinifiedModeModelClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseMinifiedModeModelClass.html

> Attributes table: Methods table: Attributes: Methods:

# scvi.model.base.BaseMinifiedModeModelClass

classscvi.model.base.BaseMinifiedModeModelClass(*adata=None*, *registry=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1762-L1891)

Abstract base class for scvi-tools models that can handle minified data.

## Attributes table

| adata_manager | Manager instance associated with self.adata. |
|---------------|----------------------------------------------|
| device | The current device that the module's params are on. |
| get_normalized_function_name | What the get normalized functions name is |
| history | Returns computed metrics during training. |
| is_trained | Whether the model has been trained. |
| minified_data_type | The type of minified data associated with this model, if applicable. |
| registry | Data attached to model instance. |
| run_id | Returns the run id of the model. |
| run_name | Returns the run name of the model. |
| summary_string | Summary string of the model. |
| test_indices | Observations that are in test set. |
| train_indices | Observations that are in train set. |
| validation_indices | Observations that are in validation set. |

## Methods table

| data_registry(registry_key) | Returns the object in AnnData associated with the key in the data registry. |
|-----------------------------|-----------------------------------------------------------------------------|
| deregister_manager([adata]) | Deregisters theAnnDataManagerinstance associated withadata. |
| differential_abundance(*args, **kwargs) | Not implemented for this model class. |
| get_anndata_manager(adata[, required]) | Retrieves theAnnDataManagerfor a given AnnData object. |
| get_from_registry(adata, registry_key) | Returns the object in AnnData associated with the key in the data registry. |
| get_normalized_expression(*args, **kwargs) | Not implemented for this model class. |
| get_setup_arg(setup_arg) | Returns the string provided to setup of a specific setup_arg. |
| get_state_registry(registry_key) | Returns the state registry for the AnnDataField registered with this instance. |
| get_var_names([legacy_mudata_format]) | Variable names of input data. |
| load(dir_path[, adata, accelerator, device, ...]) | Instantiate a model from the saved output. |
| load_registry(dir_path[, prefix]) | Return the full registry saved with the model. |
| minify_adata([minified_data_type, ...]) | Minify the model'sadata. |
| register_manager(adata_manager) | Registers anAnnDataManagerinstance with this model class. |
| save(dir_path[, prefix, overwrite, ...]) | Save the state of the model. |
| setup_annbatch([collection_path, paths, ...]) | Set up a model from on-disk AnnData files via the annbatch streaming loader. |
| setup_anndata(adata, *args, **kwargs) | Sets up theAnnDataobject for this model. |
| to_device(device) | Move the model to the device. |
| train() | Trains the model. |
| transfer_fields(adata, **kwargs) | Transfer fields from a model to an AnnData object. |
| update_setup_method_args(setup_method_args) | Update setup method args. |
| view_anndata_setup([adata, ...]) | Print summary of the setup for the initial AnnData or a given AnnData object. |
| view_registry([hide_state_registries]) | Prints summary of the registry. |
| view_setup_args(dir_path[, prefix]) | Print args used to setup a saved model. |
| view_setup_method_args() | Prints setup kwargs used to produce a given registry. |

## Attributes

BaseMinifiedModeModelClass.adata[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L184-L187)

Data attached to model instance.

BaseMinifiedModeModelClass.adata_manager[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L213-L216)

Manager instance associated with self.adata.

BaseMinifiedModeModelClass.device[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L243-L246)

The current device that the module’s params are on.

BaseMinifiedModeModelClass.get_normalized_function_name[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1149-L1152)

What the get normalized functions name is

BaseMinifiedModeModelClass.history[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L717-L720)

Returns computed metrics during training.

BaseMinifiedModeModelClass.is_trained[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L681-L684)

Whether the model has been trained.

BaseMinifiedModeModelClass.minified_data_type[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1765-L1775)

The type of minified data associated with this model, if applicable.

BaseMinifiedModeModelClass.registry[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L189-L192)

Data attached to model instance.

BaseMinifiedModeModelClass.run_id[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L731-L734)

Returns the run id of the model. Used in MLFlow

BaseMinifiedModeModelClass.run_name[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L722-L725)

Returns the run name of the model. Used in MLFlow

BaseMinifiedModeModelClass.summary_string[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1884-L1891)

Summary string of the model.

BaseMinifiedModeModelClass.test_indices[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L686-L689)

Observations that are in test set.

BaseMinifiedModeModelClass.train_indices[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L691-L694)

Observations that are in train set.

BaseMinifiedModeModelClass.validation_indices[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L696-L699)

Observations that are in validation set.

## Methods

classmethodBaseMinifiedModeModelClass.convert_legacy_save(*dir_path*, *output_dir_path*, *overwrite=False*, *prefix=None*, ***save_kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1081-L1138)

Converts a legacy saved model (&lt;v0.15.0) to the updated save format.

Parameters:**dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to the directory where the legacy model is saved.

**output_dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to save converted save files.

**overwrite**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

Overwrite existing data or not. If `False` and directory already exists at `output_dir_path`, an error will be raised.

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Prefix of saved file names.

****save_kwargs**

Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save).

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

BaseMinifiedModeModelClass.data_registry(*registry_key*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L329-L344)

Returns the object in AnnData associated with the key in the data registry.

Parameters:**registry_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

key of an object to get from `self.data_registry`

Return type:

[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray) | [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

Returns:

The requested data.

BaseMinifiedModeModelClass.deregister_manager(*adata=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L346-L376)

Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) instance associated with `adata`.

If `adata` is `None`, deregisters all [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

BaseMinifiedModeModelClass.differential_abundance(**args*, ***kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1748-L1759)

Not implemented for this model class.

Available in models that inherit from [`VAEMixin`](https://docs.scvi-tools.org/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin).

Raises:

[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) –

BaseMinifiedModeModelClass.get_anndata_manager(*adata*, *required=False*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L422-L471)

Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) for a given AnnData object.

Requires `self.id` has been set. Checks for an [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) specific to this model instance.

Parameters:**adata**[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) | [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData)

AnnData object to find a manager instance for.

**required**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

If True, errors on missing manager. Otherwise, returns None when manager is missing.

Return type:

[`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

BaseMinifiedModeModelClass.get_from_registry(*adata*, *registry_key*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L473-L500)

Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the `self._validate_anndata` method.

Parameters:**registry_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

key of object to get from the data registry.

**adata**[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) | [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData)

AnnData to pull data from.

Return type:

[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray)

Returns:

The requested data as a NumPy array.

BaseMinifiedModeModelClass.get_normalized_expression(**args*, ***kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1735-L1746)

Not implemented for this model class.

Available in RNA models that inherit from [`RNASeqMixin`](https://docs.scvi-tools.org/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin).

Raises:

[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) –

BaseMinifiedModeModelClass.get_setup_arg(*setup_arg*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1640-L1642)

Returns the string provided to setup of a specific setup_arg.

Return type:

[`attrdict`](https://docs.scvi-tools.org/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict)

BaseMinifiedModeModelClass.get_state_registry(*registry_key*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1636-L1638)

Returns the state registry for the AnnDataField registered with this instance.

Return type:

[`attrdict`](https://docs.scvi-tools.org/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict)

BaseMinifiedModeModelClass.get_var_names(*legacy_mudata_format=False*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L194-L201)

Variable names of input data.

Return type:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

classmethodBaseMinifiedModeModelClass.load(*dir_path*, *adata=None*, *accelerator='auto'*, *device='auto'*, *prefix=None*, *backup_url=None*, *datamodule=None*, *allowed_classes_names_list=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L913-L1079)

Instantiate a model from the saved output.

Parameters:**dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to saved outputs.

**adata**[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) | [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the saved `scvi` setup dictionary. If None, will check for and load anndata saved with the model. If False, will load the model without AnnData.

**accelerator**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'auto'`)

Supports passing different accelerator types `("cpu","gpu","tpu","ipu","hpu","mps,"auto")` as well as custom accelerator instances.

**device**[`int`](https://docs.python.org/3/builtins/functions.html#int) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'auto'`)

The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Prefix of saved file names.

**backup_url**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

URL to retrieve saved outputs from if not present on disk.

**datamodule**[`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule) instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData).

**allowed_classes_names_list**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

list of allowed classes names to be loaded (besides the original class name)

Returns:

Model with loaded state dictionaries.

Examples

```
>>> model = ModelClass.load(save_path, adata)
>>> model.get_....
```

staticBaseMinifiedModeModelClass.load_registry(*dir_path*, *prefix=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1542-L1566)

Return the full registry saved with the model.

Parameters:**dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to saved outputs.

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Prefix of saved file names.

Return type:

[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

Returns:

The full registry saved with the model

BaseMinifiedModeModelClass.minify_adata(*minified_data_type='latent_posterior_parameters'*, *use_latent_qzm_key='X_latent_qzm'*, *use_latent_qzv_key='X_latent_qzv'*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1777-L1838)

Minify the model’s [`adata`](https://docs.scvi-tools.org/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.adata).

Minifies the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) object associated with the model according to the method specified by `minified_data_type` and registers the new fields with the model’s [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager). This also sets the `minified_data_type` attribute of the underlying [`BaseModuleClass`](https://docs.scvi-tools.org/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass) instance.

Parameters:**minified_data_type**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'latent_posterior_parameters'`] (default: `'latent_posterior_parameters'`)

Method for minifying the data. One of the following:

- `"latent_posterior_parameters"`: Store the latent posterior mean and variance in
[`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm) using the keys `use_latent_qzm_key` and `use_latent_qzv_key`.
- `"latent_posterior_parameters_with_counts"`: Store the latent posterior mean and
variance in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm) using the keys `use_latent_qzm_key` and `use_latent_qzv_key`, and the raw count data in [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X).

**use_latent_qzm_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'X_latent_qzm'`)

Key to use for storing the latent posterior mean in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm) when `minified_data_type` is `"latent_posterior"`.

**use_latent_qzv_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'X_latent_qzv'`)

Key to use for storing the latent posterior variance in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm) when `minified_data_type` is `"latent_posterior"`.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

Notes

The modification is not done inplace – instead the model is assigned a new (minified) version of the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData).

classmethodBaseMinifiedModeModelClass.register_manager(*adata_manager*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L298-L314)

Registers an [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) instance with this model class.

Stores the [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) reference in a class-specific manager store. Intended for use in the `setup_anndata()` class method followed up by retrieval of the [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) via the `_get_most_recent_anndata_manager()` method in the model init method.

Notes

Subsequent calls to this method with an [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager) instance referring to the same underlying AnnData object will overwrite the reference to previous [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager).

BaseMinifiedModeModelClass.save(*dir_path*, *prefix=None*, *overwrite=False*, *save_anndata=False*, *save_kwargs=None*, *legacy_mudata_format=False*, *datamodule=None*, ***anndata_write_kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L792-L911)

Save the state of the model.

Neither the trainer optimizer state nor the trainer history are saved. Model files are not expected to be reproducibly saved and loaded across versions until we reach version 1.0.

Parameters:**dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to a directory.

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Prefix to prepend to saved file names.

**overwrite**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

Overwrite existing data or not. If `False` and directory already exists at `dir_path`, an error will be raised.

**save_anndata**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

If True, also saves the anndata

**save_kwargs**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save).

**legacy_mudata_format**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

If `True`, saves the model `var_names` in the legacy format if the model was trained with a [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData) object. The legacy format is a flat array with variable names across all modalities concatenated, while the new format is a dictionary with keys corresponding to the modality names and values corresponding to the variable names for each modality.

**datamodule**[`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule) instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData).

**anndata_write_kwargs**

Kwargs for [`write()`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write.html#anndata.AnnData.write)

classmethodBaseMinifiedModeModelClass.setup_annbatch(*collection_path=None*, *paths=None*, *batch_key=None*, *labels_key=None*, *sample_key=None*, *unlabeled_category='Unknown'*, *layer=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *rebuild=True*, *batch_size=4096*, *chunk_size=256*, *preload_nchunks=32*, *preload_to_gpu=True*, *dataset_size='20GB'*, *shuffle=False*, *var_subset=None*, *merge=None*, *adatas=None*, *use_class_sampler=False*, *class_sampler_key=None*, *class_weights=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1179-L1526)

Set up a model from on-disk AnnData files via the annbatch streaming loader.

Builds (or reuses) a zarr-backed [`DatasetCollection`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.DatasetCollection.html#annbatch.DatasetCollection) from the supplied h5ad file paths, then wraps it in a [`AnnbatchDataModule`](https://docs.scvi-tools.org/api/reference/scvi.dataloaders.AnnbatchDataModule.html#scvi.dataloaders.AnnbatchDataModule) ready for training.

Parameters:**collection_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Directory where the zarr collection is written (or already exists). If `None` (default), a path is auto-generated as `"./{ModelName}_annbatch.zarr"` in the current working directory.

**paths**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Paths to h5ad files that make up the training dataset. If `None`, an existing collection at `collection_path` is opened without rebuilding — useful when the zarr store was created by a previous call. Must be provided when the store does not exist yet.

**batch_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Column in `obs` to use as the batch variable.

**labels_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Column in `obs` to use as the cell-type / label variable.

**sample_key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Column in `obs` to use as the sample variable. Used by models like MrVI.

**unlabeled_category**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'Unknown'`)

Value used to mark unlabeled cells in `labels_key`. Required by semi-supervised models such as SCANVI. Defaults to `"Unknown"`.

**layer**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Layer in the h5ad files to use as the count matrix. `None` uses `adata.X` (falling back to `adata.raw.X` when a raw slot exists).

**categorical_covariate_keys**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Additional categorical covariate columns in `obs`.

**continuous_covariate_keys**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Additional continuous covariate columns in `obs`.

**rebuild**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `True`)

If `True`, always rebuild the zarr collection even if it already exists on disk. If `False` (default), reuse an existing collection and skip the (potentially expensive) `add_adatas` step.

**batch_size**[`int`](https://docs.python.org/3/builtins/functions.html#int) (default: `4096`)

Number of cells per batch yielded by the [`Loader`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.Loader.html#annbatch.Loader).

**chunk_size**[`int`](https://docs.python.org/3/builtins/functions.html#int) (default: `256`)

Number of cells loaded from disk contiguously per read.

**preload_nchunks**[`int`](https://docs.python.org/3/builtins/functions.html#int) (default: `32`)

Number of chunks to preload and shuffle in memory.

**preload_to_gpu**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `True`)

Whether the loader should move data to GPU before yielding.

**dataset_size**[`int`](https://docs.python.org/3/builtins/functions.html#int) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) (default: `'20GB'`)

Number of observations to load into memory for shuffling / pre-processing when building the collection, or annbatch’s human-readable size strings, e.g. `"20GB"`.

**shuffle**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

Whether to pre-shuffle cells when building the collection.

**var_subset**[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Optional list of gene names to restrict the collection to (passed as `var_subset` to `add_adatas`).

**merge**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'same'`, `'unique'`, `'first'`, `'only'`] | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

How annbatch should merge `var` metadata across inputs. Passed through to [`annbatch.DatasetCollection.add_adatas()`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.DatasetCollection.html#annbatch.DatasetCollection.add_adatas).

Returns:

[`AnnbatchDataModule`](https://docs.scvi-tools.org/api/reference/scvi.dataloaders.AnnbatchDataModule.html#scvi.dataloaders.AnnbatchDataModule) A configured datamodule whose `registry` can be passed directly to the model constructor, e.g. `model=SCVI(registry=dm.registry)`.

Notes

After training, saving and reloading the model requires reconstructing the datamodule manually and passing it to [`load()`](https://docs.scvi-tools.org/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load) via the `datamodule` argument — the same pattern used by all custom datamodules.

abstractmethodclassmethodBaseMinifiedModeModelClass.setup_anndata(*adata*, **args*, ***kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1162-L1177)

Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

Each model class deriving from this class provides parameters to this method according to its needs. To operate correctly with the model initialization, the implementation must call [`register_manager()`](https://docs.scvi-tools.org/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.register_manager) on a model-specific instance of [`AnnDataManager`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager).

BaseMinifiedModeModelClass.to_device(*device*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L218-L241)

Move the model to the device.

Parameters:**device**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`int`](https://docs.python.org/3/builtins/functions.html#int) | [`device`](https://docs.pytorch.org/docs/master/tensor_attributes.html#torch.device)

Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (e.g., 0), ‘cuda:X’ where X is the GPU index (e.g. ‘cuda:0’), or a torch.device object (including XLA devices for TPU). See torch.device for more info.

Examples

```
>>> adata = scvi.data.synthetic_iid()
>>> model = scvi.model.SCVI(adata)
>>> model.to_device("cpu")  # moves model to CPU
>>> model.to_device("cuda:0")  # moves model to GPU 0
>>> model.to_device(0)  # also moves model to GPU 0
```

abstractmethodBaseMinifiedModeModelClass.train()[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L788-L790)

Trains the model.

BaseMinifiedModeModelClass.transfer_fields(*adata*, ***kwargs*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L605-L610)

Transfer fields from a model to an AnnData object.

Return type:

[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData)

BaseMinifiedModeModelClass.update_setup_method_args(*setup_method_args*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1723-L1733)

Update setup method args.

Parameters:**setup_method_args**[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

BaseMinifiedModeModelClass.view_anndata_setup(*adata=None*, *hide_state_registries=False*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1568-L1590)

Print summary of the setup for the initial AnnData or a given AnnData object.

Parameters:**adata**[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData) | [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

AnnData object setup with `setup_anndata` or [`transfer_fields()`](https://docs.scvi-tools.org/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.transfer_fields).

**hide_state_registries**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

If True, prints a shortened summary without details of each state registry.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

BaseMinifiedModeModelClass.view_registry(*hide_state_registries=False*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1607-L1634)

Prints summary of the registry.

Parameters:**hide_state_registries**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) (default: `False`)

If True, prints a shortened summary without details of each state registry.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

staticBaseMinifiedModeModelClass.view_setup_args(*dir_path*, *prefix=None*)[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1528-L1540)

Print args used to setup a saved model.

Parameters:**dir_path**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Path to saved outputs.

**prefix**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None) (default: `None`)

Prefix of saved file names.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

BaseMinifiedModeModelClass.view_setup_method_args()[[source]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1592-L1605)

Prints setup kwargs used to produce a given registry.

Parameters:**registry**

Registry produced by an AnnDataManager.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)
