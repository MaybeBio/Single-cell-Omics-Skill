# scvi.hub.HubMetadata

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html

# scvi.hub.HubMetadata

class scvi.hub.HubMetadata(*scvi_version*, *anndata_version*, *model_cls_name*, *training_data_url=None*, *model_parent_module='scvi.model'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L43-L125)
Encapsulates the required metadata for `scvi-tools` hub models.

Parameters:
**scvi_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of `scvi-tools` that the model was trained with.

**anndata_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of anndata used during model training.

**model_cls_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The name of the model class.

**training_data_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Link to the training data used to train the model, if it is too large to be uploaded to the hub. This can be a cellxgene explorer session url. However it cannot be a self-hosted session – it must be from the cellxgene portal (<https://cellxgene.cziscience.com/>).

**model_parent_module** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'scvi.model'`)
The parent module of the model class. Defaults to `scvi.model`. Change this if you are using a model class that is not in the `scvi.model` module, for example, if you are using a model class from a custom module.

## Attributes table

|                                                                                                               |     |
|---------------------------------------------------------------------------------------------------------------|-----|
| [`model_parent_module`](#scvi.hub.HubMetadata.model_parent_module "scvi.hub.HubMetadata.model_parent_module") |     |
| [`training_data_url`](#scvi.hub.HubMetadata.training_data_url "scvi.hub.HubMetadata.training_data_url")       |     |
| [`scvi_version`](#scvi.hub.HubMetadata.scvi_version "scvi.hub.HubMetadata.scvi_version")                      |     |
| [`anndata_version`](#scvi.hub.HubMetadata.anndata_version "scvi.hub.HubMetadata.anndata_version")             |     |
| [`model_cls_name`](#scvi.hub.HubMetadata.model_cls_name "scvi.hub.HubMetadata.model_cls_name")                |     |

## Methods table

|                                                                                                                   |                                                       |
|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| [`from_dir`](#scvi.hub.HubMetadata.from_dir "scvi.hub.HubMetadata.from_dir")(local_dir, anndata_version\[, ...\]) | Create a `HubMetadata` object from a local directory. |
| [`save`](#scvi.hub.HubMetadata.save "scvi.hub.HubMetadata.save")(save_path\[, overwrite\])                        | Save the metadata to a JSON file.                     |

## Attributes

HubMetadata.model_parent_module: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'scvi.model'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L69-L69)

<!-- -->

HubMetadata.training_data_url: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L68-L68)

<!-- -->

HubMetadata.scvi_version: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubMetadata.anndata_version: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubMetadata.model_cls_name: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

## Methods

classmethod HubMetadata.from_dir(*local_dir*, *anndata_version*, *map_location='cpu'*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L71-L104)
Create a `HubMetadata` object from a local directory.

Parameters:
**local_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The local directory containing the model files.

**anndata_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of anndata used during model training.

**map_location** [`device`](https://docs.pytorch.org/docs/master/tensor_attributes.html#torch.device "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'cpu'`)
The device to map model tensors to, passed into [`load()`](https://docs.pytorch.org/docs/master/generated/torch.load.html#torch.load "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**kwargs**
Additional keyword arguments to pass to the HubMetadata initializer.

<!-- -->

HubMetadata.save(*save_path*, *overwrite=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L106-L121)
Save the metadata to a JSON file.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The path to which to save the metadata as a JSON file.

**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to overwrite the file if it already exists.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
