# scanpy.io.read_mtx

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_mtx.html

scanpy.io.read_mtx(*filename*, *dtype='float32'*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/anndata/_io/read.py#L344-L366)  
Read `.mtx` file.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The filename.

**dtype** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'float32'`)  
Numpy data type.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")
