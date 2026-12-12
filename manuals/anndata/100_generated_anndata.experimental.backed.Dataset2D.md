# anndata.experimental.backed.Dataset2D

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html

classanndata.experimental.backed.Dataset2D(*ds*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L42-L463)

Bases: [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable), XDataArray | Dataset2D]

A wrapper class meant to enable working with lazy dataframe data according to [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)’s internal API. This class ensures that “dataframe-invariants” are respected, namely that there is only one 1d dim and coord with the same name i.e., like a [`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame).

You should not have to initiate this class yourself. Setting an [`xarray.Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset) into a relevant part of the [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) object will attempt to wrap that object in this object, trying to enforce the “dataframe-invariants.”

Because xarray requires [`xarray.Dataset.coords`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.coords.html#xarray.Dataset.coords) to be in-memory, this class provides handling for an out-of-memory index via [`true_index`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.true_index). This feature is helpful for loading remote data faster where the index itself may not be initially useful for constructing the object e.g., cell ids.

Attributes

propertycolumns:[Index](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L294-L314)

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) internally looks for [`columns`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.columns.html#pandas.DataFrame.columns) so this ensures usability

Returns:

[`pandas.Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index) that represents the “columns.”

Setter accepts:

[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`object`](https://docs.python.org/3/builtins/functions.html#object)] | [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index)

propertyds:[Dataset](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L84-L87)

The underlying [`xarray.Dataset`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.html#xarray.Dataset).

propertydtypes:[Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[Hashable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable),[dtype](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype)][[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L402-L407)

Return a Mapping with the dtypes of the variables in the Dataset2D.

propertyiloc:[Dataset2DIlocIndexer](https://anndata.scverse.org/generated/anndata.experimental.Dataset2DIlocIndexer.html#anndata.experimental.Dataset2DIlocIndexer)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L205-L214)

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) internally looks for [`iloc`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iloc.html#pandas.DataFrame.iloc) so this ensures usability.

Returns:

Handler class for doing the iloc-style indexing using [`isel()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.isel.html#xarray.Dataset.isel).

propertyindex:[Index](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L148-L181)

A [`pandas.Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index) object corresponding to [`anndata.experimental.backed.Dataset2D.index_dim`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.index_dim).

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) internally looks for [`index`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.index.html#pandas.DataFrame.index) so this ensures usability.

Returns:

The index of the of the dataframe as resolved from [`coords`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.coords.html#xarray.Dataset.coords).

Setter accepts:

[`object`](https://docs.python.org/3/builtins/functions.html#object) | [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index) | [`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray)

propertyindex_dim:[str](https://docs.python.org/3/builtins/stdtypes.html#str)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L107-L116)

The underlying computational index i.e., the lone coordinate dimension.

propertyis_backed:[bool](https://docs.python.org/3/builtins/functions.html#bool)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L92-L105)

Check whether or not the object is backed, used to indicate if there are any in-memory objects. Must be externally set, defaults false.

propertyshape:[tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[int](https://docs.python.org/3/builtins/functions.html#int),[int](https://docs.python.org/3/builtins/functions.html#int)][[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L195-L203)

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) internally looks for [`shape`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.shape.html#pandas.DataFrame.shape) so this ensures usability.

Returns:

The (2D) shape of the dataframe resolved from [`sizes`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.sizes.html#xarray.Dataset.sizes).

propertytrue_index:[Index](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L188-L193)

[`true_xr_index`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.true_xr_index) as a [`pandas.Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index).

propertytrue_index_dim:[str](https://docs.python.org/3/builtins/stdtypes.html#str)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L118-L141)

Key of the “true” index.

Because xarray loads its coordinates/indexes in memory, we allow for signaling that a given variable, which is not a coordinate, is the “true” index.

For example, the true index may be cell names but loading these over an internet connection may not be desirable or necessary for most use cases such as getting a quick preview of the columns or loading only one column that isn’t the index.

This property is the key of said variable. The default is `index_dim` if this variable has not been set.

Setter accepts:

[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

propertytrue_xr_index:[DataArray](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L183-L186)

The index [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) is actually interested in e.g., cell names, for verification.

propertyxr_index:[DataArray](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L143-L146)

The coordinate of [`anndata.experimental.backed.Dataset2D.index_dim`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.index_dim)

Methods

__getitem__(*key*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L218-L249)

Get a column or a subset of columns.

Overloads:

- **key** ([`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable)) → [`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray)
- **key** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection)[[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable)]) → [`Dataset2D`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D)

Parameters:**key**[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)] | [`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable)]

A column name returns that column as an [`xarray.DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray), a collection of column names returns a [`Dataset2D`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D) with those columns. See [`xarray.Dataset.__getitem__()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.__getitem__.html#xarray.Dataset.__getitem__) for all supported keys.

__setitem__(*key*, *value*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L316-L379)

Setting can only be performed when the incoming value is “standalone” like [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray) to mimic pandas. One can also use the tuple setting style like `ds["foo"]=(ds.index_dim,value)` to set the value, although the index name must match. Similarly, one can use the [`xarray.DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray) but it must have the same (one and only one) dim name/coord name as [`index_dim`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.index_dim).

For supported setter values see [`xarray.Dataset.__setitem__()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.__setitem__.html#xarray.Dataset.__setitem__).

Parameters:**key**[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable)] | [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`object`](https://docs.python.org/3/builtins/functions.html#object)]

Name of the column to set.

**value**[`object`](https://docs.python.org/3/builtins/functions.html#object)

The column’s data, as described above.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

copy(*data=None*, ***, *deep=False*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L381-L394)

Return a copy of the Dataset2D object. See [`xarray.Dataset.copy()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.copy.html#xarray.Dataset.copy) for more information.

Return type:

[`Dataset2D`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D)

equals(*b*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L409-L416)

Thin wrapper around [`xarray.Dataset.equals()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.equals.html#xarray.Dataset.equals)

Return type:

[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

keys()[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L89-L90)Return type:

[`KeysView`](https://docs.python.org/3/library/collections.abc.html#collections.abc.KeysView)[[`Hashable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable)]

reindex(*index=None*, *axis=0*, *fill_value=nan*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L418-L458)

Reindex the current object against a new index.

Parameters:**index**[`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

The new index for reindexing, by default None

**axis**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`0`]

Provided for API consistency, should not be called over axis!=0, by default 0

**fill_value**[`Scalar`](https://pandas.pydata.org/docs/reference/aliases.html#pandas.api.typing.aliases.Scalar) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

The value with which to fill in via [`pandas.Series.reindex()`](https://pandas.pydata.org/docs/reference/api/pandas.Series.reindex.html#pandas.Series.reindex), by default np.nan

Return type:

[`Dataset2D`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D)

Returns:

Reindexed dataset.

to_memory(***, *copy=False*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/xarray.py#L251-L292)

Converts to [`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame). The index of the dataframe comes from [`true_index_dim`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.true_index_dim) if it differs from [`index_dim`](https://anndata.scverse.org/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D.index_dim).

Parameters:**copy**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Unused argument

Return type:

[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame)

Returns:

[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame) with index set accordingly.
