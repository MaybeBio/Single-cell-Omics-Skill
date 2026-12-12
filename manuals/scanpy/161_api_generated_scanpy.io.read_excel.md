# scanpy.io.read_excel

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_excel.html

scanpy.io.read_excel(*filename*, *sheet*, *dtype='float32'*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/anndata/_io/read.py#L62-L95)  
Read `.xlsx` (Excel) file.

Assumes that the first columns stores the row names and the first row the column names.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
File name to read from.

**sheet** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")  
Name of sheet in Excel file.

**dtype** [`DTypeLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.DTypeLike "(in NumPy v2.5)") (default: `'float32'`)  
Numpy data type.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")
