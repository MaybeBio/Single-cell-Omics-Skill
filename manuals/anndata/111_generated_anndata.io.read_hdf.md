# anndata.io.read_hdf

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_hdf.html

anndata.io.read_hdf(*filename*, *key*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/read.py#L120-L151)

Read `.h5` (hdf5) file.

Note: Also looks for fields `row_names` and `col_names`.

Parameters:**filename**[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Filename of data file.

**key**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Name of dataset in the file.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
