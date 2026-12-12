# anndata.experimental.Write

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.Write.html

classanndata.experimental.Write[*RWAble:[RWAble](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)*](**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L123-L147)

Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

Methods

__call__(*f*, *k*, *v*, */*, ***, *dataset_kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L125-L147)

Low-level writing function for an element.

Parameters:**f**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

The store to which `elem` should be written.

**k**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

The key to read in from the group.

**v**`RWAble`

The element to write out.

**dataset_kwargs**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

Keyword arguments to be passed to a library-level io function, like `chunks` for [`zarr`](https://zarr.readthedocs.io/en/stable/api/zarr/#zarr).

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)
