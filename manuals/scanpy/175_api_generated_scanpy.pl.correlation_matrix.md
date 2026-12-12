# scanpy.pl.correlation_matrix

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.correlation_matrix.html

scanpy.pl.correlation_matrix(*adata*, *groupby*, *\**, *show_correlation_numbers=False*, *dendrogram=None*, *figsize=None*, *show=None*, *save=None*, *ax=None*, *vmin=None*, *vmax=None*, *vcenter=None*, *norm=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L1809-L1978)  
Plot the correlation matrix computed as part of [`scanpy.tl.dendrogram()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram").

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Categorical data column used to create the dendrogram

**show_correlation_numbers** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `show_correlation=True`, plot the correlation on top of each cell.

**dendrogram** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the `groupby` categories is added. The dendrogram is computed using [`scanpy.tl.dendrogram()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram"). If `tl.dendrogram` has not been called previously, the function is called with default parameters.

**figsize** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
By default a figure size that aims to produce a squared correlation matrix plot is used. Format is (width, height)

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

**vmin** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin.

**vmax** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The value representing the upper limit of the color scale. Values larger than vmax are plotted with the same color as vmax.

**vcenter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The value representing the center of the color scale. Useful for diverging colormaps.

**norm** [`Normalize`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Normalize.html#matplotlib.colors.Normalize "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Custom color normalization object from matplotlib. See [Colormap normalization](https://matplotlib.org/stable/users/explain/colors/colormapnorms.html#colormapnorms "(in Matplotlib v3.11.2)") for details.

**\*\*kwds**  
Only if `show_correlation` is True: Are passed to [`matplotlib.pyplot.pcolormesh()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pcolormesh.html#matplotlib.pyplot.pcolormesh "(in Matplotlib v3.11.2)") when plotting the correlation heatmap. `cmap` can be used to change the color palette.

Return type:  
[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `show=False`, returns a list of [`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") objects.

Examples

Plot correlation matrix between cell type groups.

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.dendrogram(adata, "bulk_labels")
    sc.pl.correlation_matrix(adata, "bulk_labels")

![](https://scanpy.scverse.org/en/stable/_images/251e02259e2e57c34c5329ea7d7c1a2554c802ed4645eab8d35793af2d6f94a1.png)
