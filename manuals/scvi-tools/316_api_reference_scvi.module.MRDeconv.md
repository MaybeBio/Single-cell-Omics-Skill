# scvi.module.MRDeconv

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.MRDeconv.html

# scvi.module.MRDeconv

class scvi.module.MRDeconv(*n_spots*, *n_labels*, *n_batch*, *n_hidden*, *n_layers*, *n_latent*, *n_genes*, *decoder_state_dict*, *px_decoder_state_dict*, *px_r*, *per_ct_bias*, *dropout_decoder*, *dropout_amortization=0.03*, *augmentation=True*, *n_samples_augmentation=2*, *n_states_per_label=3*, *eps_v=0.002*, *mean_vprior=None*, *var_vprior=None*, *mp_vprior=None*, *amortization='both'*, *prior_mode='mog'*, *add_celltypes=1*, *n_latent_amortization=None*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_mrdeconv.py#L33-L676)
Bases: [`EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base._embedding_mixin.EmbeddingModuleMixin"), [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Model for multi-resolution deconvolution of spatial transriptomics.

Parameters:
**n_spots** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input spots

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of cell types

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of neurons in the hidden layers

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of layers used in the encoder networks

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of dimensions used in the latent variables

**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of genes used in the decoder

**px_r** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
parameters for the px_r tensor in the CondSCVI model

**per_ct_bias** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
estimates of per cell-type expression bias in the CondSCVI model

**decoder_state_dict** [`OrderedDict`](https://docs.python.org/3/library/collections.html#collections.OrderedDict "(in Python v3.15)")
state_dict from the decoder of the CondSCVI model

**px_decoder_state_dict** [`OrderedDict`](https://docs.python.org/3/library/collections.html#collections.OrderedDict "(in Python v3.15)")
state_dict from the px_decoder of the CondSCVI model

**dropout_decoder** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Dropout rate for the decoder neural network (same dropout as in CondSCVI decoder)

**dropout_amortization** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.03`)
Dropout rate for the amortization neural network

**n_samples_augmentation** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of samples used in the augmentation

**n_states_per_label** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `3`)
Number of states per cell-type in each spot

**eps_v** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.002`)
Epsilon value for each cell-type proportion used during training.

**n_states_per_augmented_label**
Number of states per cell-type in each spot during augmentation

**mean_vprior** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (default: `None`)
Mean parameter for each component in the empirical prior over the latent space

**var_vprior** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (default: `None`)
Diagonal variance parameter for each component in the empirical prior over the latent space

**mp_vprior** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (default: `None`)
Mixture proportion in cell type sub-clustering of each component in the empirical prior amortization

**prior_mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'mog'`, `'normal'`\] (default: `'mog'`)
Mode of the prior distribution for the latent space. Either “mog” for mixture of gaussians or “normal” for normal distribution.

**add_celltypes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of additional cell types compared to single cell data to add to the model

**n_latent_amortization** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of dimensions used in the latent variables for the amortization encoder neural network

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

## Attributes table

|                                                                              |     |
|------------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.MRDeconv.training "scvi.module.MRDeconv.training") |     |

## Methods table

|                                                                                                                    |                                                                |
|--------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`generative`](#scvi.module.MRDeconv.generative "scvi.module.MRDeconv.generative")(z, ind_x, library, batch_index) | Build the deconvolution model for every cell in the minibatch. |
| [`inference`](#scvi.module.MRDeconv.inference "scvi.module.MRDeconv.inference")(x_augmented, batch_index\[, ...\]) | Runs the inference (encoder) model.                            |
| [`loss`](#scvi.module.MRDeconv.loss "scvi.module.MRDeconv.loss")(tensors, inference_outputs, ...\[, ...\])         | Compute the loss.                                              |
| [`sample`](#scvi.module.MRDeconv.sample "scvi.module.MRDeconv.sample")(tensors\[, n_samples, library_size\])       | Sample from the posterior.                                     |

## Attributes

MRDeconv.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

MRDeconv.generative(*z*, *ind_x*, *library*, *batch_index*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_mrdeconv.py#L386-L480)
Build the deconvolution model for every cell in the minibatch.

<!-- -->

MRDeconv.inference(*x_augmented*, *batch_index*, *n_samples=1*, *prior_sampled=None*, *ratios_ct_augmentation=None*, *ratio_augmentation=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_mrdeconv.py#L355-L384)
Runs the inference (encoder) model.

<!-- -->

MRDeconv.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *ct_sparsity_weight=2.0*, *weighting_augmentation=100.0*, *weighting_smoothing=100.0*, *eta_reg=1.0*, *beta_reg=1.0*, *weighting_kl_latent=0.001*, *reconst_weight=3.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_mrdeconv.py#L492-L666)
Compute the loss.

<!-- -->

MRDeconv.sample(*tensors*, *n_samples=1*, *library_size=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_mrdeconv.py#L668-L676)
Sample from the posterior.
