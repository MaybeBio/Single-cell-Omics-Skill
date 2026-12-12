# anndata.experimental.concat_on_disk

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.concat_on_disk.html

anndata.experimental.concat_on_disk(*in_files*, *out_file*, ***, *max_loaded_elems=100000000*, *axis=0*, *join='inner'*, *merge=None*, *uns_merge=None*, *label=None*, *keys=None*, *index_unique=None*, *fill_value=None*, *pairwise=False*, *compat=None*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/merge.py#L537-L740)

Concatenates multiple AnnData objects along a specified axis using their corresponding stores or paths, and writes the resulting AnnData object to a target location on disk.

Unlike [`anndata.concat()`](https://anndata.scverse.org/generated/anndata.concat.html#anndata.concat), this method does not require loading the input AnnData objects into memory, making it a memory-efficient alternative for large datasets. The resulting object written to disk should be equivalent to the concatenation of the loaded AnnData objects using [`anndata.concat()`](https://anndata.scverse.org/generated/anndata.concat.html#anndata.concat).

To adjust the maximum amount of data loaded in memory; for sparse arrays use the max_loaded_elems argument; for dense arrays see the Dask documentation, as the Dask concatenation function is used to concatenate dense arrays in this function

Parameters:**in_files**[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection)[[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Store`](https://zarr.readthedocs.io/en/stable/api/zarr/abc/store/#zarr.abc.store.Store) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group) | [`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group)] | [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Store`](https://zarr.readthedocs.io/en/stable/api/zarr/abc/store/#zarr.abc.store.Store) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group) | [`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group)]

The corresponding stores or paths of AnnData objects to be concatenated. If a Mapping is passed, keys are used for the `keys` argument and values are concatenated.

**out_file**[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Store`](https://zarr.readthedocs.io/en/stable/api/zarr/abc/store/#zarr.abc.store.Store) | [`Group`](https://docs.h5py.org/en/latest/high/group.html#h5py.Group) | [`Group`](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group)

The target path or store to write the result in.

**max_loaded_elems**[`int`](https://docs.python.org/3/builtins/functions.html#int)

The maximum number of elements to load in memory when concatenating sparse arrays. Note that this number also includes the empty entries. Set to 100m by default meaning roughly 400mb will be loaded to memory simultaneously.

**axis**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'obs'`, `0`, `'var'`, `1`]

Which axis to concatenate along.

**join**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'inner'`, `'outer'`]

How to align values when concatenating. If `"outer"`, the union of the other axis is taken. If `"inner"`, the intersection. See [concatenation](https://anndata.scverse.org/tutorials/concatenation.html) for more.

**merge**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'same'`, `'unique'`, `'first'`, `'only'`] | [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection)[[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)]], [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)] | [`None`](https://docs.python.org/3/builtins/constants.html#None)

How elements not aligned to the axis being concatenated along are selected. Currently implemented strategies include:

- `None`: No elements are kept.
- `"same"`: Elements that are the same in each of the objects.
- `"unique"`: Elements for which there is only one possible value.
- `"first"`: The first element seen at each from each position.
- `"only"`: Elements that show up in only one of the objects.

**uns_merge**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'same'`, `'unique'`, `'first'`, `'only'`] | [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable)[[[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection)[[`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)]], [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)] | [`None`](https://docs.python.org/3/builtins/constants.html#None)

How the elements of `.uns` are selected. Uses the same set of strategies as the `merge` argument, except applied recursively.

**label**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Column in axis annotation (i.e. `.obs` or `.var`) to place batch information in. If it’s None, no column is added.

**keys**[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Names for each object being added. These values are used for column values for `label` or appended to the index if `index_unique` is not `None`. Defaults to incrementing integer labels.

**index_unique**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Whether to make the index unique by using the keys. If provided, this is the delimiter between `"{orig_idx}{index_unique}{key}"`. When `None`, the original indices are kept.

**fill_value**[`Scalar`](https://pandas.pydata.org/docs/reference/aliases.html#pandas.api.typing.aliases.Scalar) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

When `join="outer"`, this is the value that will be used to fill the introduced indices. By default, sparse arrays are padded with zeros, while dense arrays and DataFrames are padded with missing values.

**pairwise**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether pairwise elements along the concatenated dimension should be included. This is False by default, since the resulting arrays are often not meaningful, and raises [`NotImplementedError`](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError) when True. If you are interested in this feature, please open an issue.

**compat**[`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat) | [`WriteCompatStr`](https://anndata.scverse.org/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr) | [`WriteFeatures`](https://anndata.scverse.org/generated/anndata.WriteFeatures.html#anndata.WriteFeatures) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat). By default, [`DEFAULT`](https://anndata.scverse.org/generated/anndata.WriteCompat.html#anndata.WriteCompat.DEFAULT) is used, with [`INDEXED_KEYS`](https://anndata.scverse.org/generated/anndata.WriteFeatures.html#anndata.WriteFeatures.INDEXED_KEYS) if any input uses indexed keys.

Return type:

[`None`](https://docs.python.org/3/builtins/constants.html#None)

Notes

Warning

If you use `join='outer'` this fills 0s for sparse data when variables are absent in a batch. Use this with care. Dense data is filled with `NaN`.

Examples

See [`anndata.concat()`](https://anndata.scverse.org/generated/anndata.concat.html#anndata.concat) for the semantics. The following examples highlight the differences this function has.

First, let’s get some “big” datasets with a compatible `var` axis:

```
>>> import pooch
>>> import scanpy as sc
>>> base_url = "https://datasets.cellxgene.cziscience.com"
>>> # To update hashes: pooch.retrieve(url, known_hash=None) prints the new hash
>>> def get_cellxgene_data(id_: str, hash_: str):
...     return pooch.retrieve(
...         f"{base_url}/{id_}.h5ad",
...         known_hash=hash_,
...         fname=f"{id_}.h5ad",
...         path=sc.settings.datasetdir,
...     )
>>> path_b_cells = get_cellxgene_data(
...     'a93eab58-3d82-4b61-8a2f-d7666dcdb7c4',
...     'sha256:dac90fe2aa8b78aee2c1fc963104592f8eff7b873ca21d01a51a5e416734651c',
... )
>>> path_fetal = get_cellxgene_data(
...     'd170ff04-6da0-4156-a719-f8e1bbefbf53',
...     'sha256:d497eebca03533919877b6fc876e8c9d8ba063199ddc86dd9fbcb9d1d87a3622',
... )
```

Now we can concatenate them on-disk:

```
>>> import anndata as ad
>>> ad.experimental.concat_on_disk(
...     dict(b_cells=path_b_cells, fetal=path_fetal),
...     'merged.h5ad',
...     label='dataset',
... )
>>> adata = ad.read_h5ad('merged.h5ad', backed=True)
>>> adata.X
CSRDataset: backend hdf5, shape (490, 15585), data_dtype float32
>>> adata.obs['dataset'].value_counts()
dataset
fetal      344
b_cells    146
Name: count, dtype: int64
```
