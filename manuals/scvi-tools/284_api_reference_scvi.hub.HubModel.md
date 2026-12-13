# scvi.hub.HubModel

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html

# scvi.hub.HubModel

class scvi.hub.HubModel(*local_dir*, *repo_name=None*, *metadata=None*, *model_card=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L64-L649)
Wrapper for [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass") backed by HuggingFace Hub.

Parameters:
**repo_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
ID of the huggingface repo where this model is uploaded

**local_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Local directory where the data and pre-trained model reside.

**metadata** [`HubMetadata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata "scvi.hub._metadata.HubMetadata") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Either an instance of [`HubMetadata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata "scvi.hub.HubMetadata") that contains the required metadata for this model, or a path to a file on disk where this metadata can be read from.

**model_card** [`HubModelCardHelper`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html#scvi.hub.HubModelCardHelper "scvi.hub._metadata.HubModelCardHelper") \| [`ModelCard`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/cards#huggingface_hub.ModelCard "(in huggingface_hub main)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The model card for this pre-trained model. Model card is a Markdown file that describes the pre-trained model/data and is displayed on HuggingFace. This can be either an instance of [`ModelCard`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/cards#huggingface_hub.ModelCard "(in huggingface_hub main)") or an instance of [`HubModelCardHelper`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html#scvi.hub.HubModelCardHelper "scvi.hub.HubModelCardHelper") that wraps the model card or a path to a file on disk where the model card can be read from.

Notes

See further usage examples in the following tutorials:

1.  [Using scvi-hub to download pretrained scvi-tools models](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_intro_and_download.html)

2.  [Using scvi-hub to upload pretrained scvi-tools models](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_upload_and_large_files.html)

## Attributes table

|                                                                                                            |                                                                  |
|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| [`adata`](#scvi.hub.HubModel.adata "scvi.hub.HubModel.adata")                                              | Returns the data for this model.                                 |
| [`large_training_adata`](#scvi.hub.HubModel.large_training_adata "scvi.hub.HubModel.large_training_adata") | Returns the training data for this model.                        |
| [`local_dir`](#scvi.hub.HubModel.local_dir "scvi.hub.HubModel.local_dir")                                  | The local directory where the data and pre-trained model reside. |
| [`metadata`](#scvi.hub.HubModel.metadata "scvi.hub.HubModel.metadata")                                     | The metadata for this model.                                     |
| [`model`](#scvi.hub.HubModel.model "scvi.hub.HubModel.model")                                              | Returns the model object for this hub model.                     |
| [`model_card`](#scvi.hub.HubModel.model_card "scvi.hub.HubModel.model_card")                               | The model card for this model.                                   |
| [`repo_name`](#scvi.hub.HubModel.repo_name "scvi.hub.HubModel.repo_name")                                  | The local directory where the data and pre-trained model reside. |

## Methods table

|                                                                                                                                               |                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`load_model`](#scvi.hub.HubModel.load_model "scvi.hub.HubModel.load_model")(\[adata, accelerator, device\])                                  | Loads the model.                                                                   |
| [`pull_from_huggingface_hub`](#scvi.hub.HubModel.pull_from_huggingface_hub "scvi.hub.HubModel.pull_from_huggingface_hub")(repo_name\[, ...\]) | Download the given model repo from huggingface.                                    |
| [`pull_from_s3`](#scvi.hub.HubModel.pull_from_s3 "scvi.hub.HubModel.pull_from_s3")(s3_bucket, s3_path\[, ...\])                               | Download a [`HubModel`](#scvi.hub.HubModel "scvi.hub.HubModel") from an S3 bucket. |
| [`push_to_huggingface_hub`](#scvi.hub.HubModel.push_to_huggingface_hub "scvi.hub.HubModel.push_to_huggingface_hub")(repo_name\[, ...\])       | Push this model to huggingface.                                                    |
| [`push_to_s3`](#scvi.hub.HubModel.push_to_s3 "scvi.hub.HubModel.push_to_s3")(s3_bucket, s3_path\[, push_anndata\])                            | Upload the [`HubModel`](#scvi.hub.HubModel "scvi.hub.HubModel") to an S3 bucket.   |
| [`read_adata`](#scvi.hub.HubModel.read_adata "scvi.hub.HubModel.read_adata")()                                                                | Reads the data from disk (`self._adata_path`).                                     |
| [`read_large_training_adata`](#scvi.hub.HubModel.read_large_training_adata "scvi.hub.HubModel.read_large_training_adata")()                   | Downloads the large training adata.                                                |
| [`read_mudata`](#scvi.hub.HubModel.read_mudata "scvi.hub.HubModel.read_mudata")()                                                             | Reads the data from disk (`self._mudata_path`).                                    |
| [`save`](#scvi.hub.HubModel.save "scvi.hub.HubModel.save")(\[overwrite\])                                                                     | Save the model card and metadata to the model directory.                           |

## Attributes

HubModel.adata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L496-L505)
Returns the data for this model.

If the data has not been loaded yet, this will call [`read_adata()`](#scvi.hub.HubModel.read_adata "scvi.hub.HubModel.read_adata"). Otherwise, it will simply return the loaded data.

<!-- -->

HubModel.large_training_adata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L507-L517)
Returns the training data for this model.

If the data has not been loaded yet, this will call [`read_large_training_adata()`](#scvi.hub.HubModel.read_large_training_adata "scvi.hub.HubModel.read_large_training_adata"), which will attempt to download from the source url. Otherwise, it will simply return the loaded data.

<!-- -->

HubModel.local_dir[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L465-L468)
The local directory where the data and pre-trained model reside.

<!-- -->

HubModel.metadata[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L475-L478)
The metadata for this model.

<!-- -->

HubModel.model[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L485-L494)
Returns the model object for this hub model.

If the model has not been loaded yet, this will call [`load_model()`](#scvi.hub.HubModel.load_model "scvi.hub.HubModel.load_model"). Otherwise, it will simply return the loaded model.

<!-- -->

HubModel.model_card[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L480-L483)
The model card for this model.

<!-- -->

HubModel.repo_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L470-L473)
The local directory where the data and pre-trained model reside.

## Methods

HubModel.load_model(*adata=None*, *accelerator='auto'*, *device='auto'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L519-L569)
Loads the model.

Parameters:
**adata** anndata.AnnData \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The data to load the model with, if not None. If None, we’ll try to load the model using the data at `self._adata_path`. If that file does not exist, we’ll try to load the model using [`large_training_adata()`](#scvi.hub.HubModel.large_training_adata "scvi.hub.HubModel.large_training_adata"). If that does not exist either, we’ll error out.

**%(param_accelerator)s**

**%(param_device)s**

<!-- -->

classmethod HubModel.pull_from_huggingface_hub(*repo_name*, *cache_dir=None*, *revision=None*, *pull_anndata=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L269-L321)
Download the given model repo from huggingface.

The model, its card, data, metadata are downloaded to a cached location on the disk selected by huggingface and an instance of this class is created with that info and returned.

Parameters:
**repo_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
ID of the huggingface repo where this model needs to be uploaded

**cache_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The directory where the downloaded model artifacts will be cached

**revision** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The revision to pull from the repo. This can be a branch name, a tag, or a full-length commit hash. If None, the default (latest) revision is pulled.

**pull_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to pull the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object associated with the model. If `True` but the file does not exist, it will fail silently.

**kwargs**
Additional keyword arguments to pass to [`snapshot_download()`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/file_download#huggingface_hub.snapshot_download "(in huggingface_hub main)").

<!-- -->

classmethod HubModel.pull_from_s3(*s3_bucket*, *s3_path*, *pull_anndata=True*, *cache_dir=None*, *unsigned=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L376-L446)
Download a [`HubModel`](#scvi.hub.HubModel "scvi.hub.HubModel") from an S3 bucket.

Requires [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) to be installed.

Parameters:
**s3_bucket** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The S3 bucket from which to download the model.

**s3_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The S3 path to the saved model.

**pull_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to pull the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object associated with the model.

**cache_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The directory where the downloaded model files will be cached. Defaults to a temporary directory created with [`tempfile.mkdtemp()`](https://docs.python.org/3/library/tempfile.html#tempfile.mkdtemp "(in Python v3.15)").

**unsigned** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use unsigned requests. If `True` and `config` is passed in `kwargs`, `config` will be overwritten.

**\*\*kwargs**
Keyword arguments passed into `boto3.client`.

Return type:
[`HubModel`](#scvi.hub.HubModel "scvi.hub._model.HubModel")

Returns:
The pretrained model specified by the given S3 bucket and path.

<!-- -->

HubModel.push_to_huggingface_hub(*repo_name*, *repo_token=None*, *repo_create=False*, *repo_create_kwargs=None*, *collection_name=None*, *push_anndata=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L158-L267)
Push this model to huggingface.

If the dataset is too large to upload to huggingface, this will raise an exception, prompting the user to upload the data elsewhere. Otherwise, the data, model card, and metadata are all uploaded to the given model repo.

Parameters:
**repo_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
ID of the huggingface repo where this model needs to be uploaded

**repo_token** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
huggingface API token with write permissions. If None, uses the token from the HuggingFace cache or HF_TOKEN environment variable.

**repo_create** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to create the repo

**repo_create_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`create_repo()`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/hf_api#huggingface_hub.HfApi.create_repo "(in huggingface_hub main)") if `repo_create=True`.

**collection_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The name of the collection to which the model belongs.

**push_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to push the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object associated with the model.

**\*\*kwargs**
Additional keyword arguments passed into [`upload_file()`](https://huggingface.co/docs/huggingface_hub/main/en/package_reference/hf_api#huggingface_hub.HfApi.upload_file "(in huggingface_hub main)").

<!-- -->

HubModel.push_to_s3(*s3_bucket*, *s3_path*, *push_anndata=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L323-L374)
Upload the [`HubModel`](#scvi.hub.HubModel "scvi.hub.HubModel") to an S3 bucket.

Requires [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) to be installed.

Parameters:
**s3_bucket** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The S3 bucket to which to upload the model.

**s3_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
The S3 path where the model will be saved.

**push_anndata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to push the [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object associated with the model.

**\*\*kwargs**
Keyword arguments passed into `boto3.client`.

<!-- -->

HubModel.read_adata()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L571-L583)
Reads the data from disk (`self._adata_path`).

Reads if it exists. Otherwise, this is a no-op.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

HubModel.read_large_training_adata()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L596-L649)
Downloads the large training adata.

If it exists, then load it into memory. Otherwise, this is a no-op.

Notes

The large training data url can be a cellxgene explorer session url. However, it cannot be a self-hosted session. In other words, it must be from the cellxgene portal (<https://cellxgene.cziscience.com/>).

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

HubModel.read_mudata()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L585-L594)
Reads the data from disk (`self._mudata_path`).

Reads if it exists. Otherwise, this is a no-op.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

HubModel.save(*overwrite=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/hub/_model.py#L140-L156)
Save the model card and metadata to the model directory.

Parameters:
**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to overwrite existing files.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
