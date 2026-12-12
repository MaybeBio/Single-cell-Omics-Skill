# anndata.experimental.ReadCallback

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.ReadCallback.html

classanndata.experimental.ReadCallback[*S:[StorageType](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)*, *RWAble:[RWAble](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)*](**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L150-L179)

Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

Methods

__call__(*read_func*, *elem_name*, *elem*, */*, ***, *iospec*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L152-L179)

Callback used in [`anndata.experimental.read_dispatched()`](https://anndata.scverse.org/generated/anndata.experimental.read_dispatched.html#anndata.experimental.read_dispatched) to customize reading an element from a store.

Parameters:**read_func**[`Read`](https://anndata.scverse.org/generated/anndata.experimental.Read.html#anndata.experimental.Read)[`S`, `RWAble`]

[`anndata.io.read_elem()`](https://anndata.scverse.org/generated/anndata.io.read_elem.html#anndata.io.read_elem) function to call to read the current element given the `iospec`.

**elem_name**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

The key to read in from the group.

**elem**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

The element to read from.

**iospec**[`IOSpec`](https://anndata.scverse.org/generated/anndata.experimental.IOSpec.html#anndata.experimental.IOSpec)

Internal AnnData encoding specification for the element.

Return type:

`RWAble`

Returns:

The element read from the store.
