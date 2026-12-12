# scanpy.settings.override

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.override.html

settings.override(*\**, *preset=\<no change\>*, *verbosity=\<no change\>*, *logfile=\<no change\>*, *N_PCS=\<no change\>*, *plot_suffix=\<no change\>*, *file_format_data=\<no change\>*, *file_format_figs=\<no change\>*, *autosave=\<no change\>*, *autoshow=\<no change\>*, *writedir=\<no change\>*, *cachedir=\<no change\>*, *datasetdir=\<no change\>*, *figdir=\<no change\>*, *cache_compression=\<no change\>*, *max_memory=\<no change\>*, *n_jobs=\<no change\>*, *categories_to_ignore=\<no change\>*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/python3.14/contextlib.py#L303-L305)  
Provides local override via keyword arguments as a context manager.

Parameters:  
**preset** [`Preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset "scanpy.Preset") (default: `<no change>`)  
Preset to use.

**verbosity** [`Verbosity`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.html#scanpy.Verbosity "scanpy.Verbosity") (default: `<no change>`)  
Verbosity level (default [`Verbosity.warning`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.warning.html#scanpy.Verbosity.warning "scanpy.Verbosity.warning")).

**logfile** [`Writer`](https://docs.python.org/3/library/io.html#io.Writer "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `<no change>`)  
The open file to write logs to.

Set it to a [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") or [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") to open a new one. By default uses [`sys.stdout`](https://docs.python.org/3/library/sys.html#sys.stdout "(in Python v3.15)") in jupyter notebooks and [`sys.stderr`](https://docs.python.org/3/library/sys.html#sys.stderr "(in Python v3.15)") otherwise.

**N_PCS** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `<no change>`)  
Default number of principal components to use.

**plot_suffix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `<no change>`)  
Global suffix that is appended to figure filenames.

**file_format_data** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'h5ad'`, `'zarr'`\] (default: `<no change>`)  
File format for saving AnnData objects.

**file_format_figs** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `<no change>`)  
File format for saving figures.

For example `'png'`, `'pdf'` or `'svg'`. Many other formats work as well (see [`matplotlib.pyplot.savefig()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html#matplotlib.pyplot.savefig "(in Matplotlib v3.11.2)")).

**autosave** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `<no change>`)  
Automatically save figures in [`figdir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.figdir "scanpy.settings.figdir") (default `False`).

Do not show plots/figures interactively.

**autoshow** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `<no change>`)  
Automatically show figures if `autosave == False` (default `True`).

There is no need to call the matplotlib pl.show() in this case.

**writedir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") (default: `<no change>`)  
Directory where the function scanpy.write writes to by default.

**cachedir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") (default: `<no change>`)  
Directory for cache files (default `'./cache/'`).

**datasetdir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") (default: `<no change>`)  
Directory for example [`datasets`](https://scanpy.scverse.org/en/stable/api/datasets.html#module-scanpy.datasets "scanpy.datasets") (default `'./data/'`).

**figdir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") (default: `<no change>`)  
Directory for `autosave`ing figures (default `'./figures/'`).

**cache_compression** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'lzf'`, `'gzip'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `<no change>`)  
Compression for `sc.read(..., cache=True)` (default `'lzf'`).

**max_memory** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `<no change>`)  
Maximum memory usage in Gigabyte.

Is currently not well respected…

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `<no change>`)  
Default number of jobs/ CPUs to use for parallel computing.

Set to `-1` in order to use all available cores. Not all algorithms support special behavior for numbers \< `-1`, so make sure to leave this setting as \>= `-1`.

Changed in version 1.13.0: The default changed from `1` to `4`.

**categories_to_ignore** [`Container`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Container "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `<no change>`)  
Categories that are omitted in plotting etc.

Return type:  
[`AbstractContextManager`](https://docs.python.org/3/library/contextlib.html#contextlib.AbstractContextManager "(in Python v3.15)")\[[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
