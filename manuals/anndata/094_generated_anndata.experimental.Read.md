# anndata.experimental.Read

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.Read.html

classanndata.experimental.Read[*S:[StorageType](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)*, *RWAble:[RWAble](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)*](**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L75-L88)

Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol)

Methods

__call__(*elem*, */*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_types.py#L77-L88)

Low-level reading function for an element.

Parameters:**elem**`S`

The element to read from.

Return type:

`RWAble`

Returns:

The element read from the store.
