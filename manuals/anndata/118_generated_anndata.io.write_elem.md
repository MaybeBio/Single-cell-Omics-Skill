# anndata.io.write_elem

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.write_elem.html

anndata.io.write_elem(*store*, *k*, *elem*, ***, *dataset_kwargs=mappingproxy({})*, *compat=WriteCompat.V0_13*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/specs/registry.py#L594-L624)

Write an element to a storage group using anndata encoding.

Parameters:**store**[`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group)

The group to write to.

**k**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

The key to write into the group. If the group is the root, set `k` to `"/"` to write directly into it. Passing an absolute path referring to a direct child of the group is also allowed.

**elem**[`RWAble`](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)

The element to write. Typically an in-memory object, e.g. an AnnData, pandas dataframe, scipy sparse matrix, etc.

**dataset_kwargs**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

Keyword arguments to pass to the stores dataset creation function. E.g. for zarr this would be `chunks`, `compressor`.

**compat**[`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat) | [`WriteCompatStr`](https://anndata.scverse.org/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr) | [`WriteFeatures`](https://anndata.scverse.org/generated/anndata.WriteFeatures.html#anndata.WriteFeatures)

Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat).

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)
