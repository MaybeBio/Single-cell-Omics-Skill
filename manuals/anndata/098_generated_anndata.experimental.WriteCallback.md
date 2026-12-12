# anndata.experimental.WriteCallback

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.WriteCallback.html

classanndata.experimental.WriteCallback[*RWAble:[RWAble](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)*](**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L182-L213)

Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

Methods

__call__(*write_func*, *store*, *elem_name*, *elem*, */*, ***, *iospec*, *dataset_kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L184-L213)

Callback used in [`anndata.experimental.write_dispatched()`](https://anndata.scverse.org/generated/anndata.experimental.write_dispatched.html#anndata.experimental.write_dispatched) to customize writing an element to a store.

Parameters:**write_func**[`Write`](https://anndata.scverse.org/generated/anndata.experimental.Write.html#anndata.experimental.Write)[`RWAble`]

[`anndata.io.write_elem()`](https://anndata.scverse.org/generated/anndata.io.write_elem.html#anndata.io.write_elem) function to call to read the current element given the `iospec`.

**store**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

The store to which `elem` should be written.

**elem_name**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

The key to write out to the group.

**elem**`RWAble`

The element to write out.

**iospec**[`IOSpec`](https://anndata.scverse.org/generated/anndata.experimental.IOSpec.html#anndata.experimental.IOSpec)

Internal AnnData encoding specification for the element.

**dataset_kwargs**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

Keyword arguments to be passed to a library-level io function, like `chunks` for [`zarr`](https://zarr.readthedocs.io/en/stable/api/zarr/#zarr).

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)
