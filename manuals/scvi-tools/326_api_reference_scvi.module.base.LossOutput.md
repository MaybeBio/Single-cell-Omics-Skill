# scvi.module.base.LossOutput

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html

# scvi.module.base.LossOutput

class scvi.module.base.LossOutput(*loss*, *reconstruction_loss=None*, *kl_local=None*, *kl_global=None*, *classification_loss=None*, *logits=None*, *true_labels=None*, *extra_metrics=dict()*, *n_obs_minibatch=None*, *reconstruction_loss_sum=None*, *kl_local_sum=None*, *kl_global_sum=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L27-L141)
Bases:

Loss signature for models.

This class provides an organized way to record the model loss, as well as the components of the ELBO. This may also be used in MLE, MAP, EM methods. The loss is used for backpropagation during inference. The other parameters are used for logging/early stopping during inference.

Parameters:
**loss** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor with loss for minibatch. Should be one dimensional with one value. Note that loss should be in an array/tensor and not a float.

**reconstruction_loss** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Reconstruction loss for each observation in the minibatch. If a tensor, converted to a dictionary with the key “reconstruction_loss” and value as tensor.

**kl_local** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
KL divergence associated with each observation in the minibatch. If a tensor, converted to a dictionary with the key “kl_local” and value as tensor.

**kl_global** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Global KL divergence term. Should be one dimensional with one value. If a tensor, converted to a dictionary with the key “kl_global” and value as tensor.

**classification_loss** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Classification loss.

**logits** torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Logits for classification.

**true_labels** torch.Tensor \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
True labels for classification.

**extra_metrics** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `dict()`)
Additional metrics can be passed as arrays/tensors or dictionaries of arrays/tensors.

**n_obs_minibatch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of observations in the minibatch. If None, it will be inferred from the shape of the reconstruction_loss tensor.

Examples

    >>> loss_output = LossOutput(
    ...     loss=loss,
    ...     reconstruction_loss=reconstruction_loss,
    ...     kl_local=kl_local,
    ...     extra_metrics={"x": scalar_tensor_x, "y": scalar_tensor_y},
    ... )

## Attributes table

|                                                                                                                                         |                         |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| [`classification_loss`](#scvi.module.base.LossOutput.classification_loss "scvi.module.base.LossOutput.classification_loss")             |                         |
| [`extra_metrics_keys`](#scvi.module.base.LossOutput.extra_metrics_keys "scvi.module.base.LossOutput.extra_metrics_keys")                | Keys for extra metrics. |
| [`kl_global`](#scvi.module.base.LossOutput.kl_global "scvi.module.base.LossOutput.kl_global")                                           |                         |
| [`kl_global_sum`](#scvi.module.base.LossOutput.kl_global_sum "scvi.module.base.LossOutput.kl_global_sum")                               |                         |
| [`kl_local`](#scvi.module.base.LossOutput.kl_local "scvi.module.base.LossOutput.kl_local")                                              |                         |
| [`kl_local_sum`](#scvi.module.base.LossOutput.kl_local_sum "scvi.module.base.LossOutput.kl_local_sum")                                  |                         |
| [`logits`](#scvi.module.base.LossOutput.logits "scvi.module.base.LossOutput.logits")                                                    |                         |
| [`n_obs_minibatch`](#scvi.module.base.LossOutput.n_obs_minibatch "scvi.module.base.LossOutput.n_obs_minibatch")                         |                         |
| [`reconstruction_loss`](#scvi.module.base.LossOutput.reconstruction_loss "scvi.module.base.LossOutput.reconstruction_loss")             |                         |
| [`reconstruction_loss_sum`](#scvi.module.base.LossOutput.reconstruction_loss_sum "scvi.module.base.LossOutput.reconstruction_loss_sum") |                         |
| [`true_labels`](#scvi.module.base.LossOutput.true_labels "scvi.module.base.LossOutput.true_labels")                                     |                         |
| [`loss`](#scvi.module.base.LossOutput.loss "scvi.module.base.LossOutput.loss")                                                          |                         |
| [`extra_metrics`](#scvi.module.base.LossOutput.extra_metrics "scvi.module.base.LossOutput.extra_metrics")                               |                         |

## Methods table

|                                                                                                        |                                    |
|--------------------------------------------------------------------------------------------------------|------------------------------------|
| [`dict_sum`](#scvi.module.base.LossOutput.dict_sum "scvi.module.base.LossOutput.dict_sum")(dictionary) | Sum over elements of a dictionary. |

## Attributes

LossOutput.classification_loss: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L78-L78)

<!-- -->

LossOutput.extra_metrics_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L131-L134)
Keys for extra metrics.

<!-- -->

LossOutput.kl_global: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L77-L77)

<!-- -->

LossOutput.kl_global_sum: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L85-L85)

<!-- -->

LossOutput.kl_local: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L76-L76)

<!-- -->

LossOutput.kl_local_sum: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L84-L84)

<!-- -->

LossOutput.logits: [torch.Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L79-L79)

<!-- -->

LossOutput.n_obs_minibatch: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L82-L82)

<!-- -->

LossOutput.reconstruction_loss: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L75-L75)

<!-- -->

LossOutput.reconstruction_loss_sum: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L83-L83)

<!-- -->

LossOutput.true_labels: [torch.Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L80-L80)

<!-- -->

LossOutput.loss: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

LossOutput.extra_metrics: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

## Methods

static LossOutput.dict_sum(*dictionary*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L123-L129)
Sum over elements of a dictionary.
