# scvi.data.read_text

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.read_text.html

# scvi.data.read_text

scvi.data.read_text(*filename*, *delimiter=None*, *\**, *first_column_names=None*, *dtype='float32'*)
Read `.txt`, `.tab`, `.data` (text) file.

Same as [`read_csv()`](https://anndata.scverse.org/en/stable/generated/anndata.io.read_csv.html#anndata.io.read_csv "(in anndata v0.14.0)") but with default delimiter `None`.

Parameters:
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterator "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
Data file, filename or stream.

**delimiter** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Delimiter that separates data within text file. If `None`, will split at arbitrary number of white spaces, which is different from enforcing splitting at single white space `' '`.

**first_column_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Assume the first column stores row names.

**dtype** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'float32'`)
Numpy data type.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
