# scanpy.pl.DotPlot.legend

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.legend.html

DotPlot.legend(*\**, *show=True*, *show_size_legend=True*, *show_colorbar=True*, *size_title='Fraction of cells\nin group (%)'*, *colorbar_title='Mean expression\nin group'*, *width=1.5*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_dotplot.py#L426-L481)  
Configure dot size and the colorbar legends.

Parameters:  
**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `True`)  
Set to `False` to hide the default plot of the legends. This sets the legend width to zero, which will result in a wider main plot.

**show_size_legend** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `True`)  
Set to `False` to hide the dot size legend

**show_colorbar** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `True`)  
Set to `False` to hide the colorbar legend

**size_title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'Fraction of cells\nin group (%)'`)  
Title for the dot size legend. Use `\n` to add line breaks. Appears on top of dot sizes

**colorbar_title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'Mean expression\nin group'`)  
Title for the color bar. Use `\n` to add line breaks. Appears on top of the color bar

**width** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1.5`)  
Width of the legends area. The unit is the same as in matplotlib (inches).

Return type:  
[`Self`](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)")

Returns:  
[`DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot")

Examples

Set color bar title:

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> markers = {"T-cell": "CD3D", "B-cell": "CD79A", "myeloid": "CST3"}
    >>> dp = sc.pl.DotPlot(adata, markers, groupby="bulk_labels")
    >>> dp.legend(colorbar_title="log(UMI counts + 1)").show()
