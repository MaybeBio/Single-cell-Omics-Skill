# scvi.nn.LinearDecoderSCVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.LinearDecoderSCVI.html

# scvi.nn.LinearDecoderSCVI

class scvi.nn.LinearDecoderSCVI(*n_input*, *n_output*, *n_cat_list=None*, *use_batch_norm=False*, *use_layer_norm=False*, *bias=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L476-L528)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Linear decoder for scVI.

## Attributes table

|                                                                                        |     |
|----------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.LinearDecoderSCVI.training "scvi.nn.LinearDecoderSCVI.training") |     |

## Methods table

|                                                                                                                         |               |
|-------------------------------------------------------------------------------------------------------------------------|---------------|
| [`forward`](#scvi.nn.LinearDecoderSCVI.forward "scvi.nn.LinearDecoderSCVI.forward")(dispersion, z, library, \*cat_list) | Forward pass. |

## Attributes

LinearDecoderSCVI.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

LinearDecoderSCVI.forward(*dispersion*, *z*, *library*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L519-L528)
Forward pass.
