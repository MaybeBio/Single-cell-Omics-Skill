# anndata.types.SupportsArrayApiBase

> Source: https://anndata.scverse.org/en/stable/generated/anndata.types.SupportsArrayApiBase.html

classanndata.types.SupportsArrayApiBase(**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/types.py#L42-L82)

The part of the array API standard’s array object that we rely on.

The attributes are read-only, since implementations such as [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray) expose them as properties.

[https://data-apis.org/array-api/latest/API_specification/array_object.html](https://data-apis.org/array-api/latest/API_specification/array_object.html)

Attributes

| device |  |
|--------|--|
| dtype |  |
| ndim |  |
| shape |  |
| size |  |

Methods

| __getitem__(k, /) | Seearray_api.array.__getitem__(). |
|-------------------|-----------------------------------|
| to_device(device, /, *[, stream]) |  |
