# scanpy.settings

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html

scanpy.settings = Settings(preset=\<Preset.ScanpyV1: 'scanpy-v1'\>, verbosity=\<Verbosity.warning: 1\>, logfile=\<\_io.TextIOWrapper name='\<stderr\>' mode='w' encoding='utf-8'\>, N_PCS=50, plot_suffix='', file_format_data='h5ad', file_format_figs='pdf', autosave=False, autoshow=True, writedir=PosixPath('write'), cachedir=PosixPath('cache'), datasetdir=PosixPath('/home/docs/checkouts/scanpy/checkouts/stable/data'), figdir=PosixPath('figures'), cache_compression='lzf', max_memory=15.0, n_jobs=4, categories_to_ignore=frozenset({'no_gate', 'dontknow', '?', 'N/A'}), logpath=None)  
Allows users to customize settings for the `scanpy` package.

Settings here will generally be for advanced use-cases and should be used with caution.

For setting an option use [`override()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.override.html#scanpy.settings.override "scanpy.settings.override") (local) or set the attributes directly (global) e.g., `scanpy.settings.my_setting = foo`. For assignment by environment variable, use the variable name in all caps with `SCANPY_` as the prefix before import of `scanpy`.

The following options are available:

settings.preset: [scanpy.Preset](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset "scanpy.Preset") = \<Preset.ScanpyV1: 'scanpy-v1'\>  
Preset to use.

settings.verbosity: [scanpy.Verbosity](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.html#scanpy.Verbosity "scanpy.Verbosity") = \<Verbosity.warning: 1\>  
Verbosity level (default [`Verbosity.warning`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.warning.html#scanpy.Verbosity.warning "scanpy.Verbosity.warning")).

settings.logfile: [io.Writer](https://docs.python.org/3/library/io.html#io.Writer "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] = \<\_io.TextIOWrapper name='\<stderr\>' mode='w' encoding='utf-8'\>  
The open file to write logs to. Set it to a [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") or [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") to open a new one. By default uses [`sys.stdout`](https://docs.python.org/3/library/sys.html#sys.stdout "(in Python v3.15)") in jupyter notebooks and [`sys.stderr`](https://docs.python.org/3/library/sys.html#sys.stderr "(in Python v3.15)") otherwise.

settings.N_PCS: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 50  
Default number of principal components to use.

settings.plot_suffix: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = ''  
Global suffix that is appended to figure filenames.

settings.file_format_data: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['h5ad', 'zarr'\] = 'h5ad'  
File format for saving AnnData objects.

settings.file_format_figs: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'pdf'  
File format for saving figures. For example `'png'`, `'pdf'` or `'svg'`. Many other formats work as well (see [`matplotlib.pyplot.savefig()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html#matplotlib.pyplot.savefig "(in Matplotlib v3.11.2)")).

settings.autosave: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False  
Automatically save figures in [`figdir`](#scanpy.settings.figdir "scanpy.settings.figdir") (default `False`). Do not show plots/figures interactively.

settings.autoshow: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True  
Automatically show figures if `autosave == False` (default `True`). There is no need to call the matplotlib pl.show() in this case.

settings.writedir: [pathlib.Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") = PosixPath('write')  
Directory where the function scanpy.write writes to by default.

settings.cachedir: [pathlib.Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") = PosixPath('cache')  
Directory for cache files (default `'./cache/'`).

settings.datasetdir: [pathlib.Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") = PosixPath('data')  
Directory for example [`datasets`](https://scanpy.scverse.org/en/stable/api/datasets.html#module-scanpy.datasets "scanpy.datasets") (default `'./data/'`).

settings.figdir: [pathlib.Path](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") = PosixPath('figures')  
Directory for `autosave`ing figures (default `'./figures/'`).

settings.cache_compression: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['lzf', 'gzip'\] \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 'lzf'  
Compression for `sc.read(..., cache=True)` (default `'lzf'`).

settings.max_memory: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 15.0  
Maximum memory usage in Gigabyte. Is currently not well respected…

settings.n_jobs: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 4  
Default number of jobs/ CPUs to use for parallel computing. Set to `-1` in order to use all available cores. Not all algorithms support special behavior for numbers \< `-1`, so make sure to leave this setting as \>= `-1`. .. version-changed:: 1.13.0 The default changed from `1` to `4`.

settings.categories_to_ignore: [collections.abc.Container](https://docs.python.org/3/library/collections.abc.html#collections.abc.Container "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] = frozenset({'no_gate', 'dontknow', '?', 'N/A'})  
Categories that are omitted in plotting etc.
