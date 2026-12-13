# scvi.external.MRVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html

# scvi.external.MRVI

class scvi.external.MRVI(*adata=None*, *registry=None*, *\*\*model_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L77-L2083)
Multi-resolution Variational Inference (MrVI) \[[Boyeau *et al.*, 2025](https://docs.scvi-tools.org/en/stable/references.html#id15 "Pierre Boyeau, Justin Hong, Adam Gayoso, Martin Kim, Jose L. McFaline-Figueroa, Michael I. Jordan, Elham Azizi, Can Ergen, and Nir Yosef. Deep generative modeling of sample-level heterogeneity in single-cell genomics. Nature Methods, 22(11):2264–2274, 2025. doi:10.1038/s41592-025-02808-x.")\].

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object that has been registered via [`setup_anndata()`](#scvi.external.MRVI.setup_anndata "scvi.external.MRVI.setup_anndata").

**n_latent**
Dimensionality of the latent space for `z`.

**n_latent_u**
Dimensionality of the latent space for `u`.

**encoder_n_hidden**
Number of nodes per hidden layer in the encoder.

**encoder_n_layers**
Number of hidden layers in the encoder.

**z_u_prior**
Whether to use a prior for `z_u`.

**z_u_prior_scale**
Scale of the prior for the difference between `z` and `u`.

**u_prior_scale**
Scale of the prior for `u`.

**u_prior_mixture**
Whether to use a mixture model for the `u` prior.

**u_prior_mixture_k**
Number of components in the mixture model for the `u` prior.

**learn_z_u_prior_scale**
Whether to learn the scale of the `z` and `u` difference prior during training.

**laplace_scale**
Scale parameter for the Laplace distribution in the decoder.

**scale_observations**
Whether to scale loss by the number of observations per sample.

**px_kwargs**
Keyword args for `DecoderZXAttention`.

**qz_kwargs**
Keyword args for `EncoderUZ`.

**qu_kwargs**
Keyword args for `EncoderXU`.

Notes

This implementation of MRVI is in PyTorch. This will become the default version in v1.4.3 for MRVI. The JAX version is deprecated starting v1.5.

See further usage examples in the following tutorial:

1.  [MrVI Quick Start Tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/MrVI_tutorial.html)

See the user guide for this model:

1.  [MrVI](https://docs.scvi-tools.org/en/stable/user_guide/models/mrvi.html)

See also

[`MRVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.mrvi.MRVAE.html#scvi.external.mrvi.MRVAE "scvi.external.mrvi.MRVAE")

## Attributes table

|                                                                                                                                      |                                                                      |
|--------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| [`adata`](#scvi.external.MRVI.adata "scvi.external.MRVI.adata")                                                                      | Data attached to model instance.                                     |
| [`adata_manager`](#scvi.external.MRVI.adata_manager "scvi.external.MRVI.adata_manager")                                              | Manager instance associated with self.adata.                         |
| [`device`](#scvi.external.MRVI.device "scvi.external.MRVI.device")                                                                   | The current device that the module's params are on.                  |
| [`get_normalized_function_name`](#scvi.external.MRVI.get_normalized_function_name "scvi.external.MRVI.get_normalized_function_name") | What the get normalized functions name is                            |
| [`history`](#scvi.external.MRVI.history "scvi.external.MRVI.history")                                                                | Returns computed metrics during training.                            |
| [`is_trained`](#scvi.external.MRVI.is_trained "scvi.external.MRVI.is_trained")                                                       | Whether the model has been trained.                                  |
| [`minified_data_type`](#scvi.external.MRVI.minified_data_type "scvi.external.MRVI.minified_data_type")                               | The type of minified data associated with this model, if applicable. |
| [`registry`](#scvi.external.MRVI.registry "scvi.external.MRVI.registry")                                                             | Data attached to model instance.                                     |
| [`run_id`](#scvi.external.MRVI.run_id "scvi.external.MRVI.run_id")                                                                   | Returns the run id of the model.                                     |
| [`run_name`](#scvi.external.MRVI.run_name "scvi.external.MRVI.run_name")                                                             | Returns the run name of the model.                                   |
| [`summary_string`](#scvi.external.MRVI.summary_string "scvi.external.MRVI.summary_string")                                           | Summary string of the model.                                         |
| [`test_indices`](#scvi.external.MRVI.test_indices "scvi.external.MRVI.test_indices")                                                 | Observations that are in test set.                                   |
| [`train_indices`](#scvi.external.MRVI.train_indices "scvi.external.MRVI.train_indices")                                              | Observations that are in train set.                                  |
| [`validation_indices`](#scvi.external.MRVI.validation_indices "scvi.external.MRVI.validation_indices")                               | Observations that are in validation set.                             |

## Methods table

|                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`compute_local_statistics`](#scvi.external.MRVI.compute_local_statistics "scvi.external.MRVI.compute_local_statistics")(reductions\[, ...\])                 | Compute local statistics from counterfactual sample representations.                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| [`convert_legacy_save`](#scvi.external.MRVI.convert_legacy_save "scvi.external.MRVI.convert_legacy_save")(dir_path, output_dir_path)                          | Converts a legacy saved model (\<v0.15.0) to the updated save format.                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| [`data_registry`](#scvi.external.MRVI.data_registry "scvi.external.MRVI.data_registry")(registry_key)                                                         | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [`deregister_manager`](#scvi.external.MRVI.deregister_manager "scvi.external.MRVI.deregister_manager")(\[adata\])                                             | Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`.                                                                                                                                                                                                                                                                                                                                     |
| [`differential_abundance`](#scvi.external.MRVI.differential_abundance "scvi.external.MRVI.differential_abundance")(\[adata, ...\])                            | Compute the differential abundance between samples.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`differential_expression`](#scvi.external.MRVI.differential_expression "scvi.external.MRVI.differential_expression")(\[adata, ...\])                         | Compute cell-specific multivariate differential expression.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [`get_aggregated_posterior`](#scvi.external.MRVI.get_aggregated_posterior "scvi.external.MRVI.get_aggregated_posterior")(\[adata, sample, ...\])              | Computes the aggregated posterior over the `u` latent representations.                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [`get_anndata_manager`](#scvi.external.MRVI.get_anndata_manager "scvi.external.MRVI.get_anndata_manager")(adata\[, required\])                                | Retrieves the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") for a given AnnData object.                                                                                                                                                                                                                                                                                                                                             |
| [`get_batch_representation`](#scvi.external.MRVI.get_batch_representation "scvi.external.MRVI.get_batch_representation")(\[adata, indices, ...\])             | Get the batch representation for a given set of indices.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| [`get_elbo`](#scvi.external.MRVI.get_elbo "scvi.external.MRVI.get_elbo")(\[adata, indices, batch_size, ...\])                                                 | Compute the evidence lower bound (ELBO) on the data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| [`get_feature_correlation_matrix`](#scvi.external.MRVI.get_feature_correlation_matrix "scvi.external.MRVI.get_feature_correlation_matrix")(\[adata, ...\])    | Generate gene-gene correlation matrix using scvi uncertainty and expression.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| [`get_from_registry`](#scvi.external.MRVI.get_from_registry "scvi.external.MRVI.get_from_registry")(adata, registry_key)                                      | Returns the object in AnnData associated with the key in the data registry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [`get_importance_weights`](#scvi.external.MRVI.get_importance_weights "scvi.external.MRVI.get_importance_weights")(adata, indices, qz, ...)                   | Computes importance weights for the given samples.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| [`get_latent_library_size`](#scvi.external.MRVI.get_latent_library_size "scvi.external.MRVI.get_latent_library_size")(\[adata, indices, ...\])                | Returns the latent library size for each cell.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [`get_latent_representation`](#scvi.external.MRVI.get_latent_representation "scvi.external.MRVI.get_latent_representation")(\[adata, indices, ...\])          | Compute the latent representation of the data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [`get_likelihood_parameters`](#scvi.external.MRVI.get_likelihood_parameters "scvi.external.MRVI.get_likelihood_parameters")(\[adata, indices, ...\])          | Estimates for the parameters of the likelihood \\p(x \mid z)\\.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [`get_local_sample_distances`](#scvi.external.MRVI.get_local_sample_distances "scvi.external.MRVI.get_local_sample_distances")(\[adata, ...\])                | Compute local sample distances.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [`get_local_sample_representation`](#scvi.external.MRVI.get_local_sample_representation "scvi.external.MRVI.get_local_sample_representation")(\[adata, ...\]) | Compute the local sample representation of the cells in the `adata` object.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| [`get_marginal_ll`](#scvi.external.MRVI.get_marginal_ll "scvi.external.MRVI.get_marginal_ll")(\[adata, indices, ...\])                                        | Compute the marginal log-likehood of the data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [`get_normalized_expression`](#scvi.external.MRVI.get_normalized_expression "scvi.external.MRVI.get_normalized_expression")(\[adata, indices, ...\])          | Returns the normalized (decoded) gene expression.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| [`get_outlier_cell_sample_pairs`](#scvi.external.MRVI.get_outlier_cell_sample_pairs "scvi.external.MRVI.get_outlier_cell_sample_pairs")(\[adata, ...\])       | Compute admissibility scores for cell-sample pairs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`get_reconstruction_error`](#scvi.external.MRVI.get_reconstruction_error "scvi.external.MRVI.get_reconstruction_error")(\[adata, indices, ...\])             | Compute the reconstruction error on the data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`get_setup_arg`](#scvi.external.MRVI.get_setup_arg "scvi.external.MRVI.get_setup_arg")(setup_arg)                                                            | Returns the string provided to setup of a specific setup_arg.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`get_state_registry`](#scvi.external.MRVI.get_state_registry "scvi.external.MRVI.get_state_registry")(registry_key)                                          | Returns the state registry for the AnnDataField registered with this instance.                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [`get_var_names`](#scvi.external.MRVI.get_var_names "scvi.external.MRVI.get_var_names")(\[legacy_mudata_format\])                                             | Variable names of input data.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`load`](#scvi.external.MRVI.load "scvi.external.MRVI.load")(dir_path\[, adata, accelerator, device, ...\])                                                   | Instantiate a model from the saved output.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| [`load_query_data`](#scvi.external.MRVI.load_query_data "scvi.external.MRVI.load_query_data")(\[adata, reference_model, ...\])                                | Online update of a reference model with scArches algorithm \[[Lotfollahi *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id28 "Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. Nature Biotechnology, 40(1):121–130, August 2021. doi:10.1038/s41587-021-01001-7.")\]. |
| [`load_registry`](#scvi.external.MRVI.load_registry "scvi.external.MRVI.load_registry")(dir_path\[, prefix\])                                                 | Return the full registry saved with the model.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| [`minify_adata`](#scvi.external.MRVI.minify_adata "scvi.external.MRVI.minify_adata")(\[minified_data_type, ...\])                                             | Minify the model's [`adata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.adata "scvi.model.base.BaseModelClass.adata").                                                                                                                                                                                                                                                                                                                                              |
| [`posterior_predictive_sample`](#scvi.external.MRVI.posterior_predictive_sample "scvi.external.MRVI.posterior_predictive_sample")(\[adata, ...\])             | Generate predictive samples from the posterior predictive distribution.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [`prepare_query_anndata`](#scvi.external.MRVI.prepare_query_anndata "scvi.external.MRVI.prepare_query_anndata")(adata, reference_model)                       | Prepare data for query integration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`prepare_query_mudata`](#scvi.external.MRVI.prepare_query_mudata "scvi.external.MRVI.prepare_query_mudata")(mdata, reference_model)                          | Prepare multimodal dataset for query integration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| [`register_manager`](#scvi.external.MRVI.register_manager "scvi.external.MRVI.register_manager")(adata_manager)                                               | Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.                                                                                                                                                                                                                                                                                                                                          |
| [`save`](#scvi.external.MRVI.save "scvi.external.MRVI.save")(dir_path\[, prefix, overwrite, ...\])                                                            | Save the state of the model.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| [`setup_annbatch`](#scvi.external.MRVI.setup_annbatch "scvi.external.MRVI.setup_annbatch")(\[collection_path, paths, ...\])                                   | Set up a model from on-disk AnnData files via the annbatch streaming loader.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| [`setup_anndata`](#scvi.external.MRVI.setup_anndata "scvi.external.MRVI.setup_anndata")(adata\[, layer, sample_key, ...\])                                    | Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.                                                                                                                                                                                                                                                                                                                                                                                     |
| [`to_device`](#scvi.external.MRVI.to_device "scvi.external.MRVI.to_device")(device)                                                                           | Move the model to the device.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`train`](#scvi.external.MRVI.train "scvi.external.MRVI.train")(\[max_epochs, accelerator, devices, ...\])                                                    | Train the model.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| [`transfer_fields`](#scvi.external.MRVI.transfer_fields "scvi.external.MRVI.transfer_fields")(adata, \*\*kwargs)                                              | Transfer fields from a model to an AnnData object.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| [`update_sample_info`](#scvi.external.MRVI.update_sample_info "scvi.external.MRVI.update_sample_info")(\[adata, dataloader\])                                 | Initialize/update metadata in the case where additional covariates are added.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`update_setup_method_args`](#scvi.external.MRVI.update_setup_method_args "scvi.external.MRVI.update_setup_method_args")(setup_method_args)                   | Update setup method args.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| [`view_anndata_setup`](#scvi.external.MRVI.view_anndata_setup "scvi.external.MRVI.view_anndata_setup")(\[adata, ...\])                                        | Print summary of the setup for the initial AnnData or a given AnnData object.                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| [`view_registry`](#scvi.external.MRVI.view_registry "scvi.external.MRVI.view_registry")(\[hide_state_registries\])                                            | Prints summary of the registry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [`view_setup_args`](#scvi.external.MRVI.view_setup_args "scvi.external.MRVI.view_setup_args")(dir_path\[, prefix\])                                           | Print args used to setup a saved model.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| [`view_setup_method_args`](#scvi.external.MRVI.view_setup_method_args "scvi.external.MRVI.view_setup_method_args")()                                          | Prints setup kwargs used to produce a given registry.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

## Attributes

MRVI.adata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L184-L187)
Data attached to model instance.

<!-- -->

MRVI.adata_manager[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L213-L216)
Manager instance associated with self.adata.

<!-- -->

MRVI.device[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L243-L246)
The current device that the module’s params are on.

<!-- -->

MRVI.get_normalized_function_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1149-L1152)
What the get normalized functions name is

<!-- -->

MRVI.history[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L717-L720)
Returns computed metrics during training.

<!-- -->

MRVI.is_trained[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L681-L684)
Whether the model has been trained.

<!-- -->

MRVI.minified_data_type[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1765-L1775)
The type of minified data associated with this model, if applicable.

<!-- -->

MRVI.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L189-L192)
Data attached to model instance.

<!-- -->

MRVI.run_id[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L731-L734)
Returns the run id of the model. Used in MLFlow

<!-- -->

MRVI.run_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L722-L725)
Returns the run name of the model. Used in MLFlow

<!-- -->

MRVI.summary_string[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1884-L1891)
Summary string of the model.

<!-- -->

MRVI.test_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L686-L689)
Observations that are in test set.

<!-- -->

MRVI.train_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L691-L694)
Observations that are in train set.

<!-- -->

MRVI.validation_indices[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L696-L699)
Observations that are in validation set.

## Methods

MRVI.compute_local_statistics(*reductions*, *adata=None*, *indices=None*, *batch_size=None*, *use_vmap='auto'*, *norm='l2'*, *mc_samples=10*, *dataloader=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L425-L665)
Compute local statistics from counterfactual sample representations.

Local statistics are reductions over either the local counterfactual latent representations or the resulting local sample distance matrices. For a large number of cells and/or samples, this method can avoid scalability issues by grouping over cell-level covariates.

Parameters:
**reductions** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`MRVIReduction`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.mrvi._types.MRVIReduction.html#scvi.external.mrvi._types.MRVIReduction "scvi.external.mrvi._types.MRVIReduction")\]
List of reductions to compute over local counterfactual sample representations.

**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use.

**indices** [`ArrayLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.ArrayLike "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch size to use for computing the local statistics.

**use_vmap** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\] (default: `'auto'`)
Whether to use vmap to compute the local statistics. If “auto”, vmap will be used if the number of samples is less than 500.

**norm** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'l2'`)
Norm to use for computing the distances.

**mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of Monte Carlo samples to use for computing the local statistics. Only applies if using sampled representations.

Return type:
[`Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset "(in xarray v2026.12.0)")

<!-- -->

classmethod MRVI.convert_legacy_save(*dir_path*, *output_dir_path*, *overwrite=False*, *prefix=None*, *\*\*save_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1081-L1138)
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

MRVI.data_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L329-L344)
Returns the object in AnnData associated with the key in the data registry.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
key of an object to get from `self.data_registry`

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
The requested data.

<!-- -->

MRVI.deregister_manager(*adata=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L346-L376)
Deregisters the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance associated with `adata`.

If `adata` is `None`, deregisters all [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instances in both the class and instance-specific manager stores, except for the one associated with this model instance.

<!-- -->

MRVI.differential_abundance(*adata=None*, *sample_cov_keys=None*, *sample_subset=None*, *compute_log_enrichment=False*, *omit_original_sample=True*, *batch_size=128*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L973-L1157)
Compute the differential abundance between samples.

Computes the logarithm of the ratio of the probabilities of each sample conditioned on the estimated aggregate posterior distribution of each cell.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The data object to compute the differential abundance for. If not given, the data object stored in the model is used.

**sample_cov_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keys for covariates (batch, etc.) that should also be taken into account when computing the differential abundance. At the moment, only discrete covariates are supported.

**sample_subset** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Only computes differential abundance for these sample labels.

**compute_log_enrichment** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to compute the log enrichment scores for each covariate value.

**omit_original_sample** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If true, each cell’s sample-of-origin is discarded to compute aggregate posteriors. Only relevant if sample_cov_keys is not None.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size for computing the differential abundance.

Return type:
[`Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset "(in xarray v2026.12.0)")

Returns:
A dataset with data variables:

- `"log_probs"`: Array of shape `(n_cells, n_samples)` containing the log probabilities
  for each cell across samples.

- `"{cov_key}_log_probs"`: For each key in `sample_cov_keys`, an array of shape
  `(n_cells, _cov_values)` containing the log probabilities for each cell across covariate values.

<!-- -->

MRVI.differential_expression(*adata=None*, *sample_cov_keys=None*, *sample_subset=None*, *batch_size=128*, *use_vmap='auto'*, *normalize_design_matrix=True*, *add_batch_specific_offsets=False*, *mc_samples=50*, *store_lfc=False*, *store_lfc_metadata_subset=None*, *store_baseline=False*, *eps_lfc=0.0001*, *filter_inadmissible_samples=False*, *lambd=0.0*, *delta=0.3*, *\*\*filter_samples_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L1268-L1719)
Compute cell-specific multivariate differential expression.

For every cell, we first compute all counterfactual cell-state shifts, defined as `e_d = z_d - u`, where `z_d` is the latent representation of the cell for sample `d` and `u` is the sample-unaware latent representation. Then, we fit a linear model in each cell of the form: `e_d = X_d * beta_d + iid gaussian noise`.

Parameters:
**sample_cov_keys** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
List of sample covariates to consider for the multivariate analysis. These keys should be present in `adata.obs`.

**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use for computing the local sample representation. If `None`, the analysis is performed on all cells in the dataset.

**sample_subset** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional list of samples to consider for the multivariate analysis. If `None`, all samples are considered.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Batch size to use for computing the local sample representation.

**use_vmap** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\] (default: `'auto'`)
Whether to use vmap for computing the local sample representation.

**normalize_design_matrix** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to normalize the design matrix.

**add_batch_specific_offsets** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to offset the design matrix by adding batch-specific offsets to the design matrix. Setting this option to True is recommended when considering multi-site datasets.

**mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
How many MC samples should be taken for computing betas.

**store_lfc** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to store the log-fold changes in the module. Storing log-fold changes is memory-intensive and may require specifying a smaller set of cells to analyze, e.g., by specifying `adata`.

**store_lfc_metadata_subset** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Specifies a subset of metadata for which log-fold changes are computed. These keys must be a subset of `sample_cov_keys`. Only applies when `store_lfc=True`.

**store_baseline** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to store the expression in the module if logfoldchanges are computed.

**eps_lfc** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0001`)
Epsilon to add to the log-fold changes to avoid detecting genes with low expression.

**filter_inadmissible_samples** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to filter out-of-distribution samples prior to performing the analysis.

**lambd** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Regularization parameter for the linear model.

**delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0.3`)
LFC threshold used to compute posterior DE probabilities. If None does not compute them to save memory consumption.

**filter_samples_kwargs**
Keyword arguments to pass to [`get_outlier_cell_sample_pairs()`](#scvi.external.MRVI.get_outlier_cell_sample_pairs "scvi.external.MRVI.get_outlier_cell_sample_pairs").

Return type:
[`Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset "(in xarray v2026.12.0)")

Returns:
A dataset containing the results of the differential expression analysis:

- `"beta"`: Coefficients for each covariate across cells and latent dimensions.

- `"effect_size"`: Effect sizes for each covariate across cells.

- `"pvalue"`: P-values for each covariate across cells.

- `"padj"`: Adjusted P-values for each covariate across cells using the
  Benjamini-Hochberg procedure.

- `"lfc"`: Log fold changes for each covariate across cells and genes, if `store_lfc`
  is `True`.

- `"lfc_std"`: Standard deviation of log fold changes, if `store_lfc` is `True` and
  `delta` is not `None`.

- `"pde"`: Posterior DE probabilities, if `store_lfc` is `True` and `delta` is not
  `None`.

- `"baseline_expression"`: Baseline expression levels for each covariate across cells and
  genes, if `store_baseline` is `True`.

- `"n_samples"`: Number of admissible samples for each cell, if
  `filter_inadmissible_samples` is `True`.

<!-- -->

MRVI.get_aggregated_posterior(*adata=None*, *sample=None*, *indices=None*, *batch_size=256*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L906-L971)
Computes the aggregated posterior over the `u` latent representations.

For the specified samples, it computes the aggregated posterior over the `u` latent representations. Returns a NumPyro MixtureSameFamily distribution.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use. Defaults to the AnnData object used to initialize the model.

**sample** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name or index of the sample to filter on. If `None`, uses all cells.

**indices** [`ArrayLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.ArrayLike "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Batch size to use for computing the latent representation.

Return type:
[`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
A mixture distribution of the aggregated posterior.

<!-- -->

MRVI.get_anndata_manager(*adata*, *required=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L422-L471)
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

MRVI.get_batch_representation(*adata=None*, *indices=None*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_embedding_mixin.py#L22-L38)
Get the batch representation for a given set of indices.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

MRVI.get_elbo(*adata=None*, *indices=None*, *batch_size=None*, *dataloader=None*, *return_mean=True*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L40-L111)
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

MRVI.get_feature_correlation_matrix(*adata=None*, *indices=None*, *n_samples=10*, *batch_size=64*, *rna_size_factor=1000*, *transform_batch=None*, *correlation_type='spearman'*, *silent=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L715-L795)
Generate gene-gene correlation matrix using scvi uncertainty and expression.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of posterior samples to use for estimation.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `64`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**rna_size_factor** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)
size factor for RNA prior to sampling gamma distribution.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batches to condition on. If transform_batch is:

- None, then real observed batch is used.

- int, then batch transform_batch is used.

- list of int, then values are averaged over provided batches.

**correlation_type** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'spearman'`, `'pearson'`\] (default: `'spearman'`)
One of “pearson”, “spearman”.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, disables the progress bar. Default: False.

Return type:
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
Gene-gene correlation matrix

<!-- -->

MRVI.get_from_registry(*adata*, *registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L473-L500)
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

MRVI.get_importance_weights(*adata*, *indices*, *qz*, *px*, *zs*, *max_cells=1024*, *truncation=False*, *n_mc_samples=500*, *n_mc_samples_per_pass=250*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L54-L159)
Computes importance weights for the given samples.

This method computes importance weights for every latent code in `zs` as a way to encourage latent codes providing high likelihoods across many cells in the considered subpopulation.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Data to use for computing importance weights.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Indices of cells in adata to use.

**distributions**
Dictionary of distributions associated with `indices`.

**qz** [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Variational posterior distributions of the cells, aligned with `indices`.

**px** [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Count distributions of the cells, aligned with `indices`.

**zs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Samples associated with `indices`.

**max_cells** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1024`)
Maximum number of cells used to estimated the importance weights

**truncation** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether importance weights should be truncated. If True, the importance weights are truncated as described in \[[Ionides, 2008](https://docs.scvi-tools.org/en/stable/references.html#id23 "Edward L. Ionides. Truncated importance sampling. Journal of Computational and Graphical Statistics, 17(2):295–311, 2008.")\]. In particular, the provided value is used to threshold importance weights as a way to reduce the variance of the estimator.

**n_mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `500`)
Number of Monte Carlo samples to use for estimating the importance weights, by default 500

**n_mc_samples_per_pass** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `250`)
Number of Monte Carlo samples to use for each pass, by default 250

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
importance_weights Numpy array containing importance weights aligned with the provided `indices`.

Notes

This method assumes a normal prior on the latent space.

<!-- -->

MRVI.get_latent_library_size(*adata=None*, *indices=None*, *give_mean=True*, *batch_size=None*, *dataloader=None*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L897-L968)
Returns the latent library size for each cell.

This is denoted as \\\ell_n\\ in the scVI paper.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Return the mean or a sample from the posterior distribution.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

MRVI.get_latent_representation(*adata=None*, *indices=None*, *batch_size=None*, *use_mean=True*, *give_z=False*, *dataloader=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L356-L423)
Compute the latent representation of the data.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use. Defaults to the AnnData object used to initialize the model.

**indices** [`ArrayLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.ArrayLike "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells to use.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch size to use for computing the latent representation.

**use_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use the mean of the distribution as the latent representation.

**give_z** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to return the z latent representation or the u latent representation.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

Return type:
[`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")

Returns:
The latent representation of the data.

<!-- -->

MRVI.get_likelihood_parameters(*adata=None*, *indices=None*, *n_samples=1*, *give_mean=False*, *batch_size=None*, *dataloader=None*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L797-L895)
Estimates for the parameters of the likelihood \\p(x \mid z)\\.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**give_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `False`)
Return expected value of parameters or a samples

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

<!-- -->

MRVI.get_local_sample_distances(*adata=None*, *dataloader=None*, *batch_size=256*, *use_mean=True*, *normalize_distances=False*, *use_vmap='auto'*, *groupby=None*, *keep_cell=True*, *norm='l2'*, *mc_samples=10*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L798-L904)
Compute local sample distances.

Computes cell-specific distances between samples, of size `(n_sample, n_sample)`, stored as a Dataset, with variable name `"cell"`, of size `(n_cell, n_sample, n_sample)`. If in addition, `groupby` is provided, distances are also aggregated by group. In this case, the group-specific distances via the group name key.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use for computing the local sample representation.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Inference dataloader to materialize when the model was initialized without AnnData.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Batch size to use for computing the local sample representation.

**use_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use the mean of the latent representation as the local sample representation.

**normalize_distances** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to normalize the local sample distances. Normalizes by the standard deviation of the original intra-sample distances. Only works with `use_mean=False`.

**use_vmap** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\] (default: `'auto'`)
Whether to use vmap for computing the local sample representation. Disabling vmap can be useful if running out of memory on a GPU.

**groupby** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
List of categorical keys or single key of the anndata that is used to group the cells.

**keep_cell** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to keep the original cell sample-sample distance matrices.

**norm** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'l2'`)
Norm to use for computing the local sample distances.

**mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of Monte Carlo samples to use for computing the local sample distances. Only relevant if `use_mean=False`.

Return type:
[`Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset "(in xarray v2026.12.0)")

<!-- -->

MRVI.get_local_sample_representation(*adata=None*, *indices=None*, *batch_size=256*, *use_mean=True*, *use_vmap='auto'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L756-L796)
Compute the local sample representation of the cells in the `adata` object.

For each cell, it returns a matrix of size `(n_sample, n_features)`.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to use for computing the local sample representation.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Batch size to use for computing the local sample representation.

**use_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use the mean of the latent representation as the local sample representation.

**use_vmap** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\] (default: `'auto'`)
Whether to use vmap for computing the local sample representation. Disabling vmap can be useful if running out of memory on a GPU.

Return type:
[`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray "(in xarray v2026.12.0)")

<!-- -->

MRVI.get_marginal_ll(*adata=None*, *indices=None*, *n_mc_samples=1000*, *batch_size=None*, *return_mean=True*, *dataloader=None*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L113-L212)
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

MRVI.get_normalized_expression(*adata=None*, *indices=None*, *transform_batch=None*, *gene_list=None*, *library_size='latent'*, *n_samples=1*, *n_samples_overall=None*, *weights=None*, *batch_size=None*, *return_mean=False*, *return_numpy=None*, *silent=True*, *dataloader=None*, *data_loader_kwargs=None*, *\*\*importance_weighting_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L1872-L2083)
Returns the normalized (decoded) gene expression.

This is denoted as \\\rho_n\\ in the scVI paper.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the AnnData object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of cells in adata to use. If `None`, all cells are used.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then the real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

**gene_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return frequencies of expression for a subset of genes. This can save memory when working with large datasets, and few genes are of interest.

**library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'latent'`\] (default: `'latent'`)
Scale the expression frequencies to a common library size. This allows gene expression levels to be interpreted on a common scale of relevant magnitude. If set to `"latent"`, use the latent library size.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of posterior samples to use for estimation.

**n_samples_overall** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Number of posterior samples to use for estimation. Overrides `n_samples`.

**weights** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'uniform'`, `'importance'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Weights to use for sampling. If `None`, defaults to `"uniform"`.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size for data loading into the model. Defaults to `scvi.settings.batch_size`.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to return the mean of the samples.

**return_numpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Return a [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") instead of a [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"). DataFrame includes gene names as columns. If either `n_samples=1` or `return_mean=True`, defaults to `False`. Otherwise, it defaults to `True`.

**silent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, disables the progress bar. Default: False.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**data_loader_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for data loader, in dict form.

**importance_weighting_kwargs**
Keyword arguments passed into [`get_importance_weights()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin.get_importance_weights "scvi.model.base.RNASeqMixin.get_importance_weights").

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
If `n_samples` is provided and `return_mean` is False, this method returns a 3d tensor of shape (n_samples, n_cells, n_genes). If `n_samples` is provided and `return_mean` is True, it returns a 2d tensor of shape (n_cells, n_genes). In this case, the return type is [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") unless `return_numpy` is True. Otherwise, the method expects `n_samples_overall` to be provided and returns a 2d tensor of shape (n_samples_overall, n_genes).

<!-- -->

MRVI.get_outlier_cell_sample_pairs(*adata=None*, *subsample_size=5000*, *quantile_threshold=0.05*, *admissibility_threshold=0.0*, *batch_size=256*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L1159-L1266)
Compute admissibility scores for cell-sample pairs.

This function computes the posterior distribution for u for each cell. Then, for every cell, it computes the log-probability of the cell under the posterior of each cell each sample and takes the maximum value for a given sample as a measure of admissibility for that sample. Additionally, it computes a threshold that determines if a cell-sample pair is admissible based on the within-sample admissibility scores.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object containing the cells for which to compute the outlier cell-sample pairs.

**subsample_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5000`)
Number of cells to use from each sample to approximate the posterior. If None, uses all of the available cells.

**quantile_threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Quantile of the within-sample log probabilities to use as a baseline for admissibility.

**admissibility_threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Threshold for admissibility. Cell-sample pairs with admissibility below this threshold are considered outliers.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Size of the batch to use for computing outlier cell-sample pairs.

Return type:
[`Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset "(in xarray v2026.12.0)")

<!-- -->

MRVI.get_reconstruction_error(*adata=None*, *indices=None*, *batch_size=None*, *dataloader=None*, *return_mean=True*, *data_loader_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_vaemixin.py#L214-L287)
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

MRVI.get_setup_arg(*setup_arg*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1640-L1642)
Returns the string provided to setup of a specific setup_arg.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

MRVI.get_state_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1636-L1638)
Returns the state registry for the AnnDataField registered with this instance.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

MRVI.get_var_names(*legacy_mudata_format=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L194-L201)
Variable names of input data.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

classmethod MRVI.load(*dir_path*, *adata=None*, *accelerator='auto'*, *device='auto'*, *prefix=None*, *backup_url=None*, *datamodule=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L221-L286)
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

Returns:
Model with loaded state dictionaries.

Examples

    >>> model = ModelClass.load(save_path, adata)
    >>> model.get_....

<!-- -->

classmethod MRVI.load_query_data(*adata=None*, *reference_model=None*, *registry=None*, *inplace_subset_query_vars=False*, *accelerator='auto'*, *device='auto'*, *unfrozen=False*, *freeze_dropout=False*, *freeze_expression=True*, *freeze_decoder_first_layer=True*, *freeze_batchnorm_encoder=True*, *freeze_batchnorm_decoder=False*, *freeze_classifier=True*, *transfer_batch=True*, *datamodule=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L46-L237)
Online update of a reference model with scArches algorithm \[[Lotfollahi *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id28 "Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. Nature Biotechnology, 40(1):121–130, August 2021. doi:10.1038/s41587-021-01001-7.")\].

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") (default: `None`)
AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass") (default: `None`)
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**inplace_subset_query_vars** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to subset and rearrange query vars inplace based on vars used to train the reference model.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**device** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**unfrozen** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Override all other freeze options for a fully unfrozen model

**freeze_dropout** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to freeze dropout during training

**freeze_expression** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Freeze neurons corresponding to expression in first layer

**freeze_decoder_first_layer** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Freeze neurons corresponding to first layer in decoder

**freeze_batchnorm_encoder** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to freeze batchnorm weight and bias during training for encoder

**freeze_batchnorm_decoder** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to freeze batchnorm weight and bias during training for decoder

**freeze_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to freeze classifier completely. Only applies to `SCANVI`.

**transfer_batch** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Allow for surgery on the batch covariate. Only applies to `SYSVI`.

**datamodule** [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

<!-- -->

static MRVI.load_registry(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1542-L1566)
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

MRVI.minify_adata(*minified_data_type='latent_posterior_parameters'*, *use_latent_qzm_key='X_latent_qzm'*, *use_latent_qzv_key='X_latent_qzv'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1777-L1838)
Minify the model’s [`adata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.adata "scvi.model.base.BaseModelClass.adata").

Minifies the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object associated with the model according to the method specified by `minified_data_type` and registers the new fields with the model’s [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager"). This also sets the `minified_data_type` attribute of the underlying [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base.BaseModuleClass") instance.

Parameters:
**minified_data_type** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'latent_posterior_parameters'`\] (default: `'latent_posterior_parameters'`)
Method for minifying the data. One of the following:

- `"latent_posterior_parameters"`: Store the latent posterior mean and variance in
  [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.14.0)") using the keys `use_latent_qzm_key` and `use_latent_qzv_key`.

- `"latent_posterior_parameters_with_counts"`: Store the latent posterior mean and
  variance in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.14.0)") using the keys `use_latent_qzm_key` and `use_latent_qzv_key`, and the raw count data in [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "(in anndata v0.14.0)").

**use_latent_qzm_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X_latent_qzm'`)
Key to use for storing the latent posterior mean in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.14.0)") when `minified_data_type` is `"latent_posterior"`.

**use_latent_qzv_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X_latent_qzv'`)
Key to use for storing the latent posterior variance in [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.14.0)") when `minified_data_type` is `"latent_posterior"`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Notes

The modification is not done inplace – instead the model is assigned a new (minified) version of the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

<!-- -->

MRVI.posterior_predictive_sample(*adata=None*, *indices=None*, *transform_batch=None*, *n_samples=1*, *gene_list=None*, *batch_size=None*, *dataloader=None*, *silent=True*, *\*\*data_loader_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_rnamixin.py#L502-L612)
Generate predictive samples from the posterior predictive distribution.

The posterior predictive distribution is denoted as \\p(\hat{x} \mid x)\\, where \\x\\ is the input data and \\\hat{x}\\ is the sampled data.

We sample from this distribution by first sampling `n_samples` times from the posterior distribution \\q(z \mid x)\\ for a given observation, and then sampling from the likelihood \\p(\hat{x} \mid z)\\ for each of these.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object with an equivalent structure to the model’s dataset. If `None`, defaults to the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object used to initialize the model.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of the observations in `adata` to use. If `None`, defaults to all the observations.

**transform_batch** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch to condition on. If transform_batch is: - None, then real observed batch is used. - int, then batch transform_batch is used. - Otherwise based on string

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of Monte Carlo samples to draw from the posterior predictive distribution for each observation.

**gene_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Names of the genes to which to subset. If `None`, defaults to all genes.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Minibatch size to use for data loading and model inference. Defaults to `scvi.settings.batch_size`. Passed into `BaseModelClass._make_data_loader`.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
An iterator over minibatches of data on which to compute the metric. The minibatches should be formatted as a dictionary of [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with keys as expected by the model. If `None`, a dataloader is created from `adata`.

**\*\*data_loader_kwargs**
Keyword args for data loader.

Return type:
[`GCXS`](https://sparse.pydata.org/en/stable/api/GCXS/#sparse.GCXS "(in sparse v0.0.0)")

Returns:
Sparse multidimensional array of shape `(n_obs, n_vars)` if `n_samples == 1`, else `(n_obs, n_vars, n_samples)`.

<!-- -->

static MRVI.prepare_query_anndata(*adata*, *reference_model*, *return_reference_var_names=False*, *inplace=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L285-L322)
Prepare data for query integration.

This function will return a new AnnData object with padded zeros for missing features, as well as correctly sorted features.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**return_reference_var_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Only load and return reference var names if True.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to subset and rearrange query vars inplace or return new AnnData.

Return type:
anndata.AnnData \| [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Query adata ready to use in `load_query_data` unless `return_reference_var_names` in which case a pd.Index of reference var names is returned.

<!-- -->

static MRVI.prepare_query_mudata(*mdata*, *reference_model*, *return_reference_var_names=False*, *inplace=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L324-L393)
Prepare multimodal dataset for query integration.

This function will return a new MuData object such that the AnnData objects for individual modalities are given padded zeros for missing features, as well as correctly sorted features.

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
MuData organized in the same way as data used to train the model. It is not necessary to run setup_mudata, as MuData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**return_reference_var_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Only load and return reference var names if True.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to subset and rearrange query vars inplace or return new MuData.

Return type:
[`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index "(in pandas v3.1)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Query mudata ready to use in `load_query_data` unless `return_reference_var_names` in which case a dictionary of pd.Index of reference var names is returned.

<!-- -->

classmethod MRVI.register_manager(*adata_manager*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L298-L314)
Registers an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with this model class.

Stores the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") reference in a class-specific manager store. Intended for use in the `setup_anndata()` class method followed up by retrieval of the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") via the `_get_most_recent_anndata_manager()` method in the model init method.

Notes

Subsequent calls to this method with an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance referring to the same underlying AnnData object will overwrite the reference to previous [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager").

<!-- -->

MRVI.save(*dir_path*, *prefix=None*, *overwrite=False*, *save_anndata=False*, *save_kwargs=None*, *legacy_mudata_format=False*, *datamodule=None*, *\*\*anndata_write_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L792-L911)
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

classmethod MRVI.setup_annbatch(*collection_path=None*, *paths=None*, *batch_key=None*, *labels_key=None*, *sample_key=None*, *unlabeled_category='Unknown'*, *layer=None*, *categorical_covariate_keys=None*, *continuous_covariate_keys=None*, *rebuild=True*, *batch_size=4096*, *chunk_size=256*, *preload_nchunks=32*, *preload_to_gpu=True*, *dataset_size='20GB'*, *shuffle=False*, *var_subset=None*, *merge=None*, *adatas=None*, *use_class_sampler=False*, *class_sampler_key=None*, *class_weights=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1179-L1526)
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

classmethod MRVI.setup_anndata(*adata*, *layer=None*, *sample_key=None*, *batch_key=None*, *labels_key=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L182-L219)
Sets up the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object for this model.

A mapping will be created between data fields used by this model to their respective locations in adata. None of the data in adata are modified. Only adds fields to adata.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object. Rows represent cells, columns represent features.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
if not `None`, uses this as the key in `adata.layers` for raw count data.

**sample_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for sample information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_sample']`. If `None`, assigns the same sample to all the data.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for batch information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_batch']`. If `None`, assigns the same batch to all the data.

**labels_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
key in `adata.obs` for label information. Categories will automatically be converted into integer categories and saved to `adata.obs['_scvi_labels']`. If `None`, assigns the same label to all the data.

**\*\*kwargs**
Additional keyword arguments passed into [`register_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.register_fields "scvi.data.AnnDataManager.register_fields").

<!-- -->

MRVI.to_device(*device*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L218-L241)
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

MRVI.train(*max_epochs=None*, *accelerator='auto'*, *devices='auto'*, *train_size=None*, *validation_size=None*, *batch_size=128*, *early_stopping=False*, *plan_kwargs=None*, *datamodule=None*, *\*\*trainer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L288-L354)
Train the model.

Parameters:
**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Maximum number of epochs to train the model. The actual number of epochs may be less if early stopping is enabled. If `None`, defaults to a heuristic based on [`get_max_epochs_heuristic()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.get_max_epochs_heuristic.html#scvi.model.get_max_epochs_heuristic "scvi.model.get_max_epochs_heuristic").

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**devices** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The devices to use. Can be set to a non-negative index (`int` or `str`), a sequence of device indices (`list` or comma-separated `str`), the value `-1` to indicate all available devices, or `"auto"` for automatic selection based on the chosen `accelerator`. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `devices` will be set to the first available device.

**train_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Size of the training set in the range `[0.0, 1.0]`.

**validation_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Size of the validation set. If `None`, defaults to `1 - train_size`. If `train_size + validation_size < 1`, the remaining cells belong to a test set.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Minibatch size to use during training.

**early_stopping** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Perform early stopping. Additional arguments can be passed in through `**kwargs`. See [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer") for further options.

**plan_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan").

**datamodule** default: `None`
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter").

**\*\*trainer_kwargs**
Additional keyword arguments passed into [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer").

<!-- -->

MRVI.transfer_fields(*adata*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L605-L610)
Transfer fields from a model to an AnnData object.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

<!-- -->

MRVI.update_sample_info(*adata=None*, *dataloader=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_model.py#L1830-L1870)
Initialize/update metadata in the case where additional covariates are added.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object to update the sample info with. Typically, this corresponds to the working dataset, where additional sample-specific covariates have been added.

**dataloader** [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Inference dataloader to materialize when the model was initialized without AnnData.

Examples

    >>> import scanpy as sc
    >>> from scvi.external import MRVI
    >>> MRVI.setup_anndata(adata, sample_key="sample_id")
    >>> model = MRVI(adata)
    >>> model.train()
    >>> # Update sample info with new covariates
    >>> sample_mapper = {"sample_1": "healthy", "sample_2": "disease"}
    >>> adata.obs["disease_status"] = adata.obs["sample_id"].map(sample_mapper)
    >>> model.update_sample_info(adata)

<!-- -->

MRVI.update_setup_method_args(*setup_method_args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1723-L1733)
Update setup method args.

Parameters:
**setup_method_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

<!-- -->

MRVI.view_anndata_setup(*adata=None*, *hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1568-L1590)
Print summary of the setup for the initial AnnData or a given AnnData object.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object setup with `setup_anndata` or [`transfer_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.transfer_fields "scvi.data.AnnDataManager.transfer_fields").

**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MRVI.view_registry(*hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1607-L1634)
Prints summary of the registry.

Parameters:
**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

static MRVI.view_setup_args(*dir_path*, *prefix=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1528-L1540)
Print args used to setup a saved model.

Parameters:
**dir_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Path to saved outputs.

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Prefix of saved file names.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MRVI.view_setup_method_args()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_base_model.py#L1592-L1605)
Prints setup kwargs used to produce a given registry.

Parameters:
**registry**
Registry produced by an AnnDataManager.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
