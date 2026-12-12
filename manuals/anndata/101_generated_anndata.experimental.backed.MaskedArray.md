# anndata.experimental.backed.MaskedArray

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.MaskedArray.html

classanndata.experimental.backed.MaskedArray[*K:([Dataset](https://docs.h5py.org/en/latest/high/dataset.html#h5py.Dataset)|[AsTypeView](https://docs.h5py.org/en/latest/high/dataset.html#h5py.Dataset.astype),[Array](https://zarr.readthedocs.io/en/stable/api/zarr/array/#zarr.Array))*](*values*, *dtype_str*, *mask*, *base_path_or_zarr_group*, *elem_name*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/backed/_lazy_arrays.py#L132-L193)

Bases: [`BackendArray`](https://docs.xarray.dev/en/stable/generated/xarray.backends.BackendArray.html#xarray.backends.BackendArray)

A wrapper class meant to enable working with lazy masked data. We do not guarantee the stability of this API beyond that guaranteed by [`xarray.backends.BackendArray`](https://docs.xarray.dev/en/stable/generated/xarray.backends.BackendArray.html#xarray.backends.BackendArray).

Attributes

dtype[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/backed/_lazy_arrays.py#L184-L193)shape:[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int),...]base_path_or_zarr_group:[Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path)|[Group](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group)elem_name:[str](https://docs.python.org/3/builtins/stdtypes.html#str)
