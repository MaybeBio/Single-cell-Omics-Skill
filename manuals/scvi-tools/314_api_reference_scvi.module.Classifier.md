# scvi.module.Classifier

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html

# scvi.module.Classifier

class scvi.module.Classifier(*n_input*, *n_hidden=128*, *n_labels=5*, *n_layers=1*, *dropout_rate=0.1*, *logits=False*, *use_batch_norm=True*, *use_layer_norm=False*, *activation_fn=\<class 'torch.nn.modules.activation.ReLU'\>*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_classifier.py#L7-L79)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base._base_module.SupervisedModuleClass")

Basic fully-connected NN classifier.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input dimensions

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes in hidden layer(s). If `0`, the classifier only consists of a single linear layer.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)
Numput of outputs dimensions

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers. If `0`, the classifier only consists of a single linear layer.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
dropout_rate for nodes

**logits** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Return logits or not

**use_batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use batch norm in layers

**use_layer_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use layer norm in layers

**activation_fn** [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))") (default: `<class 'torch.nn.modules.activation.ReLU'>`)
Valid activation function from torch.nn

**\*\*kwargs**
Keyword arguments passed into [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

## Attributes table

|                                                                                  |     |
|----------------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.Classifier.training "scvi.module.Classifier.training") |     |

## Methods table

|                                                                                  |                      |
|----------------------------------------------------------------------------------|----------------------|
| [`forward`](#scvi.module.Classifier.forward "scvi.module.Classifier.forward")(x) | Forward computation. |

## Attributes

Classifier.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

Classifier.forward(*x*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_classifier.py#L77-L79)
Forward computation.
