# anndata.experimental.read_dispatched

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.read_dispatched.html

anndata.experimental.read_dispatched(*elem*, *callback*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/_dispatch_io.py#L23-L43)

Read elem, calling the callback at each sub-element.

Parameters:**elem**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

Storage container (e.g. `h5py.Group`, `zarr.Group`). This must have anndata element specifications.

**callback**[`ReadCallback`](https://anndata.scverse.org/generated/anndata.experimental.ReadCallback.html#anndata.experimental.ReadCallback) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Function to call at each anndata encoded element.

Return type:

[`RWAble`](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)

See also

[Dask + Zarr, but Remote!](https://anndata.scverse.org/tutorials/notebooks/%7Bread%2Cwrite%7D_dispatched.html)
