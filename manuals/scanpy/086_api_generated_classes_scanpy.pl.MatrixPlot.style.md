# scanpy.pl.MatrixPlot.style

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.MatrixPlot.style.html

MatrixPlot.style(*cmap=no change*, *edge_color=no change*, *edge_lw=no change*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_matrixplot.py#L179-L232)  
Modify plot visual parameters.

Parameters:  
**cmap** [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
Matplotlib color map, specified by name or directly. If `None`, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["image.cmap"]`

**edge_color** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
Edge color between the squares of matrix plot. If `None`, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["patch.edgecolor"]`

**edge_lw** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `no change`)  
Edge line width. If `None`, use [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)")`["lines.linewidth"]`

Return type:  
[`Self`](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)")

Returns:  
[`MatrixPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.MatrixPlot.html#scanpy.pl.MatrixPlot "scanpy.pl.MatrixPlot")

Examples

    import scanpy as sc

    adata = sc.datasets.pbmc68k_reduced()
    markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']

Change color map and turn off edges:

    (
        sc.pl.MatrixPlot(adata, markers, groupby='bulk_labels')
        .style(cmap='Blues', edge_color='none')
        .show()
    )

![](https://scanpy.scverse.org/en/stable/_images/ed3890cb3ace4f82646f046a911073d3e8ef54d60cc8c722467ab55c3dcdd720.png)
