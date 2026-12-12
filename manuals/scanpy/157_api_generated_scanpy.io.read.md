# scanpy.io.read

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read.html

scanpy.io.read(*filename*, *backed=None*, *\**, *sheet=None*, *ext=None*, *delimiter=None*, *first_column_names=False*, *backup_url=None*, *cache=False*, *cache_compression=sc.settings.cache_compression*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/io/_read.py#L73-L158)  
Read file and return [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object.

To speed up reading, consider passing `cache=True`, which creates an hdf5 cache file.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
If the filename has no file extension, it is interpreted as a key for generating a filename via `sc.settings.writedir / (filename + sc.settings.file_format_data)`. This is the same behavior as in `sc.read(filename, ...)`.

**backed** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'r'`, `'r+'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `'r'`, load [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") in `backed` mode instead of fully loading it into memory (`memory` mode). If you want to modify backed attributes of the AnnData object, you need to choose `'r+'`.

**sheet** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of sheet/table in hdf5 or Excel file.

**ext** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Extension that indicates the file type. If `None`, uses extension of filename.

**delimiter** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Delimiter that separates data within text file. If `None`, will split at arbitrary number of white spaces, which is different from enforcing splitting at any single white space `' '`.

**first_column_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Assume the first column stores row names. This is only necessary if these are not strings: strings in the first column are automatically assumed to be row names.

**backup_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Retrieve the file from an URL if not present on disk.

**cache** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `False`, read from source, if `True`, read from fast ‘h5ad’ cache.

**cache_compression** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gzip'`, `'lzf'`\] \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `sc.settings.cache_compression`)  
See the h5py [Filter pipeline](https://docs.h5py.org/en/stable/high/dataset.html#dataset-compression "(in h5py v3.16)"). (Default: `settings.cache_compression`)

**kwargs**  
Parameters passed to the underlying function.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
An [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object
