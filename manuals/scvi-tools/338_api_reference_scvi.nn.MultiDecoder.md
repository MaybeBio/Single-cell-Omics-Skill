# scvi.nn.MultiDecoder

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.MultiDecoder.html

# scvi.nn.MultiDecoder

class scvi.nn.MultiDecoder(*n_input*, *n_output*, *n_hidden_conditioned=32*, *n_hidden_shared=128*, *n_layers_conditioned=1*, *n_layers_shared=1*, *n_cat_list=None*, *dropout_rate=0.2*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L676-L749)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

MultiDecoder.

## Attributes table

|                                                                              |     |
|------------------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.MultiDecoder.training "scvi.nn.MultiDecoder.training") |     |

## Methods table

|                                                                                                                    |               |
|--------------------------------------------------------------------------------------------------------------------|---------------|
| [`forward`](#scvi.nn.MultiDecoder.forward "scvi.nn.MultiDecoder.forward")(z, dataset_id, library, dispersion, ...) | Forward pass. |

## Attributes

MultiDecoder.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

MultiDecoder.forward(*z*, *dataset_id*, *library*, *dispersion*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L729-L749)
Forward pass.
