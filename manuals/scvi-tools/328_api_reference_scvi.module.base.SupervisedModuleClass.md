# scvi.module.base.SupervisedModuleClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html

# scvi.module.base.SupervisedModuleClass

class scvi.module.base.SupervisedModuleClass[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L488-L592)
Bases:

General purpose supervised classify and loss calculations methods.

## Methods table

|                                                                                                                                                                     |                                                  |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`classification_loss`](#scvi.module.base.SupervisedModuleClass.classification_loss "scvi.module.base.SupervisedModuleClass.classification_loss")(labelled_dataset) |                                                  |
| [`classify`](#scvi.module.base.SupervisedModuleClass.classify "scvi.module.base.SupervisedModuleClass.classify")(x\[, batch_index, cont_covs, ...\])                | Forward pass through the encoder and classifier. |
| [`classify_helper`](#scvi.module.base.SupervisedModuleClass.classify_helper "scvi.module.base.SupervisedModuleClass.classify_helper")(z)                            |                                                  |
| [`on_load`](#scvi.module.base.SupervisedModuleClass.on_load "scvi.module.base.SupervisedModuleClass.on_load")(model, \*\*kwargs)                                    |                                                  |

## Methods

SupervisedModuleClass.classification_loss(*labelled_dataset*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L544-L571)
Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

SupervisedModuleClass.classify(*x*, *batch_index=None*, *cont_covs=None*, *cat_covs=None*, *use_posterior_mean=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L496-L542)
Forward pass through the encoder and classifier.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor of shape `(n_obs, n_vars)`.

**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs,)` denoting batch indices.

**cont_covs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs, n_continuous_covariates)`.

**cat_covs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs, n_categorical_covariates)`.

**use_posterior_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use the posterior mean of the latent distribution for classification.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
Tensor of shape `(n_obs, n_labels)` denoting logit scores per label. Before v1.1, this method by default returned probabilities per label, see \#2301 for more details.

<!-- -->

SupervisedModuleClass.classify_helper(*z*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L491-L494)

<!-- -->

SupervisedModuleClass.on_load(*model*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L573-L592)
