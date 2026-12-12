# anndata.io.read_excel

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_excel.html

anndata.io.read_excel(*filename*, *sheet*, *dtype='float32'*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/read.py#L59-L92)

Read `.xlsx` (Excel) file.

Assumes that the first columns stores the row names and the first row the column names.

Parameters:**filename**[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

File name to read from.

**sheet**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`int`](https://docs.python.org/3/builtins/functions.html#int)

Name of sheet in Excel file.

**dtype**[`DTypeLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.DTypeLike)

Numpy data type.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
