# scvi.external.diagvi.DIAGVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.diagvi.DIAGVAE.html

# scvi.external.diagvi.DIAGVAE

class scvi.external.diagvi.DIAGVAE(*n_inputs*, *n_batches*, *n_labels*, *modality_likelihoods*, *normalize_lib*, *guidance_graph*, *use_gmm_prior*, *semi_supervised*, *n_mixture_components*, *n_latent*, *n_hidden*, *n_layers*, *dropout_rate*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L56-L597)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Variational autoencoder module for DIAGVI multi-modal integration.

Supports GMM priors, semi-supervised classification, and flexible modality-specific decoders.

Parameters:
**n_inputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Number of input features for each modality.

**n_batches** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Number of batches for each modality.

**n_labels** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Number of labels/classes for each modality.

**modality_likelihoods** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
Likelihood model for each modality. One of: ‘nb’, ‘zinb’, ‘normal’, ‘log1pnormal’, ‘zig’, ‘nbmixture’.

**normalize_lib** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\]
Whether to normalize counts with library size in the model for each modality.

**guidance_graph** [`Data`](https://pytorch-geometric.readthedocs.io/en/latest/generated/torch_geometric.data.Data.html#torch_geometric.data.Data "(in pytorch_geometric v2.9.0)")
Graph object encoding feature correspondences.

**use_gmm_prior** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\]
Whether to use a GMM prior for each modality.

**semi_supervised** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\]
Whether to use semi-supervised classification for each modality.

**n_mixture_components** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Number of mixture components for the GMM prior for each modality. If semi_supervised is True, this parameter is ignored and set to the number of unique labels in labels_key.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Dimensionality of the latent space.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of nodes per hidden layer.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of hidden layers.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Dropout rate for encoders.

## Attributes table

|                                                                                              |     |
|----------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.diagvi.DIAGVAE.training "scvi.external.diagvi.DIAGVAE.training") |     |

## Methods table

|                                                                                                                                             |                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| [`encode_graph`](#scvi.external.diagvi.DIAGVAE.encode_graph "scvi.external.diagvi.DIAGVAE.encode_graph")(device)                            | Run the graph encoder, moving the guidance graph to device on first call. |
| [`generative`](#scvi.external.diagvi.DIAGVAE.generative "scvi.external.diagvi.DIAGVAE.generative")(z, library\[, batch_index, y, v, mode\]) | Run the generative (decoder) model for a given modality.                  |
| [`inference`](#scvi.external.diagvi.DIAGVAE.inference "scvi.external.diagvi.DIAGVAE.inference")(x\[, mode, v_all, mu_all, ...\])            | Run the inference (encoder and graph) step for a given modality.          |
| [`loss`](#scvi.external.diagvi.DIAGVAE.loss "scvi.external.diagvi.DIAGVAE.loss")(tensors, inference_outputs, ...\[, mode\])                 | Compute the loss for a batch.                                             |
| [`sample`](#scvi.external.diagvi.DIAGVAE.sample "scvi.external.diagvi.DIAGVAE.sample")(tensors\[, n_samples\])                              | Sample from the generative model for each modality.                       |

## Attributes

DIAGVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

DIAGVAE.encode_graph(*device*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L256-L272)
Run the graph encoder, moving the guidance graph to device on first call.

Parameters:
**device** [`device`](https://docs.pytorch.org/docs/master/tensor_attributes.html#torch.device "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Target device.

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
Tuple of (v_all, mu_all, logvar_all) graph embeddings.

<!-- -->

DIAGVAE.generative(*z*, *library*, *batch_index=None*, *y=None*, *v=None*, *mode=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L339-L461)
Run the generative (decoder) model for a given modality.

Parameters:
**z** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Latent variable tensor.

**library** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Library size tensor.

**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Batch index tensor.

**y** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Cell type labels (for semi-supervised GMM prior).

**v** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Feature embedding from the graph encoder.

**mode** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the modality.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
Dictionary containing generative model outputs and distributions.

<!-- -->

DIAGVAE.inference(*x*, *mode=None*, *v_all=None*, *mu_all=None*, *logvar_all=None*, *deterministic=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L274-L337)
Run the inference (encoder and graph) step for a given modality.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Input data tensor.

**mode** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the modality.

**v_all** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Pre-computed graph node embeddings. If None, computed from graph encoder.

**mu_all** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Pre-computed graph encoder means. Required when v_all is provided.

**logvar_all** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Pre-computed graph encoder log-variances. Required when v_all is provided.

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use the mean instead of a sample.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
Dictionary of inference outputs, including latent variables and graph embeddings.

<!-- -->

DIAGVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *lam_kl*, *lam_data*, *mode=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L463-L545)
Compute the loss for a batch.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Input data tensors.

**inference_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Outputs from the inference step.

**generative_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Outputs from the generative step.

**lam_kl** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Weight for the KL divergence term.

**lam_data** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Weight for the reconstruction loss term.

**mode** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the modality.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

Returns:
Object containing loss components and metrics.

<!-- -->

DIAGVAE.sample(*tensors*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/diagvi/_module.py#L547-L597)
Sample from the generative model for each modality.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]
Dictionary mapping modality names to their respective input tensors. Can contain one or both modalities.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of samples to generate per cell.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
Dictionary mapping modality names to sampled tensors of shape `(n_samples, n_cells, n_features)` if `n_samples > 1`, else `(n_cells, n_features)`.
