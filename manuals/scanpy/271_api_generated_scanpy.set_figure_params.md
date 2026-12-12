# scanpy.set_figure_params

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.set_figure_params.html

scanpy.set_figure_params(*\**, *scanpy=True*, *dpi=80*, *dpi_save=150*, *frameon=True*, *vector_friendly=True*, *fontsize=14*, *figsize=None*, *color_map=None*, *format='pdf'*, *facecolor=None*, *transparent=False*, *ipython_format='retina'*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/mpl_settings.py#L35-L117)  
Set resolution/size, styling and format of figures.

Parameters:  
**scanpy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Init default values for [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)") suited for Scanpy.

**dpi** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `80`)  
Resolution of rendered figures – this influences the size of figures in notebooks.

**dpi_save** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `150`)  
Resolution of saved figures. This should typically be higher to achieve publication quality.

**frameon** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Add frames and axes labels to scatter plots.

**vector_friendly** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Plot scatter plots using `png` backend even when exporting as `pdf` or `svg`.

**fontsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `14`)  
Set the fontsize for several `rcParams` entries. Ignored if `scanpy=False`.

**figsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Set `rcParams['figure.figsize']`.

**color_map** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Convenience method for setting the default color map. Ignored if `scanpy=False`.

**format** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'png'`, `'jpg'`, `'tif'`, `'tiff'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'pdf'`, `'ps'`, `'eps'`, `'svg'`, `'svgz'`, `'pgf'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'raw'`, `'rgba'`\] (default: `'pdf'`)  
This sets the default format for saving figures: `file_format_figs`.

**facecolor** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Sets backgrounds via `rcParams['figure.facecolor'] = facecolor` and `rcParams['axes.facecolor'] = facecolor`.

**transparent** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Save figures with transparent background. Sets `rcParams['savefig.transparent']`.

**ipython_format** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `'retina'`)  
Only concerns the notebook/IPython environment; see [matplotlib_inline.backend_inline.set_matplotlib_formats](https://github.com/ipython/matplotlib-inline/blob/b93777db35267acefe6e37d14214360362d2e8b2/matplotlib_inline/backend_inline.py#L280-L281) for details.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
