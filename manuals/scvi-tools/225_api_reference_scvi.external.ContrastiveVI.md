# scvi.external.ContrastiveVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.ContrastiveVI.html

# scvi.external.ContrastiveVI

class scvi.external.ContrastiveVI(*adata*, *n_hidden=128*, *n_background_latent=10*, *n_salient_latent=10*, *n_layers=1*, *dropout_rate=0.1*, *use_observed_lib_size=True*, *wasserstein_penalty=0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L50-L860)
contrastive variational inference \[[Weinberger *et al.*, 2023](https://docs.scvi-tools.org/en/stable/references.html#id35 "Ethan Weinberger, Chris Lin, and Su-In Lee. Isolating salient variations of interest in single-cell data with contrastivevi. Nature Methods, 20(9):1336–1345, August 2023. doi:10.1038/s41592-023-01955-3.")\].

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object that has been registered via [`setup_anndata()`](#scvi.external.ContrastiveVI.setup_anndata "scvi.external.ContrastiveVI.setup_anndata").

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer.

**n_background_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the background shared latent space.

**n_salient_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the salient latent space.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks.

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Use observed library size for RNA as scaling factor in mean of conditional distribution.

**wasserstein_penalty** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)
Weight of the Wasserstein distance loss that further discourages background shared variations from leaking into the salient latent space.

Notes

See further usage examples in the following tutorial:

1.  [Isolating perturbation-induced variations with contrastiveVI](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/contrastiveVI_tutorial.html)

## Attributes table

|                                                                                                                                                        |                                                     |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`adata`](#scvi.external.ContrastiveVI.adata "scvi.external.ContrastiveVI.adata")                                                                      | Data attached to model instance.                    |
| [`adata_manager`](#scvi.external.ContrastiveVI.adata_manager "scvi.external.ContrastiveVI.adata_manager")                                              | Manager instance associated with self.adata.        |
| [`device`](#scvi.external.ContrastiveVI.device "scvi.external.ContrastiveVI.device")                                                                   | The current device that the module's params are on. |
| [`get_normalized_function_name`](#scvi.external.ContrastiveVI.get_normalized_function_name "scvi.external.ContrastiveVI.get_normalized_function_name") | What the get normalized functions name is           |
| [`history`](#scvi.external.ContrastiveVI.history "scvi.external.ContrastiveVI.history")                                                                | Returns computed metrics during training.           |
| [`is_trained`](#scvi.external.ContrastiveVI.is_trained "scvi.external.ContrastiveVI.is_trained")                                                       | Whether the model has been trained.                 |
| [`registry`](#scvi.external.ContrastiveVI.registry "scvi.external.ContrastiveVI.registry")                                                             | Data attached to model instance.                    |
| [`run_id`](#scvi.external.ContrastiveVI.run_id "scvi.external.ContrastiveVI.run_id")                                                                   | Returns the run id of the model.                    |
| [`run_name`](#scvi.external.ContrastiveVI.run_name "scvi.external.ContrastiveVI.run_name")                                                             | Returns the run name of the model.                  |
| [`summary_string`](#scvi.external.ContrastiveVI.summary_string "scvi.external.ContrastiveVI.summary_string")                                           | Summary string of the model.                        |
| [`test_indices`](#scvi.external.ContrastiveVI.test_indices "scvi.external.ContrastiveVI.test_indices")                                                 | Observations that are in test set.                  |
| [`train_indices`](#scvi.external.ContrastiveVI.train_indices "scvi.external.ContrastiveVI.train_indices")                                              | Observations that are in train set.                 |
| [`validation_indices`](#scvi.external.ContrastiveVI.validation_indices "scvi.external.ContrastiveVI.validation_indices")                               | Observations that are in validation set.            |

## Methods table

|                                                                                                                                                                                          |                                                                                                                                                                                                             |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`convert_legacy_save`](#scvi.external.ContrastiveVI.convert_legacy_save "scvi.external.ContrastiveVI.convert_legacy_save")(dir_path, output_dir_path)                                   | Converts a legacy saved model (\<v0.15.0) to the updated save format.                                                                                                                                       |
| [`data_registry`](#scvi.external.ContrastiveVI.data_registry "scvi.external.ContrastiveVI.data_registry")(registry_key)                                                                  | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                 |
| [`deregister_manager`](#scvi.external.ContrastiveVI.deregister_manager "scvi.external.ContrastiveVI.deregister_manager")(\[adata\])                                                      | Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`. |
| [`differential_abundance`](#scvi.external.ContrastiveVI.differential_abundance "scvi.external.ContrastiveVI.differential_abundance")(\*args, \*\*kwargs)                                 | Not implemented for this model class.                                                                                                                                                                       |
| [`differential_expression`](#scvi.external.ContrastiveVI.differential_expression "scvi.external.ContrastiveVI.differential_expression")(\[adata, groupby, ...\])                         | Performs differential expression analysis.                                                                                                                                                                  |
| [`get_anndata_manager`](#scvi.external.ContrastiveVI.get_anndata_manager "scvi.external.ContrastiveVI.get_anndata_manager")(adata\[, required\])                                         | Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.         |
| [`get_from_registry`](#scvi.external.ContrastiveVI.get_from_registry "scvi.external.ContrastiveVI.get_from_registry")(adata, registry_key)                                               | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                 |
| [`get_latent_library_size`](#scvi.external.ContrastiveVI.get_latent_library_size "scvi.external.ContrastiveVI.get_latent_library_size")(\[adata, indices, ...\])                         | Returns the latent library size for each cell.                                                                                                                                                              |
| [`get_latent_representation`](#scvi.external.ContrastiveVI.get_latent_representation "scvi.external.ContrastiveVI.get_latent_representation")(\[adata, indices, ...\])                   | Returns the background or salient latent representation for each cell.                                                                                                                                      |
| [`get_normalized_expression`](#scvi.external.ContrastiveVI.get_normalized_expression "scvi.external.ContrastiveVI.get_normalized_expression")(\[adata, indices, ...\])                   | Returns the normalized (decoded) gene expression.                                                                                                                                                           |
| [`get_salient_normalized_expression`](#scvi.external.ContrastiveVI.get_salient_normalized_expression "scvi.external.ContrastiveVI.get_salient_normalized_expression")(\[adata, ...\])    | Returns the normalized (decoded) gene expression.                                                                                                                                                           |
| [`get_setup_arg`](#scvi.external.ContrastiveVI.get_setup_arg "scvi.external.ContrastiveVI.get_setup_arg")(setup_arg)                                                                     | Returns the string provided to setup of a specific setup_arg.                                                                                                                                               |
| [`get_specific_normalized_expression`](#scvi.external.ContrastiveVI.get_specific_normalized_expression "scvi.external.ContrastiveVI.get_specific_normalized_expression")(\[adata, ...\]) | Returns the normalized (decoded) gene expression.                                                                                                                                                           |
| [`get_state_registry`](#scvi.external.ContrastiveVI.get_state_registry "scvi.external.ContrastiveVI.get_state_registry")(registry_key)                                                   | Returns the state registry for the AnnDataField registered with this instance.                                                                                                                              |
| [`get_var_names`](#scvi.external.ContrastiveVI.get_var_names "scvi.external.ContrastiveVI.get_var_names")(\[legacy_mudata_format\])                                                      | Variable names of input data.                                                                                                                                                                               |
| [`load`](#scvi.external.ContrastiveVI.load "scvi.external.ContrastiveVI.load")(dir_path\[, adata, accelerator, device, ...\])                                                            | Instantiate a model from the saved output.                                                                                                                                                                  |
| [`load_registry`](#scvi.external.ContrastiveVI.load_registry "scvi.external.ContrastiveVI.load_registry")(dir_path\[, prefix\])                                                          | Return the full registry saved with the model.                                                                                                                                                              |
| [`register_manager`](#scvi.external.ContrastiveVI.register_manager "scvi.external.ContrastiveVI.register_manager")(adata_manager)                                                        | Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.      |
| [`save`](#scvi.external.ContrastiveVI.save "scvi.external.ContrastiveVI.save")(dir_path\[, prefix, overwrite, ...\])                                                                     | Save the state of the model.                                                                                                                                                                                |
| [`setup_annbatch`](#scvi.external.ContrastiveVI.setup_annbatch "scvi.external.ContrastiveVI.setup_annbatch")(\[collection_path, paths, ...\])                                            | Set up a model from on-disk AnnData files via the annbatch streaming loader.                                                                                                                                |
| [`setup_anndata`](#scvi.external.ContrastiveVI.setup_anndata "scvi.external.ContrastiveVI.setup_anndata")(adata\[, layer, batch_key, ...\])                                              | Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.                                                 |
| [`to_device`](#scvi.external.ContrastiveVI.to_device "scvi.external.ContrastiveVI.to_device")(device)                                                                                    | Move the model to the device.                                                                                                                                                                               |
| [`train`](#scvi.external.ContrastiveVI.train "scvi.external.ContrastiveVI.train")(background_indices, target_indices\[, ...\])                                                           | Train the model.                                                                                                                                                                                            |
| [`transfer_fields`](#scvi.external.ContrastiveVI.transfer_fields "scvi.external.ContrastiveVI.transfer_fields")(adata, \*\*kwargs)                                                       | Transfer fields from a model to an AnnData object.                                                                                                                                                          |
| [`update_setup_method_args`](#scvi.external.ContrastiveVI.update_setup_method_args "scvi.external.ContrastiveVI.update_setup_method_args")(setup_method_args)                            | Update setup method args.                                                                                                                                                                                   |
| [`view_anndata_setup`](#scvi.external.ContrastiveVI.view_anndata_setup "scvi.external.ContrastiveVI.view_anndata_setup")(\[adata, ...\])                                                 | Print summary of the setup for the initial AnnData or a given AnnData object.                                                                                                                               |
| [`view_registry`](#scvi.external.ContrastiveVI.view_registry "scvi.external.ContrastiveVI.view_registry")(\[hide_state_registries\])                                                     | Prints summary of the registry.                                                                                                                                                                             |
| [`view_setup_args`](#scvi.external.ContrastiveVI.view_setup_args "scvi.external.ContrastiveVI.view_setup_args")(dir_path\[, prefix\])                                                    | Print args used to setup a saved model.                                                                                                                                                                     |
| [`view_setup_method_args`](#scvi.external.ContrastiveVI.view_setup_method_args "scvi.external.ContrastiveVI.view_setup_method_args")()                                                   | Prints setup kwargs used to produce a given registry.                                                                                                                                                       |

## Attributes

ContrastiveVI.adata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L184-L187)
Data attached to model instance.

<!-- -->

ContrastiveVI.adata_manager[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L213-L216)
Manager instance associated with self.adata.

<!-- -->

ContrastiveVI.device[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L243-L246)
The current device that the module’s params are on.

<!-- -->

ContrastiveVI.get_normalized_function_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1149-L1152)
What the get normalized functions name is

<!-- -->

ContrastiveVI.history[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L717-L720)
Returns computed metrics during training.

<!-- -->

ContrastiveVI.is_trained[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L681-L684)
Whether the model has been trained.

<!-- -->

ContrastiveVI.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L189-L192)
Data attached to model instance.

<!-- -->

ContrastiveVI.run_id[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L731-L734)
Returns the run id of the model. Used in MLFlow

<!-- -->

ContrastiveVI.run_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L722-L725)
Returns the run name of the model. Used in MLFlow

<!-- -->

ContrastiveVI.summary_string[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1140-L1147)
Summary string of the model.

<!-- -->

ContrastiveVI.test_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L686-L689)
Observations that are in test set.

<!-- -->

ContrastiveVI.train_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L691-L694)
Observations that are in train set.

<!-- -->

ContrastiveVI.validation_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L696-L699)
Observations that are in validation set.

## Methods

classmethod ContrastiveVI.convert_legacy_save(*dir_path*, *output_dir_path*, *overwrite=False*, *prefix=None*, *\*\*save_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1081-L1138)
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

ContrastiveVI.data_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L329-L344)
Returns the object in AnnData associated with the key in the data registry.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
key of an object to get from `self.data_registry`

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
The requested data.

<!-- -->

ContrastiveVI.deregister_manager(*adata=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L346-L376)
Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`.

If `adata` is `None`, deregisters all [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

<!-- -->

ContrastiveVI.differential_abundance(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1748-L1759)
Not implemented for this model class.

Available in models that inherit from [`VAEMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin "scvi.model.base.VAEMixin").

Raises:
[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError "(in Python v3.15)") –

<!-- -->

ContrastiveVI.differential_expression(*adata=None*, *groupby=None*, *group1=None*, *group2=None*, *idx1=None*, *idx2=None*, *mode='change'*, *delta=0.25*, *batch_size=None*, *all_stats=True*, *batch_correction=False*, *batchid1=None*, *batchid2=None*, *fdr_target=0.05*, *silent=False*, *target_idx=None*, *n_samples=1*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L656-L796)
Performs differential expression analysis.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The key of the observations grouping to consider.

**group1** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of groups, e.g. \[“g1”, “g2”, “g3”\], to which comparison shall be restricted, or all groups in `groupby` (default).

**group2** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If `None`, compare each group in `group1` to the union of the rest of the groups in `groupby`. If a group identifier, compare with respect to this group.

**idx1** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`idx1` and `idx2` can be used as an alternative to the AnnData keys. Custom identifier for `group1` that can be of three sorts: (1) a boolean mask, (2) indices, or (3) a string. If it is a string, then it will query indices that verifies conditions on adata.obs, as described in `pandas.DataFrame.query()`. If `idx1` is not `None`, this option overrides `group1` and `group2`.

**idx2** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Custom identifier for `group2` that has the same properties as `idx1`. By default, includes all cells not specified in `idx1`.

**mode** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'change'`)
Method for differential expression. See <https://docs.scvi-tools.org/en/0.14.1/user_guide/background/differential_expression.html> for more details.

**delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.25`)
Specific case of region inducing differential expression. In this case, we suppose that R\[-delta, delta\] does not induce differential expression (change model default case).

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mini-batch size for data loading into model. Defaults to scvi.settings.batch_size.

**all_stats** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Concatenate count statistics (e.g., mean expression group 1) to DE results.

**batch_correction** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to correct for batch effects in DE inference.

**batchid1** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of categories from `batch_key` registered in `setup_anndata`, e.g. \[“batch1”, “batch2”, “batch3”\], for `group1`. Only used if `batch_correction` is `True`, and by default all categories are used.

**batchid2** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Same as `batchid1` for `group2`. `batchid2` must either have null intersection with `batchid1`, or be exactly equal to `batchid1`. When the two sets are exactly equal, cells are compared by decoding on the same batch. When sets have null intersection, cells from `group1` and `group2` are decoded on each group in `group1` and `group2`, respectively.

**fdr_target** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Tag features as DE based on posterior expected false discovery rate.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, disables the progress bar. Default: `False`.

**target_idx** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If not `None`, a boolean or integer identifier should be used for cells in the contrastive target group. Normalized expression values derived from both salient and background latent embeddings are used when {group1, group2} is a subset of the target group, otherwise background normalized expression values are used.

**kwargs**
Keyword args for [`get_bayes_factors()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.DifferentialComputation.html#scvi.model.base.DifferentialComputation.get_bayes_factors "scvi.model.base.DifferentialComputation.get_bayes_factors").

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
Differential expression DataFrame.

<!-- -->

ContrastiveVI.get_anndata_manager(*adata*, *required=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L422-L471)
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

ContrastiveVI.get_from_registry(*adata*, *registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L473-L500)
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

ContrastiveVI.get_latent_library_size(*adata=None*, *indices=None*, *give_mean=True*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L812-L860)
Returns the latent library size for each cell.

This is denoted as \\\ell_n\\ in the scVI paper.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Return the mean or a sample from the posterior distribution.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

ContrastiveVI.get_latent_representation(*adata=None*, *indices=None*, *give_mean=True*, *batch_size=None*, *representation_kind='salient'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L259-L321)
Returns the background or salient latent representation for each cell.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Give mean of distribution or sample from it.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mini-batch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**representation_kind** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'salient'`)
Either “background” or “salient” for the corresponding representation kind.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
A numpy array with shape `(n_cells, n_latent)`.

<!-- -->

ContrastiveVI.get_normalized_expression(*adata=None*, *indices=None*, *transform_batch=None*, *gene_list=None*, *library_size=1.0*, *n_samples=1*, *n_samples_overall=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*, *silent=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L323-L479)
Returns the normalized (decoded) gene expression.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**transform_batch** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used.

**gene_list** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

**library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `1.0`)
Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to `"latent"`, use the latent library size.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The number of random samples in `adata` to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mini-batch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a `numpy.ndarray` instead of a `pandas.DataFrame`. DataFrame includes gene names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, disables the progress bar. Default: False.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\]

Returns:
A dictionary with keys “background” and “salient”, with value as follows. If `n_samples` \> 1 and `return_mean` is `False`, then the shape is `(samples, cells, genes)`. Otherwise, shape is `(cells, genes)`. In this case, return type is `pandas.DataFrame` unless `return_numpy` is `True`.

<!-- -->

ContrastiveVI.get_salient_normalized_expression(*adata=None*, *indices=None*, *transform_batch=None*, *gene_list=None*, *library_size=1.0*, *n_samples=1*, *n_samples_overall=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L481-L549)
Returns the normalized (decoded) gene expression.

Gene expressions are decoded from both the background and salient latent space.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**transform_batch** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used.

**gene_list** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

**library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `1.0`)
Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to `"latent"`, use the latent library size.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The number of random samples in `adata` to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mini-batch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a `numpy.ndarray` instead of a `pandas.DataFrame`. DataFrame includes gene names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
If `n_samples` \> 1 and `return_mean` is `False`, then the shape is `(samples, cells, genes)`. Otherwise, shape is `(cells, genes)`. In this case, return type is `pandas.DataFrame` unless `return_numpy` is `True`.

<!-- -->

ContrastiveVI.get_setup_arg(*setup_arg*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1640-L1642)
Returns the string provided to setup of a specific setup_arg.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

ContrastiveVI.get_specific_normalized_expression(*adata=None*, *indices=None*, *transform_batch=None*, *gene_list=None*, *library_size=1*, *n_samples=1*, *n_samples_overall=None*, *batch_size=None*, *return_mean=True*, *return_numpy=None*, *expression_type=None*, *indices_to_return_salient=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L551-L654)
Returns the normalized (decoded) gene expression.

Gene expressions are decoded from either the background or salient latent space. One of `expression_type` or `indices_to_return_salient` should have an input argument.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**transform_batch** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used.

**gene_list** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of genes. This can save memory when working with large datasets and few genes are of interest.

**library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `1`)
Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to `"latent"`, use the latent library size.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The number of random samples in `adata` to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mini-batch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a `numpy.ndarray` instead of a `pandas.DataFrame`. DataFrame includes gene names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**expression_type** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
One of {“salient”, “background”} to specify the type of normalized expression to return.

**indices_to_return_salient** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If `indices` is a subset of `indices_to_return_salient`, normalized expressions derived from background and salient latent embeddings are returned. If `indices` is not `None` and is not a subset of `indices_to_return_salient`, normalized expressions derived only from background latent embeddings are returned.

Returns:
If `n_samples` \> 1 and `return_mean` is `False`, then the shape is `(samples, cells, genes)`. Otherwise, shape is `(cells, genes)`. In this case, return type is `pandas.DataFrame` unless `return_numpy` is `True`.

<!-- -->

ContrastiveVI.get_state_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1636-L1638)
Returns the state registry for the AnnDataField registered with this instance.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

ContrastiveVI.get_var_names(*legacy_mudata_format=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L194-L201)
Variable names of input data.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

classmethod ContrastiveVI.load(*dir_path*, *adata=None*, *accelerator='auto'*, *device='auto'*, *prefix=None*, *backup_url=None*, *datamodule=None*, *allowed_classes_names_list=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L913-L1079)
Instantiate a model from the saved output.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to saved outputs.

**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the saved `scvi` setup dictionary. If None, will check for and load anndata saved with the model. If False, will load the model without AnnData.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**device** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

**backup_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
URL to retrieve saved outputs from if not present on disk.

**datamodule** [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

**allowed_classes_names_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
list of allowed classes names to be loaded (besides the original class name)

Returns:
Model with loaded state dictionaries.

Examples

    >>> model = ModelClass.load(save_path, adata)
    >>> model.get_....

<!-- -->

static ContrastiveVI.load_registry(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1542-L1566)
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

classmethod ContrastiveVI.register_manager(*adata_manager*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L298-L314)
Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.

Stores the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") reference in a class-specific manager store. Intended for use in the `setup_anndata()` class method followed up by retrieval of the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") via the `_get_most_recent_anndata_manager()` method in the model init method.

Notes

Subsequent calls to this method with an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance referring to the same underlying AnnData object will overwrite the reference to previous [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager").

<!-- -->

ContrastiveVI.save(*dir_path*, *prefix=None*, *overwrite=False*, *save_anndata=False*, *save_kwargs=None*, *legacy_mudata_format=False*, *datamodule=None*, *\*\*anndata_write_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L792-L911)
Save the state of the model.

Neither the trainer optimizer state nor the trainer history are saved. Model files are not expected to be reproducibly saved and loaded across versions until we reach version 1.0.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to a directory.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix to prepend to saved file names.

**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Overwrite existing data or not. If `False` and directory already exists at `dir_path`, an error will be raised.

**save_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, also saves the anndata

**save_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`save()`](https://docs.pytorch.org/docs/master/generated/torch.save.html#torch.save "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**legacy_mudata_format** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, saves the model `var_names` in the legacy format if the model was trained with a [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") object. The legacy format is a flat array with variable names across all modalities concatenated, while the new format is a dictionary with keys corresponding to the modality names and values corresponding to the variable names for each modality.

**datamodule** [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

**anndata_write_kwargs**
Kwargs for [`write()`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write.html#anndata.AnnData.write "(in anndata v0.14.0)")

<!-- -->

classmethod ContrastiveVI.setup_annbatch(*collection_path=None*, *paths=None*, *batch_key=None*, *labels_key=None*, *sample_key=None*, *unlabeled_category='Unknown'*, *layer=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *rebuild=True*, *batch_size=4096*, *chunk_size=256*, *preload_nchunks=32*, *preload_to_gpu=True*, *dataset_size='20GB'*, *shuffle=False*, *var_subset=None*, *merge=None*, *adatas=None*, *use_class_sampler=False*, *class_sampler_key=None*, *class_weights=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1179-L1526)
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

classmethod ContrastiveVI.setup_anndata(*adata*, *layer=None*, *batch_key=None*, *labels_key=None*, *size_factor_key=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L221-L257)
Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object. Rows represent cells, columns represent features.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
if not `None`, uses this as the key in `adata.layers` for raw count data.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for batch information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_batch']`. If `None`, assigns the same batch to all the data.

**labels_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for label information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_labels']`. If `None`, assigns the same label to all the data.

**size_factor_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for size factor information. Instead of using library size as a size factor, the provided size factor column will be used as offset in the mean of the likelihood. Assumed to be on linear scale.

**categorical_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
keys in `adata.obs` that correspond to categorical data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do \_not\_ want to correct for.

**continuous_covariate_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
keys in `adata.obs` that correspond to continuous data. These covariates can be added in addition to the batch covariate and are also treated as nuisance factors (i.e., the model tries to minimize their effects on the latent space). Thus, these should not be used for biologically-relevant factors that you do \_not\_ want to correct for.

<!-- -->

ContrastiveVI.to_device(*device*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L218-L241)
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

ContrastiveVI.train(*background_indices*, *target_indices*, *max_epochs=None*, *accelerator='auto'*, *devices='auto'*, *train_size=None*, *validation_size=None*, *shuffle_set_split=True*, *load_sparse_tensor=False*, *batch_size=128*, *early_stopping=False*, *datasplitter_kwargs=None*, *plan_kwargs=None*, *\*\*trainer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_model.py#L132-L219)
Train the model.

Parameters:
**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of passes through the dataset. If `None`, defaults to `np.min([round((20000 / n_cells) * 400), 400])`

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**devices** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The devices to use. Can be set to a non-negative index (`int` or `str`), a sequence of device indices (`list` or comma-separated `str`), the value `-1` to indicate all available devices, or `"auto"` for automatic selection based on the chosen `accelerator`. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `devices` will be set to the first available device.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Size of training set in the range \[0.0, 1.0\].

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Size of the test set. If `None`, defaults to 1 - `train_size`. If `train_size + validation_size < 1`, the remaining cells belong to a test set.

**shuffle_set_split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to shuffle indices before splitting. If `False`, the val, train, and test set are split in the sequential order of the data according to `validation_size` and `train_size` percentages.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads data with sparse CSR or CSC layout as a [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size to use during training.

**early_stopping** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Perform early stopping. Additional arguments can be passed in `**kwargs`. See [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer") for further options.

**datasplitter_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`ContrastiveDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveDataSplitter.html#scvi.external.contrastivevi.ContrastiveDataSplitter "scvi.external.contrastivevi.ContrastiveDataSplitter").

**plan_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan"). Keyword arguments passed to `train()` will overwrite values present in `plan_kwargs`, when appropriate.

**\*\*trainer_kwargs**
Other keyword args for [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer").

<!-- -->

ContrastiveVI.transfer_fields(*adata*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L605-L610)
Transfer fields from a model to an AnnData object.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

<!-- -->

ContrastiveVI.update_setup_method_args(*setup_method_args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1723-L1733)
Update setup method args.

Parameters:
**setup_method_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

<!-- -->

ContrastiveVI.view_anndata_setup(*adata=None*, *hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1568-L1590)
Print summary of the setup for the initial AnnData or a given AnnData object.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object setup with `setup_anndata` or [`transfer_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.transfer_fields "scvi.data.AnnDataManager.transfer_fields").

**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

ContrastiveVI.view_registry(*hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1607-L1634)
Prints summary of the registry.

Parameters:
**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

static ContrastiveVI.view_setup_args(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1528-L1540)
Print args used to setup a saved model.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to saved outputs.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

ContrastiveVI.view_setup_method_args()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1592-L1605)
Prints setup kwargs used to produce a given registry.

Parameters:
**registry**
Registry produced by an AnnDataManager.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
