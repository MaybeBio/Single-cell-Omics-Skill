# anndata.experimental.write_dispatched

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.write_dispatched.html

anndata.experimental.write_dispatched(*store*, *key*, *elem*, *callback*, ***, *dataset_kwargs=mappingproxy({})*, *compat=WriteCompat.V0_13*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/_dispatch_io.py#L46-L81)

Write elem to store, recursively calling callback at each sub-element.

Parameters:**store**[`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group)

Storage container to be written to.

**key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Key to write element to. To write to the root group, use “/”.

**elem**[`RWAble`](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)

The element to write. Probably an AnnData.

**callback**[`WriteCallback`](https://anndata.scverse.org/generated/anndata.experimental.WriteCallback.html#anndata.experimental.WriteCallback)

Function called when writing each element.

**dataset_kwargs**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

Keyword arguments to pass to the dataset creation function.

**compat**[`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat) | [`WriteCompatStr`](https://anndata.scverse.org/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr) | [`WriteFeatures`](https://anndata.scverse.org/generated/anndata.WriteFeatures.html#anndata.WriteFeatures)

Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat).

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

See also

[Dask + Zarr, but Remote!](https://anndata.scverse.org/tutorials/notebooks/%7Bread%2Cwrite%7D_dispatched.html)
