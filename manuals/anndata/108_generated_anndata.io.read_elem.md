# anndata.io.read_elem

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_elem.html

anndata.io.read_elem(*elem*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/specs/registry.py#L497-L509)

Read an element from a store.

Assumes that the element is encoded using the anndata encoding. This function will determine the encoded type using the encoding metadata stored in elem’s attributes.

Parameters:**elem**[`StorageType`](https://anndata.scverse.org/generated/anndata.experimental.StorageType.html#anndata.experimental.StorageType)

The stored element.

Return type:

[`RWAble`](https://anndata.scverse.org/typing.html#anndata.typing.RWAble)
