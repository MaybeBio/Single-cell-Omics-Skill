# scanpy.pl.StackedViolin.style

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.style.html

StackedViolin.style(*\**, *cmap=self.DEFAULT_COLORMAP*, *stripplot=self.DEFAULT_STRIPPLOT*, *jitter=self.DEFAULT_JITTER*, *jitter_size=self.DEFAULT_JITTER_SIZE*, *linewidth=self.DEFAULT_LINE_WIDTH*, *row_palette=self.DEFAULT_ROW_PALETTE*, *density_norm=self.DEFAULT_DENSITY_NORM*, *yticklabels=self.DEFAULT_PLOT_YTICKLABELS*, *ylim=self.DEFAULT_YLIM*, *x_padding=self.DEFAULT_PLOT_X_PADDING*, *y_padding=self.DEFAULT_PLOT_Y_PADDING*, *scale=density_norm*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_stacked_violin.py#L241-L349)  
Modify plot visual parameters.

Parameters:  
**cmap** [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `self.DEFAULT_COLORMAP`)  
Matplotlib color map, specified by name or directly. If `None`, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["image.cmap"]`

**stripplot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_STRIPPLOT`)  
Add a stripplot on top of the violin plot. See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**jitter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_JITTER`)  
Add jitter to the stripplot (only when stripplot is True) See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**jitter_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_JITTER_SIZE`)  
Size of the jitter points.

**linewidth** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `self.DEFAULT_LINE_WIDTH`)  
line width for the violin plots. If None, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["lines.linewidth"]`

**row_palette** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `self.DEFAULT_ROW_PALETTE`)  
The row palette determines the colors to use for the stacked violins. If `None`, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["axes.prop_cycle"]` The value should be a valid seaborn or matplotlib palette name (see [`color_palette()`](https://seaborn.pydata.org/generated/seaborn.color_palette.html#seaborn.color_palette "(in seaborn v0.13.2)")). Alternatively, a single color name or hex value can be passed, e.g. `'red'` or `'#cc33ff'`.

**density_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'area'`, `'count'`, `'width'`\] \| `Default` (default: `self.DEFAULT_DENSITY_NORM`)  
The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

**yticklabels** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_PLOT_YTICKLABELS`)  
Set to true to view the y tick labels.

**ylim** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `self.DEFAULT_YLIM`)  
minimum and maximum values for the y-axis. If not `None`, all rows will have the same y-axis range. Example: `ylim=(0, 5)`

**x_padding** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_PLOT_X_PADDING`)  
Space between the plot left/right borders and the violins. A unit is the distance between the x ticks.

**y_padding** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `self.DEFAULT_PLOT_Y_PADDING`)  
Space between the plot top/bottom borders and the violins. A unit is the distance between the y ticks.

Return type:  
[`Self`](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)")

Returns:  
[`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin")

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']

Change color map and turn off edges

    >>> sc.pl.StackedViolin(adata, markers, groupby='bulk_labels') \
    ...     .style(row_palette='Blues', linewidth=0).show()
