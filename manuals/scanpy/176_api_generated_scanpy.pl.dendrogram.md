# scanpy.pl.dendrogram

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dendrogram.html

scanpy.pl.dendrogram(*adata*, *groupby*, *\**, *dendrogram_key=None*, *orientation='top'*, *remove_labels=False*, *show=None*, *save=None*, *ax=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L1746-L1806)  
Plot a dendrogram of the categories defined in `groupby`.

See [`dendrogram()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram").

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Categorical data column used to create the dendrogram

**dendrogram_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key under with the dendrogram information was stored. By default the dendrogram information is stored under `.uns[f'dendrogram_{groupby}']`.

**orientation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'top'`, `'bottom'`, `'left'`, `'right'`\] (default: `'top'`)  
Origin of the tree. Will grow into the opposite direction.

**remove_labels** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Don’t draw labels. Used e.g. by [`scanpy.pl.matrixplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.matrixplot.html#scanpy.pl.matrixplot "scanpy.pl.matrixplot") to annotate matrix columns/rows.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

Return type:  
[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")

Returns:  
[`matplotlib.axes.Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.dendrogram(adata, 'bulk_labels')
    sc.pl.dendrogram(adata, 'bulk_labels')

![](https://scanpy.scverse.org/en/stable/_images/d5a285731c203c8bbdbfbe3c46a0c524d681fae5485ec6830c0b99ff7c696556.png)

    <Axes: >
