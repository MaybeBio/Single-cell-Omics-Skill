# scvi.external.velovi.VELOVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.velovi.VELOVAE.html

# scvi.external.velovi.VELOVAE

class scvi.external.velovi.VELOVAE(*n_input*, *true_time_switch=None*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *dropout_rate=0.1*, *log_variational=False*, *latent_distribution='normal'*, *use_batch_norm='both'*, *use_layer_norm='both'*, *use_observed_lib_size=True*, *var_activation=Softplus(beta=1.0, threshold=20.0)*, *model_steady_states=True*, *gamma_unconstr_init=None*, *alpha_unconstr_init=None*, *alpha_1_unconstr_init=None*, *lambda_alpha_unconstr_init=None*, *switch_spliced=None*, *switch_unspliced=None*, *t_max=20*, *penalty_scale=0.2*, *dirichlet_concentration=0.25*, *linear_decoder=False*, *time_dep_transcription_rate=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L158-L656)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Variational auto-encoder model.

This is an implementation of the veloVI model described in \[[Gayoso *et al.*, 2023](https://docs.scvi-tools.org/en/stable/references.html#id21 "Adam Gayoso, Philipp Weiler, Mohammad Lotfollahi, Dominik Klein, Justin Hong, Aaron Streets, Fabian J. Theis, and Nir Yosef. Deep generative modeling of transcriptional dynamics for rna velocity analysis in single cells. Nature Methods, 21:50-59, September 2023. doi:10.1038/s41592-023-01994-w.")\].

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks.

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**latent_distribution** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'normal'`)
One of the following:

- `"normal"` - Isotropic normal.

- `"ln"` - Logistic normal with normal params N(0, 1).

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Whether to use layer norm in layers.

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Use observed library size for RNA as the scaling factor in mean of conditional distribution.

**var_activation** `callable` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `Softplus(beta=1.0, threshold=20.0)`)
Callable used to ensure positivity of the variational distributions’ variance. When `None`, defaults to [`exp()`](https://docs.pytorch.org/docs/master/generated/torch.exp.html#torch.exp "(in PyTorch main (2.13.0a0+git7e49a76 ))").

## Attributes table

|                                                                                              |     |
|----------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.velovi.VELOVAE.training "scvi.external.velovi.VELOVAE.training") |     |

## Methods table

|                                                                                                                                         |                                                 |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`generative`](#scvi.external.velovi.VELOVAE.generative "scvi.external.velovi.VELOVAE.generative")(z, gamma, beta, alpha, alpha_1, ...) | Runs the generative model.                      |
| [`get_loadings`](#scvi.external.velovi.VELOVAE.get_loadings "scvi.external.velovi.VELOVAE.get_loadings")()                              | Extract per-gene weights in the linear decoder. |
| [`get_px`](#scvi.external.velovi.VELOVAE.get_px "scvi.external.velovi.VELOVAE.get_px")(px_pi, px_rho, px_tau, scale, gamma, ...)        |                                                 |
| [`inference`](#scvi.external.velovi.VELOVAE.inference "scvi.external.velovi.VELOVAE.inference")(spliced, unspliced\[, n_samples\])      | High-level inference method.                    |
| [`loss`](#scvi.external.velovi.VELOVAE.loss "scvi.external.velovi.VELOVAE.loss")(tensors, inference_outputs, ...\[, ...\])              | Compute the loss for a minibatch of data.       |
| [`sample`](#scvi.external.velovi.VELOVAE.sample "scvi.external.velovi.VELOVAE.sample")()                                                | Not implemented.                                |

## Attributes

VELOVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

VELOVAE.generative(*z*, *gamma*, *beta*, *alpha*, *alpha_1*, *lambda_alpha*, *latent_dim=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L417-L453)
Runs the generative model.

<!-- -->

VELOVAE.get_loadings()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L638-L656)
Extract per-gene weights in the linear decoder.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

VELOVAE.get_px(*px_pi*, *px_rho*, *px_tau*, *scale*, *gamma*, *beta*, *alpha*, *alpha_1*, *lambda_alpha*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L500-L593)
Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

VELOVAE.inference(*spliced*, *unspliced*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L358-L398)
High-level inference method.

Runs the inference (encoder) model.

<!-- -->

VELOVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *n_obs=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L455-L498)
Compute the loss for a minibatch of data.

This function uses the outputs of the inference and generative functions to compute a loss. This many optionally include other penalty terms, which should be computed here.

This function should return an object of type [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base.LossOutput").

<!-- -->

VELOVAE.sample()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/velovi/_module.py#L632-L636)
Not implemented.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")
