# anndata.AnnData.filename

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.filename.html

property AnnData.filename: [Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1041-L1084)  
Change to backing mode by setting the filename of a `.h5ad` file.

- Setting the filename writes the stored data to disk.

- Setting the filename when the filename was previously another name moves the backing file from the previous file to the new file. If you want to copy the previous file, use `copy(filename='new_filename')`.

Setter accepts:  
[`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
