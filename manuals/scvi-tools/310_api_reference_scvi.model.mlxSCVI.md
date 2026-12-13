# scvi.model.mlxSCVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.mlxSCVI.html

# scvi.model.mlxSCVI

*class* scvi.model.mlxSCVI(*adata*, *n_hidden=128*, *n_latent=10*, *dropout_rate=0.1*, *gene_likelihood='nb'*, *\*\*model_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/_mlxscvi.py#L30-L216)
Single-cell variational inference model using the MLX framework.

This implementation leverages the features of the MLX framework to provide optimized performance on Apple Silicon chips.

Parameters:
- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)")) – AnnData object registered via mlxSCVI.setup_anndata().

- **n_hidden** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") (default: `128`)) – Number of nodes per hidden layer.

- **n_latent** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") (default: `10`)) – Dimensionality of the latent space.

- **dropout_rate** ([`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.14)") (default: `0.1`)) – Dropout rate for neural networks.

- **gene_likelihood** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.14)")\[`'nb'`, `'poisson'`\] (default: `'nb'`)) – One of: \* ‘nb’ - Negative binomial distribution \* ‘poisson’ - Poisson distribution

## Attributes table

|                                                                                                                                      |                                              |
|--------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`adata`](#scvi.model.mlxSCVI.adata "scvi.model.mlxSCVI.adata")                                                                      | Data attached to model instance.             |
| [`adata_manager`](#scvi.model.mlxSCVI.adata_manager "scvi.model.mlxSCVI.adata_manager")                                              | Manager instance associated with self.adata. |
| [`device`](#scvi.model.mlxSCVI.device "scvi.model.mlxSCVI.device")                                                                   | Get the current device.                      |
| [`get_normalized_function_name`](#scvi.model.mlxSCVI.get_normalized_function_name "scvi.model.mlxSCVI.get_normalized_function_name") | What the get normalized functions name is    |
| [`history`](#scvi.model.mlxSCVI.history "scvi.model.mlxSCVI.history")                                                                | Returns computed metrics during training.    |
| [`is_trained`](#scvi.model.mlxSCVI.is_trained "scvi.model.mlxSCVI.is_trained")                                                       | Whether the model has been trained.          |
| [`registry`](#scvi.model.mlxSCVI.registry "scvi.model.mlxSCVI.registry")                                                             | Data attached to model instance.             |
| [`run_id`](#scvi.model.mlxSCVI.run_id "scvi.model.mlxSCVI.run_id")                                                                   | Returns the run id of the model.             |
| [`run_name`](#scvi.model.mlxSCVI.run_name "scvi.model.mlxSCVI.run_name")                                                             | Returns the run name of the model.           |
| [`summary_string`](#scvi.model.mlxSCVI.summary_string "scvi.model.mlxSCVI.summary_string")                                           | Summary string of the model.                 |
| [`test_indices`](#scvi.model.mlxSCVI.test_indices "scvi.model.mlxSCVI.test_indices")                                                 | Observations that are in test set.           |
| [`train_indices`](#scvi.model.mlxSCVI.train_indices "scvi.model.mlxSCVI.train_indices")                                              | Observations that are in train set.          |
| [`validation_indices`](#scvi.model.mlxSCVI.validation_indices "scvi.model.mlxSCVI.validation_indices")                               | Observations that are in validation set.     |

## Methods table

|                                                                                                                                                      |                                                                                                                                                                                                           |
|------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`convert_legacy_save`](#scvi.model.mlxSCVI.convert_legacy_save "scvi.model.mlxSCVI.convert_legacy_save")(dir_path, output_dir_path)                 | Converts a legacy saved model (\<v0.15.0) to the updated save format.                                                                                                                                     |
| [`data_registry`](#scvi.model.mlxSCVI.data_registry "scvi.model.mlxSCVI.data_registry")(registry_key)                                                | Returns the object in AnnData associated with the key in the data registry.                                                                                                                               |
| [`deregister_manager`](#scvi.model.mlxSCVI.deregister_manager "scvi.model.mlxSCVI.deregister_manager")(\[adata\])                                    | Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with adata. |
| [`differential_abundance`](#scvi.model.mlxSCVI.differential_abundance "scvi.model.mlxSCVI.differential_abundance")(\*args, \*\*kwargs)               | Not implemented for this model class.                                                                                                                                                                     |
| [`get_anndata_manager`](#scvi.model.mlxSCVI.get_anndata_manager "scvi.model.mlxSCVI.get_anndata_manager")(adata\[, required\])                       | Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.       |
| [`get_from_registry`](#scvi.model.mlxSCVI.get_from_registry "scvi.model.mlxSCVI.get_from_registry")(adata, registry_key)                             | Returns the object in AnnData associated with the key in the data registry.                                                                                                                               |
| [`get_latent_representation`](#scvi.model.mlxSCVI.get_latent_representation "scvi.model.mlxSCVI.get_latent_representation")(\[adata, indices, ...\]) | Get the latent representation for each cell.                                                                                                                                                              |
| [`get_normalized_expression`](#scvi.model.mlxSCVI.get_normalized_expression "scvi.model.mlxSCVI.get_normalized_expression")(\*args, \*\*kwargs)      | Not implemented for this model class.                                                                                                                                                                     |
| [`get_setup_arg`](#scvi.model.mlxSCVI.get_setup_arg "scvi.model.mlxSCVI.get_setup_arg")(setup_arg)                                                   | Returns the string provided to setup of a specific setup_arg.                                                                                                                                             |
| [`get_state_registry`](#scvi.model.mlxSCVI.get_state_registry "scvi.model.mlxSCVI.get_state_registry")(registry_key)                                 | Returns the state registry for the AnnDataField registered with this instance.                                                                                                                            |
| [`get_var_names`](#scvi.model.mlxSCVI.get_var_names "scvi.model.mlxSCVI.get_var_names")(\[legacy_mudata_format\])                                    | Variable names of input data.                                                                                                                                                                             |
| [`load`](#scvi.model.mlxSCVI.load "scvi.model.mlxSCVI.load")(dir_path\[, adata, accelerator, device, ...\])                                          | Instantiate a model from the saved output.                                                                                                                                                                |
| [`load_registry`](#scvi.model.mlxSCVI.load_registry "scvi.model.mlxSCVI.load_registry")(dir_path\[, prefix\])                                        | Return the full registry saved with the model.                                                                                                                                                            |
| [`register_manager`](#scvi.model.mlxSCVI.register_manager "scvi.model.mlxSCVI.register_manager")(adata_manager)                                      | Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.    |
| [`save`](#scvi.model.mlxSCVI.save "scvi.model.mlxSCVI.save")(dir_path\[, prefix, overwrite, ...\])                                                   | Save the state of the model.                                                                                                                                                                              |
| [`setup_anndata`](#scvi.model.mlxSCVI.setup_anndata "scvi.model.mlxSCVI.setup_anndata")(adata\[, layer, batch_key, ...\])                            | Set up AnnData object for training.                                                                                                                                                                       |
| [`to_device`](#scvi.model.mlxSCVI.to_device "scvi.model.mlxSCVI.to_device")(device)                                                                  | Move the model to a specific device.                                                                                                                                                                      |
| [`train`](#scvi.model.mlxSCVI.train "scvi.model.mlxSCVI.train")(\[max_epochs, accelerator, devices, ...\])                                           | Train the model.                                                                                                                                                                                          |
| [`transfer_fields`](#scvi.model.mlxSCVI.transfer_fields "scvi.model.mlxSCVI.transfer_fields")(adata, \*\*kwargs)                                     | Transfer fields from a model to an AnnData object.                                                                                                                                                        |
| [`update_setup_method_args`](#scvi.model.mlxSCVI.update_setup_method_args "scvi.model.mlxSCVI.update_setup_method_args")(setup_method_args)          | Update setup method args.                                                                                                                                                                                 |
| [`view_anndata_setup`](#scvi.model.mlxSCVI.view_anndata_setup "scvi.model.mlxSCVI.view_anndata_setup")(\[adata, ...\])                               | Print summary of the setup for the initial AnnData or a given AnnData object.                                                                                                                             |
| [`view_registry`](#scvi.model.mlxSCVI.view_registry "scvi.model.mlxSCVI.view_registry")(\[hide_state_registries\])                                   | Prints summary of the registry.                                                                                                                                                                           |
| [`view_setup_args`](#scvi.model.mlxSCVI.view_setup_args "scvi.model.mlxSCVI.view_setup_args")(dir_path\[, prefix\])                                  | Print args used to setup a saved model.                                                                                                                                                                   |
| [`view_setup_method_args`](#scvi.model.mlxSCVI.view_setup_method_args "scvi.model.mlxSCVI.view_setup_method_args")()                                 | Prints setup kwargs used to produce a given registry.                                                                                                                                                     |

## Attributes

mlxSCVI.adata[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L182-L185)
Data attached to model instance.

<!-- -->

mlxSCVI.adata_manager[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L211-L214)
Manager instance associated with self.adata.

<!-- -->

mlxSCVI.device[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/_mlxscvi.py#L205-L216)
Get the current device.

MLX automatically handles device placement.

Returns:
str Device identifier.

<!-- -->

mlxSCVI.get_normalized_function_name[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1063-L1066)
What the get normalized functions name is

<!-- -->

mlxSCVI.history[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L655-L658)
Returns computed metrics during training.

<!-- -->

mlxSCVI.is_trained[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L619-L622)
Whether the model has been trained.

<!-- -->

mlxSCVI.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L187-L190)
Data attached to model instance.

<!-- -->

mlxSCVI.run_id[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L669-L672)
Returns the run id of the model. Used in MLFlow

<!-- -->

mlxSCVI.run_name[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L660-L663)
Returns the run name of the model. Used in MLFlow

<!-- -->

mlxSCVI.summary_string[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1054-L1061)
Summary string of the model.

<!-- -->

mlxSCVI.test_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L624-L627)
Observations that are in test set.

<!-- -->

mlxSCVI.train_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L629-L632)
Observations that are in train set.

<!-- -->

mlxSCVI.validation_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L634-L637)
Observations that are in validation set.

## Methods

*classmethod* mlxSCVI.convert_legacy_save(*dir_path*, *output_dir_path*, *overwrite=False*, *prefix=None*, *\*\*save_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L995-L1052)
Converts a legacy saved model (\<v0.15.0) to the updated save format.

Parameters:
- **dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to the directory where the legacy model is saved.

- **output_dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to save converted save files.

- **overwrite** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – Overwrite existing data or not. If `False` and directory already exists at `output_dir_path`, an error will be raised.

- **prefix** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Prefix of saved file names.

- **\*\*save_kwargs** – Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save "(in PyTorch vmain (2.13.0a0+git7e49a76 ))").

Return type:
[`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")

<!-- -->

mlxSCVI.data_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L327-L342)
Returns the object in AnnData associated with the key in the data registry.

Parameters:
**registry_key** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – key of an object to get from `self.data_registry`

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.4)") \| `DataFrame`

Returns:
The requested data.

<!-- -->

mlxSCVI.deregister_manager(*adata=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L344-L374)
Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with adata.

If adata is None, deregisters all [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

<!-- -->

mlxSCVI.differential_abundance(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1313-L1324)
Not implemented for this model class.

Available in models that inherit from [`VAEMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin "scvi.model.base.VAEMixin").

Raises:
[**NotImplementedError**](https://docs.python.org/3/library/exceptions.html#NotImplementedError "(in Python v3.14)") –

<!-- -->

mlxSCVI.get_anndata_manager(*adata*, *required=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L420-L469)
Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.

Requires `self.id` has been set. Checks for an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") specific to this model instance.

Parameters:
- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)") \| `MuData`) – AnnData object to find a manager instance for.

- **required** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – If True, errors on missing manager. Otherwise, returns None when manager is missing.

Return type:
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")

<!-- -->

mlxSCVI.get_from_registry(*adata*, *registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L471-L498)
Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the `self._validate_anndata` method.

Parameters:
- **registry_key** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – key of object to get from the data registry.

- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)") \| `MuData`) – AnnData to pull data from.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.4)")

Returns:
The requested data as a NumPy array.

<!-- -->

mlxSCVI.get_latent_representation(*adata=None*, *indices=None*, *give_mean=True*, *n_samples=1*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/_mlxscvi.py#L128-L190)
Get the latent representation for each cell.

Parameters:
- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – AnnData object with the same structure as the initial AnnData object. If None, defaults to the AnnData object used when initializing the model.

- **indices** ([`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.14)")\[[`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Indices of cells to use from adata. If None, all cells are used.

- **give_mean** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `True`)) – Whether to return the mean of the posterior distribution or a sample.

- **n_samples** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") (default: `1`)) – Number of samples to use for computing the latent representation.

- **batch_size** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Minibatch size for data loading into the model.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.4)")

Returns:
-latent_representation (`ndarray`) Low-dimensional representation for each cell

<!-- -->

mlxSCVI.get_normalized_expression(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1300-L1311)
Not implemented for this model class.

Available in RNA models that inherit from [`RNASeqMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin").

Raises:
[**NotImplementedError**](https://docs.python.org/3/library/exceptions.html#NotImplementedError "(in Python v3.14)") –

<!-- -->

mlxSCVI.get_setup_arg(*setup_arg*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1205-L1207)
Returns the string provided to setup of a specific setup_arg.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

mlxSCVI.get_state_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1201-L1203)
Returns the state registry for the AnnDataField registered with this instance.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

mlxSCVI.get_var_names(*legacy_mudata_format=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L192-L199)
Variable names of input data.

Return type:
[`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")

<!-- -->

*classmethod* mlxSCVI.load(*dir_path*, *adata=None*, *accelerator='auto'*, *device='auto'*, *prefix=None*, *backup_url=None*, *datamodule=None*, *allowed_classes_names_list=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L841-L993)
Instantiate a model from the saved output.

Parameters:
- **dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to saved outputs.

- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)") \| `MuData` \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the saved scvi setup dictionary. If None, will check for and load anndata saved with the model. If False, will load the model without AnnData.

- **accelerator** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") (default: `'auto'`)) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

- **device** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") \| [`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") (default: `'auto'`)) – The device to use. Can be set to a non-negative index (int or str) or “auto” for automatic selection based on the chosen accelerator. If set to “auto” and accelerator is not determined to be “cpu”, then device will be set to the first available device.

- **prefix** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Prefix of saved file names.

- **backup_url** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – URL to retrieve saved outputs from if not present on disk.

- **datamodule** ([`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.core.LightningDataModule.html#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.1)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – `EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.core.LightningDataModule.html#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.1)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)").

- **allowed_classes_names_list** ([`list`](https://docs.python.org/3/library/stdtypes.html#list "(in Python v3.14)")\[[`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – list of allowed classes names to be loaded (besides the original class name)

Returns:
Model with loaded state dictionaries.

Examples

    >>> model = ModelClass.load(save_path, adata)
    >>> model.get_....

<!-- -->

*static* mlxSCVI.load_registry(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1107-L1131)
Return the full registry saved with the model.

Parameters:
- **dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to saved outputs.

- **prefix** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Prefix of saved file names.

Return type:
[`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")

Returns:
The full registry saved with the model

<!-- -->

*classmethod* mlxSCVI.register_manager(*adata_manager*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L296-L312)
Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.

Stores the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") reference in a class-specific manager store. Intended for use in the `setup_anndata()` class method followed up by retrieval of the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") via the `_get_most_recent_anndata_manager()` method in the model init method.

Notes

Subsequent calls to this method with an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance referring to the same underlying AnnData object will overwrite the reference to previous [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager").

<!-- -->

mlxSCVI.save(*dir_path*, *prefix=None*, *overwrite=False*, *save_anndata=False*, *save_kwargs=None*, *legacy_mudata_format=False*, *datamodule=None*, *\*\*anndata_write_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L730-L839)
Save the state of the model.

Neither the trainer optimizer state nor the trainer history are saved. Model files are not expected to be reproducibly saved and loaded across versions until we reach version 1.0.

Parameters:
- **dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to a directory.

- **prefix** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Prefix to prepend to saved file names.

- **overwrite** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – Overwrite existing data or not. If False and directory already exists at dir_path, an error will be raised.

- **save_anndata** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – If True, also saves the anndata

- **save_kwargs** ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save "(in PyTorch vmain (2.13.0a0+git7e49a76 ))").

- **legacy_mudata_format** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – If `True`, saves the model `var_names` in the legacy format if the model was trained with a `MuData` object. The legacy format is a flat array with variable names across all modalities concatenated, while the new format is a dictionary with keys corresponding to the modality names and values corresponding to the variable names for each modality.

- **datamodule** ([`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.core.LightningDataModule.html#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.1)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – `EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.core.LightningDataModule.html#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.1)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)").

- **anndata_write_kwargs** – Kwargs for [`write()`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.write.html#anndata.AnnData.write "(in anndata v0.12.13)")

<!-- -->

*classmethod* mlxSCVI.setup_anndata(*adata*, *layer=None*, *batch_key=None*, *labels_key=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/_mlxscvi.py#L87-L126)
Set up AnnData object for training.

Parameters:
- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)")) – AnnData object.

- **layer** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – If not None, use this layer instead of X for training.

- **batch_key** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – If not None, use the obs column specified by this key as batch information.

- **labels_key** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – If not None, use the obs column specified by this key as labels.

- **categorical_covariate_keys** ([`list`](https://docs.python.org/3/library/stdtypes.html#list "(in Python v3.14)")\[[`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Keys in `adata.obs` for additional categorical covariates.

- **continuous_covariate_keys** ([`list`](https://docs.python.org/3/library/stdtypes.html#list "(in Python v3.14)")\[[`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Keys in `adata.obs` for additional continuous covariates.

<!-- -->

mlxSCVI.to_device(*device*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/_mlxscvi.py#L192-L203)
Move the model to a specific device.

MLX automatically handles device placement, so this is a no-op.

Parameters:
**device** – Target device.

<!-- -->

mlxSCVI.train(*max_epochs=None*, *accelerator='auto'*, *devices='auto'*, *train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *batch_size=128*, *datasplitter_kwargs=None*, *plan_kwargs=None*, *\*\*trainer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_mlxmixin.py#L29-L142)
Train the model.

Parameters:
- **max_epochs** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Number of passes through the dataset. If None, defaults to np.min(\[round((20000 / n_cells) \* 400), 400\])

- **accelerator** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") (default: `'auto'`)) – Accelerator type. MLX automatically selects the best available device.

- **devices** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") \| [`list`](https://docs.python.org/3/library/stdtypes.html#list "(in Python v3.14)")\[[`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)")\] \| [`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") (default: `'auto'`)) – Device selection. MLX automatically selects the best available device.

- **train_size** ([`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Training set size in the range \[0.0, 1.0\].

- **validation_size** ([`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Validation set size. If None, defaults to 1 - train_size.

- **shuffle_set_split** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `True`)) – Whether to shuffle indices before splitting.

- **batch_size** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.14)") (default: `128`)) – Minibatch size to use during training.

- **datasplitter_kwargs** ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Additional keyword arguments for DataSplitter.

- **plan_kwargs** ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Keyword arguments for the training plan.

- **\*\*trainer_kwargs** – Additional keyword arguments for training.

Returns:
self The trained model instance.

<!-- -->

mlxSCVI.transfer_fields(*adata*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L601-L606)
Transfer fields from a model to an AnnData object.

Return type:
[`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)")

<!-- -->

mlxSCVI.update_setup_method_args(*setup_method_args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1288-L1298)
Update setup method args.

Parameters:
**setup_method_args** ([`dict`](https://docs.python.org/3/library/stdtypes.html#dict "(in Python v3.14)")) – This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

<!-- -->

mlxSCVI.view_anndata_setup(*adata=None*, *hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1133-L1155)
Print summary of the setup for the initial AnnData or a given AnnData object.

Parameters:
- **adata** ([`AnnData`](https://anndata.readthedocs.io/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.12.13)") \| `MuData` \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – AnnData object setup with `setup_anndata` or [`transfer_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.transfer_fields "scvi.data.AnnDataManager.transfer_fields").

- **hide_state_registries** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")

<!-- -->

mlxSCVI.view_registry(*hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1172-L1199)
Prints summary of the registry.

Parameters:
**hide_state_registries** ([`bool`](https://docs.python.org/3/library/functions.html#bool "(in Python v3.14)") (default: `False`)) – If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")

<!-- -->

*static* mlxSCVI.view_setup_args(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1093-L1105)
Print args used to setup a saved model.

Parameters:
- **dir_path** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)")) – Path to saved outputs.

- **prefix** ([`str`](https://docs.python.org/3/library/stdtypes.html#str "(in Python v3.14)") \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)") (default: `None`)) – Prefix of saved file names.

Return type:
[`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")

<!-- -->

mlxSCVI.view_setup_method_args()[\[source\]](https://github.com/scverse/scvi-tools/blob/d4b2bbe6616afcc006d22e09e49ba25a0fa3a238/src/scvi/model/base/_base_model.py#L1157-L1170)
Prints setup kwargs used to produce a given registry.

Parameters:
**registry** – Registry produced by an AnnDataManager.

Return type:
[`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.14)")
