# anndata.io.update

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.update.html

anndata.io.update(*f*, *adata*, *use*, ***, *dataset_kwargs=mappingproxy({})*, *compat=WriteCompat.V0_13*, *validate_store_attributes=mappingproxy({})*, *validate_toplevel=True*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/utils.py#L168-L247)

Write only the parts of `adata` referenced by `use` into the existing anndata group `f`.

Parameters:**f**[`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group)

An on-disk storage.

**adata**[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)

The [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) object.

**use**[`AdRef`](https://anndata.scverse.org/generated/anndata.acc.AdRef.html#anndata.acc.AdRef) | [`RefAcc`](https://anndata.scverse.org/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc) | [`MapAcc`](https://anndata.scverse.org/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc) | [`AdAcc`](https://anndata.scverse.org/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc) | [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[`AdRef`](https://anndata.scverse.org/generated/anndata.acc.AdRef.html#anndata.acc.AdRef) | [`RefAcc`](https://anndata.scverse.org/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc) | [`MapAcc`](https://anndata.scverse.org/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc) | [`AdAcc`](https://anndata.scverse.org/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc)]

Accessors for the parts that should be written to disk.

**dataset_kwargs**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

Keyword arguments to pass to the stores dataset creation function. E.g. for zarr this would be `chunks`, `compressor`.

**compat**[`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat) | [`WriteCompatStr`](https://anndata.scverse.org/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr) | [`WriteFeatures`](https://anndata.scverse.org/generated/anndata.WriteFeatures.html#anndata.WriteFeatures)

Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat).

**validate_store_attributes**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`type`](https://docs.python.org/3/builtins/functions.html#type), [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]

Attributes that a valid on-disk store must have. These will be verified prior to writing and writing will abort if the on-disk attributes do not match the ones passed here. This is mostly useful for libraries implementing custom on-disk formats on top of anndata, end users should use the default.

For each type, a dictionary of attributes is specified, e.g. `{AnnData:{"encoding-type":"anndata"}}`.

**validate_toplevel**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether to validate the attributes of the top-level store. If the calling function has already performed validation, this can be set to `False`.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)
