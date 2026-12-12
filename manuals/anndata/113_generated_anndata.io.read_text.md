# anndata.io.read_text

> Source: https://anndata.scverse.org/en/stable/generated/anndata.io.read_text.html

anndata.io.read_text(*filename*, *delimiter=None*, ***, *first_column_names=None*, *dtype='float32'*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_io/read.py#L188-L234)

Read `.txt`, `.tab`, `.data` (text) file.

Same as [`read_csv()`](https://anndata.scverse.org/generated/anndata.io.read_csv.html#anndata.io.read_csv) but with default delimiter `None`.

Parameters:**filename**[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)] | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

Data file, filename or stream.

**delimiter**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Delimiter that separates data within text file. If `None`, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space `''`.

**first_column_names**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Assume the first column stores row names.

**dtype**[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

Numpy data type.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
