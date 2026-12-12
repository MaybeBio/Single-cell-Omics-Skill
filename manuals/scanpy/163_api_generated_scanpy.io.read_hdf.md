# scanpy.io.read_hdf

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_hdf.html

scanpy.io.read_hdf(*filename*, *key*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/anndata/_io/read.py#L123-L154)  
Read `.h5` (hdf5) file.

Note: Also looks for fields `row_names` and `col_names`.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Filename of data file.

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Name of dataset in the file.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")
