# scvi.external.DIAGVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.DIAGVI.html

# scvi.external.DIAGVI

class scvi.external.DIAGVI(*adatas*, *guidance_graph=None*, *mapping_df=None*, *n_latent=50*, *n_hidden=256*, *n_layers=2*, *dropout_rate=0.1*, *\*\*model_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L48-L1245)
Diagonal Multi-Modal Integration Variational Inference (DIAGVI) model.

Integrates multi-modal single-cell data using a guidance graph and supports semi-supervised learning and GMM priors.

The model architecture is inspired by GLUE (Cao & Gao, 2022). This scvi-tools implementation is based on GimVI. Handling of continuous data in decoder is inspired by CytoVI.

Parameters:
**adatas** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\] \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
Dictionary mapping input names to AnnData objects.

**guidance_graph** [`Data`](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.data.Data.html#torch_geometric.data.Data "(in pytorch_geometric v2.9.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Precomputed guidance graph. If None, it will be constructed from the data by using overlapping feature names.

**mapping_df** [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
DataFrame specifying feature correspondences between modalities (used to compute the guidance graph).

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
Dimensionality of the latent space.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Number of nodes per hidden layer.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers used for encoder and decoder NNs.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks.

**\*\*model_kwargs**
Additional keyword arguments for [`DIAGVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.diagvi.DIAGVAE.html#scvi.external.diagvi.DIAGVAE "scvi.external.diagvi._module.DIAGVAE").

Examples

    >>> adatas = {"rna_data": adata_rna, "protein_data": adata_protein}
    >>> model = DIAGVI(adatas)
    >>> model.train()

## Attributes table

|                                                                                                                                          |                                                     |
|------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`adata`](#scvi.external.DIAGVI.adata "scvi.external.DIAGVI.adata")                                                                      | Data attached to model instance.                    |
| [`adata_manager`](#scvi.external.DIAGVI.adata_manager "scvi.external.DIAGVI.adata_manager")                                              | Manager instance associated with self.adata.        |
| [`device`](#scvi.external.DIAGVI.device "scvi.external.DIAGVI.device")                                                                   | The current device that the module's params are on. |
| [`get_normalized_function_name`](#scvi.external.DIAGVI.get_normalized_function_name "scvi.external.DIAGVI.get_normalized_function_name") | What the get normalized functions name is           |
| [`history`](#scvi.external.DIAGVI.history "scvi.external.DIAGVI.history")                                                                | Returns computed metrics during training.           |
| [`is_trained`](#scvi.external.DIAGVI.is_trained "scvi.external.DIAGVI.is_trained")                                                       | Whether the model has been trained.                 |
| [`registry`](#scvi.external.DIAGVI.registry "scvi.external.DIAGVI.registry")                                                             | Data attached to model instance.                    |
| [`run_id`](#scvi.external.DIAGVI.run_id "scvi.external.DIAGVI.run_id")                                                                   | Returns the run id of the model.                    |
| [`run_name`](#scvi.external.DIAGVI.run_name "scvi.external.DIAGVI.run_name")                                                             | Returns the run name of the model.                  |
| [`summary_string`](#scvi.external.DIAGVI.summary_string "scvi.external.DIAGVI.summary_string")                                           | Summary string of the model.                        |
| [`test_indices`](#scvi.external.DIAGVI.test_indices "scvi.external.DIAGVI.test_indices")                                                 | Observations that are in test set.                  |
| [`train_indices`](#scvi.external.DIAGVI.train_indices "scvi.external.DIAGVI.train_indices")                                              | Observations that are in train set.                 |
| [`validation_indices`](#scvi.external.DIAGVI.validation_indices "scvi.external.DIAGVI.validation_indices")                               | Observations that are in validation set.            |

## Methods table

|                                                                                                                                                                    |                                                                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`construct_custom_guidance_graph`](#scvi.external.DIAGVI.construct_custom_guidance_graph "scvi.external.DIAGVI.construct_custom_guidance_graph")(input_dict, ...) | Constructs a custom guidance graph defined by the mapping_df.                                                                                                                                               |
| [`convert_legacy_save`](#scvi.external.DIAGVI.convert_legacy_save "scvi.external.DIAGVI.convert_legacy_save")(dir_path, output_dir_path)                           | Converts a legacy saved model (\<v0.15.0) to the updated save format.                                                                                                                                       |
| [`data_registry`](#scvi.external.DIAGVI.data_registry "scvi.external.DIAGVI.data_registry")(registry_key)                                                          | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                 |
| [`deregister_manager`](#scvi.external.DIAGVI.deregister_manager "scvi.external.DIAGVI.deregister_manager")(\[adata\])                                              | Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`. |
| [`differential_abundance`](#scvi.external.DIAGVI.differential_abundance "scvi.external.DIAGVI.differential_abundance")(\*args, \*\*kwargs)                         | Not implemented for this model class.                                                                                                                                                                       |
| [`get_aggregated_posterior`](#scvi.external.DIAGVI.get_aggregated_posterior "scvi.external.DIAGVI.get_aggregated_posterior")(\[adata, indices, ...\])              | Compute the aggregated posterior over the `u` latent representations.                                                                                                                                       |
| [`get_anndata_manager`](#scvi.external.DIAGVI.get_anndata_manager "scvi.external.DIAGVI.get_anndata_manager")(adata\[, required\])                                 | Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.         |
| [`get_elbo`](#scvi.external.DIAGVI.get_elbo "scvi.external.DIAGVI.get_elbo")(\[adata, indices, batch_size, ...\])                                                  | Compute the evidence lower bound (ELBO) on the data.                                                                                                                                                        |
| [`get_from_registry`](#scvi.external.DIAGVI.get_from_registry "scvi.external.DIAGVI.get_from_registry")(adata, registry_key)                                       | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                 |
| [`get_imputed_values`](#scvi.external.DIAGVI.get_imputed_values "scvi.external.DIAGVI.get_imputed_values")(query_name\[, ...\])                                    | Return imputed values for a given query modality.                                                                                                                                                           |
| [`get_latent_representation`](#scvi.external.DIAGVI.get_latent_representation "scvi.external.DIAGVI.get_latent_representation")(\[adatas, indices, ...\])          | Return the latent space embedding for each dataset.                                                                                                                                                         |
| [`get_marginal_ll`](#scvi.external.DIAGVI.get_marginal_ll "scvi.external.DIAGVI.get_marginal_ll")(\[adata, indices, ...\])                                         | Compute the marginal log-likehood of the data.                                                                                                                                                              |
| [`get_normalized_expression`](#scvi.external.DIAGVI.get_normalized_expression "scvi.external.DIAGVI.get_normalized_expression")(\*args, \*\*kwargs)                | Not implemented for this model class.                                                                                                                                                                       |
| [`get_reconstruction_error`](#scvi.external.DIAGVI.get_reconstruction_error "scvi.external.DIAGVI.get_reconstruction_error")(\[adata, indices, ...\])              | Compute the reconstruction error on the data.                                                                                                                                                               |
| [`get_setup_arg`](#scvi.external.DIAGVI.get_setup_arg "scvi.external.DIAGVI.get_setup_arg")(setup_arg)                                                             | Returns the string provided to setup of a specific setup_arg.                                                                                                                                               |
| [`get_state_registry`](#scvi.external.DIAGVI.get_state_registry "scvi.external.DIAGVI.get_state_registry")(registry_key)                                           | Returns the state registry for the AnnDataField registered with this instance.                                                                                                                              |
| [`get_var_names`](#scvi.external.DIAGVI.get_var_names "scvi.external.DIAGVI.get_var_names")(\[legacy_mudata_format\])                                              | Variable names of input data.                                                                                                                                                                               |
| [`load`](#scvi.external.DIAGVI.load "scvi.external.DIAGVI.load")(dir_path\[, adatas, accelerator, ...\])                                                           | Load a saved DIAGVI model from disk.                                                                                                                                                                        |
| [`load_registry`](#scvi.external.DIAGVI.load_registry "scvi.external.DIAGVI.load_registry")(dir_path\[, prefix\])                                                  | Return the full registry saved with the model.                                                                                                                                                              |
| [`posterior_predictive_sample`](#scvi.external.DIAGVI.posterior_predictive_sample "scvi.external.DIAGVI.posterior_predictive_sample")(\[adatas, ...\])             | Generate posterior predictive samples for each modality.                                                                                                                                                    |
| [`predict_celltype`](#scvi.external.DIAGVI.predict_celltype "scvi.external.DIAGVI.predict_celltype")(labeled_modality\[, ...\])                                    | Predict cell type labels using a trained classifier.                                                                                                                                                        |
| [`register_manager`](#scvi.external.DIAGVI.register_manager "scvi.external.DIAGVI.register_manager")(adata_manager)                                                | Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.      |
| [`save`](#scvi.external.DIAGVI.save "scvi.external.DIAGVI.save")(dir_path\[, prefix, overwrite, ...\])                                                             | Save the DIAGVI model and optionally the AnnData objects.                                                                                                                                                   |
| [`setup_annbatch`](#scvi.external.DIAGVI.setup_annbatch "scvi.external.DIAGVI.setup_annbatch")(\[collection_path, paths, ...\])                                    | Set up a model from on-disk AnnData files via the annbatch streaming loader.                                                                                                                                |
| [`setup_anndata`](#scvi.external.DIAGVI.setup_anndata "scvi.external.DIAGVI.setup_anndata")(adata\[, layer, batch_key, ...\])                                      | Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.                                                 |
| [`setup_mudata`](#scvi.external.DIAGVI.setup_mudata "scvi.external.DIAGVI.setup_mudata")(mdata, modalities\[, batch_key, ...\])                                    | Register a MuData object for use with DIAGVI.                                                                                                                                                               |
| [`to_device`](#scvi.external.DIAGVI.to_device "scvi.external.DIAGVI.to_device")(device)                                                                            | Move the model to the device.                                                                                                                                                                               |
| [`train`](#scvi.external.DIAGVI.train "scvi.external.DIAGVI.train")(\[max_epochs, lr, batch_size, ...\])                                                           | Train the DIAGVI model.                                                                                                                                                                                     |
| [`transfer_fields`](#scvi.external.DIAGVI.transfer_fields "scvi.external.DIAGVI.transfer_fields")(adata, \*\*kwargs)                                               | Transfer fields from a model to an AnnData object.                                                                                                                                                          |
| [`update_setup_method_args`](#scvi.external.DIAGVI.update_setup_method_args "scvi.external.DIAGVI.update_setup_method_args")(setup_method_args)                    | Update setup method args.                                                                                                                                                                                   |
| [`view_anndata_setup`](#scvi.external.DIAGVI.view_anndata_setup "scvi.external.DIAGVI.view_anndata_setup")(\[adata, ...\])                                         | Print summary of the setup for the initial AnnData or a given AnnData object.                                                                                                                               |
| [`view_registry`](#scvi.external.DIAGVI.view_registry "scvi.external.DIAGVI.view_registry")(\[hide_state_registries\])                                             | Prints summary of the registry.                                                                                                                                                                             |
| [`view_setup_args`](#scvi.external.DIAGVI.view_setup_args "scvi.external.DIAGVI.view_setup_args")(dir_path\[, prefix\])                                            | Print args used to setup a saved model.                                                                                                                                                                     |
| [`view_setup_method_args`](#scvi.external.DIAGVI.view_setup_method_args "scvi.external.DIAGVI.view_setup_method_args")()                                           | Prints setup kwargs used to produce a given registry.                                                                                                                                                       |

## Attributes

DIAGVI.adata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L184-L187)
Data attached to model instance.

<!-- -->

DIAGVI.adata_manager[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L213-L216)
Manager instance associated with self.adata.

<!-- -->

DIAGVI.device[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L243-L246)
The current device that the module’s params are on.

<!-- -->

DIAGVI.get_normalized_function_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1149-L1152)
What the get normalized functions name is

<!-- -->

DIAGVI.history[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L717-L720)
Returns computed metrics during training.

<!-- -->

DIAGVI.is_trained[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L681-L684)
Whether the model has been trained.

<!-- -->

DIAGVI.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L189-L192)
Data attached to model instance.

<!-- -->

DIAGVI.run_id[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L731-L734)
Returns the run id of the model. Used in MLFlow

<!-- -->

DIAGVI.run_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L722-L725)
Returns the run name of the model. Used in MLFlow

<!-- -->

DIAGVI.summary_string[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1140-L1147)
Summary string of the model.

<!-- -->

DIAGVI.test_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L686-L689)
Observations that are in test set.

<!-- -->

DIAGVI.train_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L691-L694)
Observations that are in train set.

<!-- -->

DIAGVI.validation_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L696-L699)
Observations that are in validation set.

## Methods

static DIAGVI.construct_custom_guidance_graph(*input_dict*, *mapping_df*, *weight=1.0*, *sign=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L523-L622)
Constructs a custom guidance graph defined by the mapping_df.

Parameters:
**input_dict** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\]
Dictionary mapping modality names (e.g., “scRNAseq”, “seqFISH”) to their respective AnnData objects. The keys in this dictionary must match the column names in `mapping_df`.

**mapping_df** [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")
DataFrame specifying feature correspondences between modalities. Each column should correspond to a modality name in input_dict, and each row defines a feature pair.

**weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Edge weight assigned to cross-modality edges.

**sign** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Edge sign assigned to cross-modality edges.

Return type:
[`Data`](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.data.Data.html#torch_geometric.data.Data "(in pytorch_geometric v2.9.0)")

Returns:
A PyTorch Geometric Data object representing the guidance graph, including node features, edge indices, edge weights, edge signs, and modality-specific feature indices.

Notes

- Features are renamed to include the modality name as a suffix.

- Self-loops are added for all features with weight=1.0 and sign=1.0.

- Missing features in the mapping are silently skipped.

<!-- -->

classmethod DIAGVI.convert_legacy_save(*dir_path*, *output_dir_path*, *overwrite=False*, *prefix=None*, *\*\*save_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1081-L1138)
Converts a legacy saved model (\<v0.15.0) to the updated save format.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to the directory where the legacy model is saved.

**output_dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to save converted save files.

**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Overwrite existing data or not. If `False` and directory already exists at `output_dir_path`, an error will be raised.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

**\*\*save_kwargs**
Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save "(in PyTorch main (2.13.0a0+git7e49a76 ))").

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

DIAGVI.data_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L329-L344)
Returns the object in AnnData associated with the key in the data registry.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
key of an object to get from `self.data_registry`

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
The requested data.

<!-- -->

DIAGVI.deregister_manager(*adata=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L346-L376)
Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`.

If `adata` is `None`, deregisters all [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

<!-- -->

DIAGVI.differential_abundance(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1748-L1759)
Not implemented for this model class.

Available in models that inherit from [`VAEMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin "scvi.model.base.VAEMixin").

Raises:
[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError "(in Python v3.15)") –

<!-- -->

DIAGVI.get_aggregated_posterior(*adata=None*, *indices=None*, *batch_size=None*, *dof=3.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L398-L449)
Compute the aggregated posterior over the `u` latent representations.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use. Defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch size to use for computing the latent representation.

**dof** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `3.0`)
Degrees of freedom for the Student’s t-distribution components. If `None`, components are Normal.

Return type:
[`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
A mixture distribution of the aggregated posterior.

<!-- -->

DIAGVI.get_anndata_manager(*adata*, *required=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L422-L471)
Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.

Requires `self.id` has been set. Checks for an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") specific to this model instance.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
AnnData object to find a manager instance for.

**required** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, errors on missing manager. Otherwise, returns None when manager is missing.

Return type:
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

DIAGVI.get_elbo(*adata=None*, *indices=None*, *batch_size=None*, *dataloader=None*, *return_mean=True*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L40-L111)
Compute the evidence lower bound (ELBO) on the data.

The ELBO is the reconstruction error plus the Kullback-Leibler (KL) divergences between the variational distributions and the priors. It is different from the marginal log-likelihood; specifically, it is a lower bound on the marginal log-likelihood plus a term that is constant with respect to the variational distribution. It still gives good insights on the modeling of the data and is fast to compute.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object with [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "(in anndata v0.14.0)") in the same order as the ones used to train the model. If `None` and `dataloader` is also `None`, it defaults to the object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of observations in `adata` to use. If `None`, defaults to all observations. Ignored if `dataloader` is not `None`.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for the forward pass. If `None`, defaults to `scvi.settings.batch_size`. Ignored if `dataloader` is not `None`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the ELBO or the ELBO for each observation.

**data_loader_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for data loader, in dict form.

**\*\*kwargs**
Additional keyword arguments to pass into the forward method of the module.

Return type:
[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")

Returns:
Evidence lower bound (ELBO) of the data.

Notes

This is not the negative ELBO, so higher is better.

<!-- -->

DIAGVI.get_from_registry(*adata*, *registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L473-L500)
Returns the object in AnnData associated with the key in the data registry.

AnnData object should be registered with the model prior to calling this function via the `self._validate_anndata` method.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
key of object to get from the data registry.

**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
AnnData to pull data from.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
The requested data as a NumPy array.

<!-- -->

DIAGVI.get_imputed_values(*query_name*, *query_adata=None*, *indices=None*, *deterministic=True*, *batch_size=2048*, *reference_batch=None*, *reference_libsize=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L770-L929)
Return imputed values for a given query modality.

Parameters:
**query_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Name of the query modality.

**query_adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object for the query modality. If None, uses the registered AnnData.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to use. If `None`, all cells are used.

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use deterministic inference (posterior mean).

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2048`)
Minibatch size for data loading.

**reference_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Reference batch index or array for imputation. Can be a scalar, a length-1 array, or an array with length equal to the number of queried cells.

**reference_libsize** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Reference library size(s) for imputation. Can be a scalar, a length-1 array, or an array with length equal to the number of queried cells.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
Imputed values.

<!-- -->

DIAGVI.get_latent_representation(*adatas=None*, *indices=None*, *batch_size=1024*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L624-L681)
Return the latent space embedding for each dataset.

Parameters:
**adatas** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\] \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Modalities to compute embeddings for. If None, uses all modalities.

**indices** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary mapping modality names to indices of cells to use. If `None`, all cells are used for each modality.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1024`)
Minibatch size for data loading.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

Returns:
Dictionary mapping modality names to latent embeddings.

<!-- -->

DIAGVI.get_marginal_ll(*adata=None*, *indices=None*, *n_mc_samples=1000*, *batch_size=None*, *return_mean=True*, *dataloader=None*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L113-L212)
Compute the marginal log-likehood of the data.

The computation here is a biased estimator of the marginal log-likelihood of the data.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object with [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "(in anndata v0.14.0)") in the same order as the ones used to train the model. If `None` and `dataloader` is also `None`, it defaults to the object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of observations in `adata` to use. If `None`, defaults to all observations. Ignored if `dataloader` is not `None`.

**n_mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)
Number of Monte Carlo samples to use for the estimator. Passed into the module’s `marginal_ll` method.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for the forward pass. If `None`, defaults to `scvi.settings.batch_size`. Ignored if `dataloader` is not `None`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the marginal log-likelihood or the marginal-log likelihood for each observation.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**data_loader_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for data loader, in dict form.

**\*\*kwargs**
Additional keyword arguments to pass into the module’s `marginal_ll` method.

Return type:
[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| torch.Tensor

Returns:
If `True`, returns the mean marginal log-likelihood. Otherwise returns a tensor of shape `(n_obs,)` with the marginal log-likelihood for each observation.

Notes

This is not the negative log-likelihood, so higher is better.

<!-- -->

DIAGVI.get_normalized_expression(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1735-L1746)
Not implemented for this model class.

Available in RNA models that inherit from [`RNASeqMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin").

Raises:
[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError "(in Python v3.15)") –

<!-- -->

DIAGVI.get_reconstruction_error(*adata=None*, *indices=None*, *batch_size=None*, *dataloader=None*, *return_mean=True*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L214-L287)
Compute the reconstruction error on the data.

The reconstruction error is the negative log likelihood of the data given the latent variables. It is different from the marginal log-likelihood, but still gives good insights on the modeling of the data and is fast to compute. This is typically written as \\p(x \mid z)\\, the likelihood term given one posterior sample.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object with [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "(in anndata v0.14.0)") in the same order as the ones used to train the model. If `None` and `dataloader` is also `None`, it defaults to the object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of observations in `adata` to use. If `None`, defaults to all observations. Ignored if `dataloader` is not `None`

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for the forward pass. If `None`, defaults to `scvi.settings.batch_size`. Ignored if `dataloader` is not `None`

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean reconstruction loss or the reconstruction loss for each observation.

**data_loader_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for data loader, in dict form.

**\*\*kwargs**
Additional keyword arguments to pass into the forward method of the module.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\]

Returns:
Reconstruction error for the data.

Notes

This is not the negative reconstruction error, so higher is better.

<!-- -->

DIAGVI.get_setup_arg(*setup_arg*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1640-L1642)
Returns the string provided to setup of a specific setup_arg.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

DIAGVI.get_state_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1636-L1638)
Returns the state registry for the AnnDataField registered with this instance.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

DIAGVI.get_var_names(*legacy_mudata_format=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L194-L201)
Variable names of input data.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

classmethod DIAGVI.load(*dir_path*, *adatas=None*, *accelerator='auto'*, *device='auto'*, *prefix=None*, *backup_url=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L1001-L1122)
Load a saved DIAGVI model from disk.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Directory path where the model was saved.

**adatas** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary mapping modality names to AnnData objects. Required when the model was saved with `save_anndata=False`.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**device** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix used when saving the model.

**backup_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
URL to download the model from if not found locally.

Return type:
[`DIAGVI`](#scvi.external.DIAGVI "scvi.external.diagvi._model.DIAGVI")

Returns:
Loaded DIAGVI model instance.

Raises:
[**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError "(in Python v3.15)") – If the saved model is from a different class or missing setup inputs.

<!-- -->

static DIAGVI.load_registry(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1542-L1566)
Return the full registry saved with the model.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to saved outputs.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

Returns:
The full registry saved with the model

<!-- -->

DIAGVI.posterior_predictive_sample(*adatas=None*, *indices=None*, *n_samples=1*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L683-L768)
Generate posterior predictive samples for each modality.

This method generates samples from the posterior predictive distribution p(x̂\|x) for each modality, which can be used for model criticism via [`PosteriorPredictiveCheck`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html#scvi.criticism.PosteriorPredictiveCheck "scvi.criticism.PosteriorPredictiveCheck").

Parameters:
**adatas** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary mapping modality names to AnnData objects. If `None`, defaults to the AnnData objects used to initialize the model.

**indices** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary mapping modality names to indices of cells to use. If `None`, all cells are used for each modality.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior predictive samples to generate per cell.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading. Defaults to `scvi.settings.batch_size`.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

Returns:
Dictionary mapping modality names to arrays of shape `(n_cells, n_features, n_samples)` if `n_samples > 1`, else `(n_cells, n_features)`.

<!-- -->

DIAGVI.predict_celltype(*labeled_modality*, *target_modality=None*, *target_adata=None*, *indices=None*, *batch_size=2048*, *deterministic=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L1124-L1245)
Predict cell type labels using a trained classifier.

Parameters:
**labeled_modality** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Name of the modality for which the classifier was trained. A classifier must have been trained for this modality (i.e., labels_key must have been provided during setup_anndata for this modality).

**target_modality** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the modality to predict cell types for. If None, defaults to the other modality (not labeled_modality) for cross-modal label transfer.

**target_adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object for the target modality. If None, uses the registered AnnData.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to predict. If `None`, all cells are used.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2048`)
Minibatch size for data loading.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

Returns:
Dictionary with keys: - “predictions”: Array of predicted label categories (strings) - “probabilities”: Array of class probabilities (n_cells, n_classes) - “confidence”: Array of maximum probability for each cell

Raises:
[**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError "(in Python v3.15)") – If labeled_modality is not a valid modality name. If target_modality is not a valid modality name. If no classifier was trained for the labeled modality.

<!-- -->

classmethod DIAGVI.register_manager(*adata_manager*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L298-L314)
Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.

Stores the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") reference in a class-specific manager store. Intended for use in the `setup_anndata()` class method followed up by retrieval of the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") via the `_get_most_recent_anndata_manager()` method in the model init method.

Notes

Subsequent calls to this method with an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance referring to the same underlying AnnData object will overwrite the reference to previous [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager").

<!-- -->

DIAGVI.save(*dir_path*, *prefix=None*, *overwrite=False*, *save_anndata=False*, *save_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L931-L999)
Save the DIAGVI model and optionally the AnnData objects.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Directory path to save the model and AnnData objects.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix for the saved model file name.

**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to overwrite the directory if it already exists.

**save_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to save the AnnData objects used to train the model.

**save_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments for torch.save.

Raises:
[**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError "(in Python v3.15)") – If dir_path exists and overwrite is False.

<!-- -->

classmethod DIAGVI.setup_annbatch(*collection_path=None*, *paths=None*, *batch_key=None*, *labels_key=None*, *sample_key=None*, *unlabeled_category='Unknown'*, *layer=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *rebuild=True*, *batch_size=4096*, *chunk_size=256*, *preload_nchunks=32*, *preload_to_gpu=True*, *dataset_size='20GB'*, *shuffle=False*, *var_subset=None*, *merge=None*, *adatas=None*, *use_class_sampler=False*, *class_sampler_key=None*, *class_weights=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1179-L1526)
Set up a model from on-disk AnnData files via the annbatch streaming loader.

Builds (or reuses) a zarr-backed [`DatasetCollection`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.DatasetCollection.html#annbatch.DatasetCollection "(in Project name not set v0.4.1.dev1+gcf3cc36e1)") from the supplied h5ad file paths, then wraps it in a [`AnnbatchDataModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnbatchDataModule.html#scvi.dataloaders.AnnbatchDataModule "scvi.dataloaders.AnnbatchDataModule") ready for training.

Parameters:
**collection_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Directory where the zarr collection is written (or already exists). If `None` (default), a path is auto-generated as `"./{ModelName}_annbatch.zarr"` in the current working directory.

**paths** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Paths to h5ad files that make up the training dataset. If `None`, an existing collection at `collection_path` is opened without rebuilding — useful when the zarr store was created by a previous call. Must be provided when the store does not exist yet.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column in `obs` to use as the batch variable.

**labels_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column in `obs` to use as the cell-type / label variable.

**sample_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Column in `obs` to use as the sample variable. Used by models like MrVI.

**unlabeled_category** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'Unknown'`)
Value used to mark unlabeled cells in `labels_key`. Required by semi-supervised models such as SCANVI. Defaults to `"Unknown"`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Layer in the h5ad files to use as the count matrix. `None` uses `adata.X` (falling back to `adata.raw.X` when a raw slot exists).

**categorical_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional categorical covariate columns in `obs`.

**continuous_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional continuous covariate columns in `obs`.

**rebuild** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, always rebuild the zarr collection even if it already exists on disk. If `False` (default), reuse an existing collection and skip the (potentially expensive) `add_adatas` step.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `4096`)
Number of cells per batch yielded by the [`Loader`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.Loader.html#annbatch.Loader "(in Project name not set v0.4.1.dev1+gcf3cc36e1)").

**chunk_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Number of cells loaded from disk contiguously per read.

**preload_nchunks** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `32`)
Number of chunks to preload and shuffle in memory.

**preload_to_gpu** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether the loader should move data to GPU before yielding.

**dataset_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'20GB'`)
Number of observations to load into memory for shuffling / pre-processing when building the collection, or annbatch’s human-readable size strings, e.g. `"20GB"`.

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to pre-shuffle cells when building the collection.

**var_subset** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional list of gene names to restrict the collection to (passed as `var_subset` to `add_adatas`).

**merge** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'same'`, `'unique'`, `'first'`, `'only'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
How annbatch should merge `var` metadata across inputs. Passed through to [`annbatch.DatasetCollection.add_adatas()`](https://annbatch.readthedocs.io/en/latest/generated/annbatch.DatasetCollection.html#annbatch.DatasetCollection.add_adatas "(in Project name not set v0.4.1.dev1+gcf3cc36e1)").

Returns:
[`AnnbatchDataModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnbatchDataModule.html#scvi.dataloaders.AnnbatchDataModule "scvi.dataloaders.AnnbatchDataModule") A configured datamodule whose `registry` can be passed directly to the model constructor, e.g. `model = SCVI(registry=dm.registry)`.

Notes

After training, saving and reloading the model requires reconstructing the datamodule manually and passing it to [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load") via the `datamodule` argument — the same pattern used by all custom datamodules.

<!-- -->

classmethod DIAGVI.setup_anndata(*adata*, *layer=None*, *batch_key=None*, *labels_key=None*, *likelihood='nb'*, *normalize_lib=True*, *gmm_prior=False*, *n_mixture_components=10*, *unlabeled_category='unknown'*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L326-L440)
Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object to register.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for batch information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_batch']`. If `None`, assigns the same batch to all the data.

**labels_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for label information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_labels']`. If `None`, assigns the same label to all the data.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
if not `None`, uses this as the key in `adata.layers` for raw count data.

**likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'nb'`, `'zinb'`, `'nbmixture'`, `'normal'`, `'log1pnormal'`, `'ziln'`, `'zig'`\] (default: `'nb'`)
Likelihood model for this modality (default: ‘nb’). One of: - ‘nb’ : Negative Binomial - ‘zinb’ : Zero-Inflated Negative Binomial - ‘nbmixture’ : Negative Binomial Mixture (for protein data with background/foreground) - ‘normal’ : Normal distribution - ‘log1pnormal’ : Log1p Normal distribution - ‘ziln’ : Zero-Inflated Log Normal distribution - ‘zig’ : Zero-Inflated Gamma distribution

**normalize_lib** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to normalize counts with library size in the model.

**gmm_prior** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use a GMM prior for this modality.

**n_mixture_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of mixture components for the GMM prior. If labels_key is provided, this parameter is ignored and set to the number of unique labels in labels_key.

**unlabeled_category** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'unknown'`)
Category for unlabeled cells in labels_key.

**\*\*kwargs**
Additional keyword arguments.

<!-- -->

classmethod DIAGVI.setup_mudata(*mdata*, *modalities*, *batch_key=None*, *labels_key=None*, *layer=None*, *likelihood='nb'*, *normalize_lib=True*, *gmm_prior=False*, *n_mixture_components=10*, *unlabeled_category='unknown'*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L442-L521)
Register a MuData object for use with DIAGVI.

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
MuData object containing multiple modalities.

**modalities** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
List of two modality names from mdata.mod to use.

**batch_key** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Key(s) in adata.obs for batch annotation. Can be a single string (applied to all modalities) or a dict mapping modality names to keys.

**labels_key** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Key(s) in adata.obs for cell type labels.

**layer** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Layer(s) in adata to use as input.

**likelihood** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'nb'`, `'zinb'`, `'nbmixture'`, `'normal'`\]\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'nb'`)
Likelihood model(s) for each modality. Options: ‘nb’, ‘zinb’, ‘nbmixture’, ‘normal’. Default is ‘nb’.

**normalize_lib** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to normalize counts with library size in the model for each modality.

**gmm_prior** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use GMM prior for each modality. Default is False.

**n_mixture_components** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of mixture components for the GMM prior for each modality. If labels_key is provided, this parameter is ignored and set to the number of unique labels in labels_key.

**unlabeled_category** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'unknown'`)
Category name for unlabeled cells. Default is ‘unknown’.

**\*\*kwargs**
Additional keyword arguments passed to setup_anndata.

<!-- -->

DIAGVI.to_device(*device*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L218-L241)
Move the model to the device.

Parameters:
**device** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`device`](https://docs.pytorch.org/docs/master/tensor_attributes.html#torch.device "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Device to move model to. Options: ‘cpu’ for CPU, integer GPU index (e.g., 0), ‘cuda:X’ where X is the GPU index (e.g. ‘cuda:0’), or a torch.device object (including XLA devices for TPU). See torch.device for more info.

Examples

    >>> adata = scvi.data.synthetic_iid()
    >>> model = scvi.model.SCVI(adata)
    >>> model.to_device("cpu")  # moves model to CPU
    >>> model.to_device("cuda:0")  # moves model to GPU 0
    >>> model.to_device(0)  # also moves model to GPU 0

<!-- -->

DIAGVI.train(*max_epochs=None*, *lr=0.001*, *batch_size=256*, *train_size=0.9*, *accelerator='auto'*, *devices='auto'*, *shuffle_set_split=True*, *datasplitter_kwargs=None*, *plan_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_model.py#L179-L324)
Train the DIAGVI model.

Parameters:
**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Maximum number of training epochs. If None, a heuristic is used.

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
Learning rate for optimization.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Minibatch size for training.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**devices** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The devices to use. Can be set to a non-negative index (`int` or `str`), a sequence of device indices (`list` or comma-separated `str`), the value `-1` to indicate all available devices, or `"auto"` for automatic selection based on the chosen `accelerator`. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `devices` will be set to the first available device.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.9`)
Proportion of data to use for training (rest for validation).

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle data before splitting into train/validation.

**datasplitter_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments for the DataSplitter and DataLoaders. Can be either:

- A dict of shared kwargs applied to all modalities

- A nested dict mapping modality names to their specific kwargs, e.g., `{"rna": {"external_indexing": [train, val, test]}, "protein": {...}}`

**plan_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments for the training plan.

**\*\*kwargs**
Additional keyword arguments for the Trainer.

<!-- -->

DIAGVI.transfer_fields(*adata*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L605-L610)
Transfer fields from a model to an AnnData object.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

<!-- -->

DIAGVI.update_setup_method_args(*setup_method_args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1723-L1733)
Update setup method args.

Parameters:
**setup_method_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

<!-- -->

DIAGVI.view_anndata_setup(*adata=None*, *hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1568-L1590)
Print summary of the setup for the initial AnnData or a given AnnData object.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object setup with `setup_anndata` or [`transfer_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.transfer_fields "scvi.data.AnnDataManager.transfer_fields").

**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

DIAGVI.view_registry(*hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1607-L1634)
Prints summary of the registry.

Parameters:
**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

static DIAGVI.view_setup_args(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1528-L1540)
Print args used to setup a saved model.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to saved outputs.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

DIAGVI.view_setup_method_args()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1592-L1605)
Prints setup kwargs used to produce a given registry.

Parameters:
**registry**
Registry produced by an AnnDataManager.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
