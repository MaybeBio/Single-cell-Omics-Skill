# scvi.hub.HubModelCardHelper

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html

# scvi.hub.HubModelCardHelper

class scvi.hub.HubModelCardHelper(*license_info*, *model_cls_name*, *model_init_params*, *model_setup_anndata_args*, *model_summary_stats*, *model_data_registry*, *scvi_version*, *anndata_version*, *data_modalities=list()*, *tissues=list()*, *data_is_annotated=None*, *data_is_minified=None*, *training_data_url=None*, *training_code_url=None*, *model_parent_module='scvi.model'*, *description='To be added...'*, *references='To be added...'*, *metrics_report=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L128-L380)
A helper for creating a `ModelCard` for `scvi-tools` hub models.

Parameters:
**license_info** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The license information for the model.

**model_cls_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The name of the model class.

**model_init_params** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
The model initialization parameters.

**model_setup_anndata_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
The arguments used to call `setup_anndata` during model training.

**model_summary_stats** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
The model summary statistics.

**model_data_registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
The model data registry.

**scvi_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of `scvi-tools` that the model was trained with.

**anndata_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of anndata used during model training.

**data_modalities** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `list()`)
The modalities of the training data.

**tissues** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `list()`)
The tissues of the training data.

**data_is_annotated** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Whether the training data is annotated.

**data_is_minified** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Whether the training data uploaded with the model has been minified.

**training_data_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Link to the training data used to train the model, if it is too large to be uploaded to the hub. This can be a cellxgene explorer session url. However it cannot be a self-hosted session – it must be from the cellxgene portal (<https://cellxgene.cziscience.com/>).

**training_code_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Link to the code used to train the model.

**model_parent_module** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'scvi.model'`)
The parent module of the model class. Defaults to `scvi.model`. Change this if you are using a model class that is not in the `scvi.model` module, for example, if you are using a model class from a custom module.

**description** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'To be added...'`)
A description of the model.

**references**
A list of references for the model.

**metrics_report** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A dictionary containing the metrics report for the model.

Notes

It is not required to use this class to create a `ModelCard`. But this helps you do so in a way that is consistent with most other `scvi-tools` hub models. You can think of this as a template. The actual template string used can be found in `scvi.template`. The resulting huggingface [`ModelCard`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/cards#huggingface_hub.ModelCard "(in huggingface_hub main)") can be accessed via the [`model_card()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.model_card "scvi.hub.HubModel.model_card") property.

## Attributes table

|                                                                                                                                            |     |
|--------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`data_is_annotated`](#scvi.hub.HubModelCardHelper.data_is_annotated "scvi.hub.HubModelCardHelper.data_is_annotated")                      |     |
| [`data_is_minified`](#scvi.hub.HubModelCardHelper.data_is_minified "scvi.hub.HubModelCardHelper.data_is_minified")                         |     |
| [`description`](#scvi.hub.HubModelCardHelper.description "scvi.hub.HubModelCardHelper.description")                                        |     |
| [`metrics_report`](#scvi.hub.HubModelCardHelper.metrics_report "scvi.hub.HubModelCardHelper.metrics_report")                               |     |
| [`model_parent_module`](#scvi.hub.HubModelCardHelper.model_parent_module "scvi.hub.HubModelCardHelper.model_parent_module")                |     |
| [`references`](#scvi.hub.HubModelCardHelper.references "scvi.hub.HubModelCardHelper.references")                                           |     |
| [`training_code_url`](#scvi.hub.HubModelCardHelper.training_code_url "scvi.hub.HubModelCardHelper.training_code_url")                      |     |
| [`training_data_url`](#scvi.hub.HubModelCardHelper.training_data_url "scvi.hub.HubModelCardHelper.training_data_url")                      |     |
| [`license_info`](#scvi.hub.HubModelCardHelper.license_info "scvi.hub.HubModelCardHelper.license_info")                                     |     |
| [`model_cls_name`](#scvi.hub.HubModelCardHelper.model_cls_name "scvi.hub.HubModelCardHelper.model_cls_name")                               |     |
| [`model_init_params`](#scvi.hub.HubModelCardHelper.model_init_params "scvi.hub.HubModelCardHelper.model_init_params")                      |     |
| [`model_setup_anndata_args`](#scvi.hub.HubModelCardHelper.model_setup_anndata_args "scvi.hub.HubModelCardHelper.model_setup_anndata_args") |     |
| [`model_summary_stats`](#scvi.hub.HubModelCardHelper.model_summary_stats "scvi.hub.HubModelCardHelper.model_summary_stats")                |     |
| [`model_data_registry`](#scvi.hub.HubModelCardHelper.model_data_registry "scvi.hub.HubModelCardHelper.model_data_registry")                |     |
| [`scvi_version`](#scvi.hub.HubModelCardHelper.scvi_version "scvi.hub.HubModelCardHelper.scvi_version")                                     |     |
| [`anndata_version`](#scvi.hub.HubModelCardHelper.anndata_version "scvi.hub.HubModelCardHelper.anndata_version")                            |     |
| [`data_modalities`](#scvi.hub.HubModelCardHelper.data_modalities "scvi.hub.HubModelCardHelper.data_modalities")                            |     |
| [`tissues`](#scvi.hub.HubModelCardHelper.tissues "scvi.hub.HubModelCardHelper.tissues")                                                    |     |

## Methods table

|                                                                                                                                   |                                                              |
|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| [`from_dir`](#scvi.hub.HubModelCardHelper.from_dir "scvi.hub.HubModelCardHelper.from_dir")(local_dir, license_info, ...\[, ...\]) | Create a `HubModelCardHelper` object from a local directory. |

## Attributes

HubModelCardHelper.data_is_annotated: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L194-L194)

<!-- -->

HubModelCardHelper.data_is_minified: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L195-L195)

<!-- -->

HubModelCardHelper.description: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'To be added...'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L199-L199)

<!-- -->

HubModelCardHelper.metrics_report: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L201-L201)

<!-- -->

HubModelCardHelper.model_parent_module: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'scvi.model'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L198-L198)

<!-- -->

HubModelCardHelper.references: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'To be added...'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L200-L200)

<!-- -->

HubModelCardHelper.training_code_url: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L197-L197)

<!-- -->

HubModelCardHelper.training_data_url: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L196-L196)

<!-- -->

HubModelCardHelper.license_info: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubModelCardHelper.model_cls_name: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubModelCardHelper.model_init_params: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

HubModelCardHelper.model_setup_anndata_args: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

HubModelCardHelper.model_summary_stats: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

HubModelCardHelper.model_data_registry: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

HubModelCardHelper.scvi_version: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubModelCardHelper.anndata_version: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

HubModelCardHelper.data_modalities: [list](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]

<!-- -->

HubModelCardHelper.tissues: [list](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]

## Methods

classmethod HubModelCardHelper.from_dir(*local_dir*, *license_info*, *anndata_version*, *metrics_report=None*, *data_is_minified=None*, *map_location='cpu'*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_metadata.py#L211-L280)
Create a `HubModelCardHelper` object from a local directory.

Parameters:
**local_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The local directory containing the model files.

**license_info** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The license information for the model.

**anndata_version** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The version of anndata used during model training.

**metrics_report** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Path to the json with stored metrics report.

**data_is_minified** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Whether the training data uploaded with the model has been minified.

**map_location** [`device`](https://docs.pytorch.org/docs/master/tensor_attributes.html#torch.device "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'cpu'`)
The device to map model tensors to, passed into [`load()`](https://docs.pytorch.org/docs/master/generated/torch.load.html#torch.load "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**kwargs**
Additional keyword arguments to pass to the HubModelCardHelper initializer.
