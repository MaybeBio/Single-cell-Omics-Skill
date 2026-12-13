# scvi.data.AnnTorchDataset

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html

# scvi.data.AnnTorchDataset

class scvi.data.AnnTorchDataset(*adata_manager*, *getitem_tensors=None*, *load_sparse_tensor=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_anntorchdataset.py#L36-L174)
Extension of [`Dataset`](https://docs.pytorch.org/docs/master/data.html#torch.utils.data.Dataset "(in PyTorch main (2.13.0a0+git7e49a76 ))") for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") objects.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
[`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object with a registered AnnData object.

**getitem_tensors** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Specifies the keys in the data registry (`adata_manager.data_registry`) to return in `__getitem__`. One of the following:

- `dict`: Keys correspond to keys in the data registry and values correspond to the desired [`dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)") of the returned data.

- `list`: Elements correspond to keys in the data registry. Continuous data will be returned as [`float32`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.float32 "(in NumPy v2.5)") and discrete data will be returned as [`int64`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.int64 "(in NumPy v2.5)").

- `None`: All registered data will be returned. Continuous data will be returned as [`float32`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.float32 "(in NumPy v2.5)") and discrete data will be returned as [`int64`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.int64 "(in NumPy v2.5)").

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads data with sparse CSR or CSC layout as a [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

## Attributes table

|                                                                                                             |                                                                                                                                                                      |
|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`data`](#scvi.data.AnnTorchDataset.data "scvi.data.AnnTorchDataset.data")                                  | Dictionary of data tensors.                                                                                                                                          |
| [`keys_and_dtypes`](#scvi.data.AnnTorchDataset.keys_and_dtypes "scvi.data.AnnTorchDataset.keys_and_dtypes") | Keys and corresponding [`dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)") of data to fetch in `__getitem__`. |
| [`registered_keys`](#scvi.data.AnnTorchDataset.registered_keys "scvi.data.AnnTorchDataset.registered_keys") | Keys in the data registry.                                                                                                                                           |

## Methods table

## Attributes

AnnTorchDataset.data[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_anntorchdataset.py#L107-L119)
Dictionary of data tensors.

First time this is accessed, data is fetched from the underlying [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") object. Subsequent accesses will return the cached dictionary.

<!-- -->

AnnTorchDataset.keys_and_dtypes[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_anntorchdataset.py#L79-L105)
Keys and corresponding [`dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)") of data to fetch in `__getitem__`.

<!-- -->

AnnTorchDataset.registered_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_anntorchdataset.py#L74-L77)
Keys in the data registry.

## Methods
