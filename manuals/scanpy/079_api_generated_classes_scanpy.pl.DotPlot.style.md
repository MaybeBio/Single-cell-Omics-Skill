# scanpy.pl.DotPlot.style

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.style.html

DotPlot.style(*\**, *cmap=no change*, *color_on=no change*, *dot_max=no change*, *dot_min=no change*, *smallest_dot=no change*, *largest_dot=no change*, *dot_edge_color=no change*, *dot_edge_lw=no change*, *size_exponent=no change*, *grid=no change*, *x_padding=no change*, *y_padding=no change*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_dotplot.py#L313-L424)  
Modify plot visual parameters.

Parameters:  
**cmap** [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
String denoting matplotlib color map.

**color_on** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'dot'`, `'square'`\] \| `Default` (default: `no change`)  
By default the color map is applied to the color of the `"dot"`. Optionally, the colormap can be applied to a `"square"` behind the dot, in which case the dot is transparent and only the edge is shown.

**dot_max** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
If `None`, the maximum dot size is set to the maximum fraction value found (e.g. 0.6). If given, the value should be a number between 0 and 1. All fractions larger than dot_max are clipped to this value.

**dot_min** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
If `None`, the minimum dot size is set to 0. If given, the value should be a number between 0 and 1. All fractions smaller than dot_min are clipped to this value.

**smallest_dot** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `no change`)  
All expression fractions with `dot_min` are plotted with this size.

**largest_dot** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `no change`)  
All expression fractions with `dot_max` are plotted with this size.

**dot_edge_color** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
Dot edge color. When `color_on='dot'`, `None` means no edge. When `color_on='square'`, `None` means that the edge color is white for darker colors and black for lighter background square colors.

**dot_edge_lw** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
Dot edge line width. When `color_on='dot'`, `None` means no edge. When `color_on='square'`, `None` means a line width of 1.5.

**size_exponent** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `no change`)  
Dot size is computed as: fraction \*\* size exponent and afterwards scaled to match the `smallest_dot` and `largest_dot` size parameters. Using a different size exponent changes the relative sizes of the dots to each other.

**grid** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` (default: `no change`)  
Set to true to show grid lines. By default grid lines are not shown. Further configuration of the grid lines can be achieved directly on the returned ax.

**x_padding** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `no change`)  
Space between the plot left/right borders and the dots center. A unit is the distance between the x ticks. Only applied when color_on = dot

**y_padding** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` (default: `no change`)  
Space between the plot top/bottom borders and the dots center. A unit is the distance between the y ticks. Only applied when color_on = dot

Return type:  
[`Self`](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)")

Returns:  
[`DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot")

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']

Change color map and apply it to the square behind the dot

    >>> sc.pl.DotPlot(adata, markers, groupby='bulk_labels') \
    ...     .style(cmap='RdBu_r', color_on='square').show()

Add edge to dots and plot a grid

    >>> sc.pl.DotPlot(adata, markers, groupby='bulk_labels') \
    ...     .style(dot_edge_color='black', dot_edge_lw=1, grid=True) \
    ...     .show()
