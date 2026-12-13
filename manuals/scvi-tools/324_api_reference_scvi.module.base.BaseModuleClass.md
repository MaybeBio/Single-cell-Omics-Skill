# scvi.module.base.BaseModuleClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html

# scvi.module.base.BaseModuleClass

class scvi.module.base.BaseModuleClass[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L144-L260)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Abstract class for scvi-tools modules.

Notes

See further usage examples in the following tutorials:

1.  [Constructing a probabilistic module](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/module_user_guide.html)

## Attributes table

|                                                                                                      |     |
|------------------------------------------------------------------------------------------------------|-----|
| [`device`](#scvi.module.base.BaseModuleClass.device "scvi.module.base.BaseModuleClass.device")       |     |
| [`training`](#scvi.module.base.BaseModuleClass.training "scvi.module.base.BaseModuleClass.training") |     |

## Methods table

|                                                                                                                                |                                                                                                                                                                                                         |
|--------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`forward`](#scvi.module.base.BaseModuleClass.forward "scvi.module.base.BaseModuleClass.forward")(tensors\[, ...\])            | Forward pass through the network.                                                                                                                                                                       |
| [`generative`](#scvi.module.base.BaseModuleClass.generative "scvi.module.base.BaseModuleClass.generative")(\*args, \*\*kwargs) | Run the generative model.                                                                                                                                                                               |
| [`inference`](#scvi.module.base.BaseModuleClass.inference "scvi.module.base.BaseModuleClass.inference")(\*args, \*\*kwargs)    | Run the recognition model.                                                                                                                                                                              |
| [`loss`](#scvi.module.base.BaseModuleClass.loss "scvi.module.base.BaseModuleClass.loss")(\*args, \*\*kwargs)                   | Compute the loss for a minibatch of data.                                                                                                                                                               |
| [`on_load`](#scvi.module.base.BaseModuleClass.on_load "scvi.module.base.BaseModuleClass.on_load")(model, \*\*kwargs)           | Callback function run in [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load"). |
| [`sample`](#scvi.module.base.BaseModuleClass.sample "scvi.module.base.BaseModuleClass.sample")(\*args, \*\*kwargs)             | Generate samples from the learned model.                                                                                                                                                                |

## Attributes

BaseModuleClass.device[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L159-L161)

<!-- -->

BaseModuleClass.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

BaseModuleClass.forward(*tensors*, *get_inference_input_kwargs=None*, *get_generative_input_kwargs=None*, *inference_kwargs=None*, *generative_kwargs=None*, *loss_kwargs=None*, *compute_loss=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L166-L206)
Forward pass through the network.

Parameters:
**tensors**
tensors to pass through

**get_inference_input_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `_get_inference_input()`

**get_generative_input_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `_get_generative_input()`

**inference_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `inference()`

**generative_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `generative()`

**loss_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `loss()`

**compute_loss** default: `True`
Whether to compute loss on forward pass. This adds another return value.

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")\]

<!-- -->

abstractmethod BaseModuleClass.generative(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L236-L246)
Run the generative model.

This function should return the parameters associated with the likelihood of the data. This is typically written as \\p(x\|z)\\.

This function should return a dictionary with str keys and [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") values.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

abstractmethod BaseModuleClass.inference(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L221-L234)
Run the recognition model.

In the case of variational inference, this function will perform steps related to computing variational distribution parameters. In a VAE, this will involve running data through encoder networks.

This function should return a dictionary with str keys and [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") values.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

abstractmethod BaseModuleClass.loss(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L248-L256)
Compute the loss for a minibatch of data.

This function uses the outputs of the inference and generative functions to compute a loss. This many optionally include other penalty terms, which should be computed here.

This function should return an object of type [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base.LossOutput").

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

<!-- -->

BaseModuleClass.on_load(*model*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L163-L164)
Callback function run in [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load").

<!-- -->

abstractmethod BaseModuleClass.sample(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L258-L260)
Generate samples from the learned model.
