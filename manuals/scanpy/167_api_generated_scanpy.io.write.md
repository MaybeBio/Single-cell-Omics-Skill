# scanpy.io.write

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.write.html

scanpy.io.write(*filename*, *adata*, *\**, *ext=None*, *convert_strings_to_categoricals=True*, *compression='gzip'*, *compression_opts=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/io/_write/__init__.py#L23-L99)  
Write [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") objects to file.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
If the filename has no file extension, it is interpreted as a key for generating a filename via `sc.settings.writedir / (filename + sc.settings.file_format_data)`. This is the same behavior as in [`read()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read.html#scanpy.io.read "scanpy.io.read").

**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**ext** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'h5ad'`, `'zarr'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'csv'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
File extension from which to infer file format. If `None`, defaults to `sc.settings.file_format_data`.

**convert_strings_to_categoricals** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If anndata supports it, setting this to `False` will avoid converting string columns to categorical arrays when writing.

**compression** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gzip'`, `'lzf'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'gzip'`)  
See {ref}\`h5py:dataset_compression\`.

**compression_opts** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
See {ref}\`h5py:dataset_compression\`.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
