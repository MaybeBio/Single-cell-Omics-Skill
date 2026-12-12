# anndata.io.read_zarr

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_zarr.html

anndata.io.read_zarr(*store*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/zarr.py#L184-L239)

Read from a hierarchical Zarr array store.

Parameters:**store**[`StoreLike`](https://zarr.readthedocs.io/en/stable/api/zarr/storage/#zarr.storage.StoreLike) | [`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group)

The filename, a [`MutableMapping`](https://docs.python.org/3/library/typing.html#typing.MutableMapping), or a Zarr storage class.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
