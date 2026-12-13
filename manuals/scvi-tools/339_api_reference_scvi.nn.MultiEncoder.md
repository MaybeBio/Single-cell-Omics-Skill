# scvi.nn.MultiEncoder

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.MultiEncoder.html

# scvi.nn.MultiEncoder

class scvi.nn.MultiEncoder(*n_heads*, *n_input_list*, *n_output*, *n_hidden=128*, *n_layers_individual=1*, *n_layers_shared=2*, *n_cat_list=None*, *distribution='normal'*, *dropout_rate=0.1*, *return_dist=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L608-L673)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

MultiEncoder.

## Attributes table

|                                                                              |     |
|------------------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.MultiEncoder.training "scvi.nn.MultiEncoder.training") |     |

## Methods table

|                                                                                                   |               |
|---------------------------------------------------------------------------------------------------|---------------|
| [`forward`](#scvi.nn.MultiEncoder.forward "scvi.nn.MultiEncoder.forward")(x, head_id, \*cat_list) | Forward pass. |

## Attributes

MultiEncoder.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

MultiEncoder.forward(*x*, *head_id*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L662-L673)
Forward pass.
