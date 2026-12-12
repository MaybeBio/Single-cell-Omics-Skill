# scanpy.external.pl.wishbone_marker_trajectory

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pl.wishbone_marker_trajectory.html

scanpy.external.pl.wishbone_marker_trajectory(*adata*, *markers*, *\**, *no_bins=150*, *smoothing_factor=1*, *min_delta=0.1*, *show_variance=False*, *figsize=None*, *return_fig=False*, *show=True*, *save=None*, *ax=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pl.py#L279-L372)  
Plot marker trends along trajectory, and return trajectory branches.

Deprecated: The function wishbone_marker_trajectory is deprecated and will be removed in the future. Use :func:\`palantir.plot.plot_gene_trends\` from Wishbone’s successor \`palantir \<https://github.com/dpeerlab/Palantir\>\`\_ instead.

Deprecated since version 1.13.0: Use [`palantir.plot.plot_gene_trends()`](https://palantir.readthedocs.io/en/stable/plot.html#palantir.plot.plot_gene_trends "(in Palantir)") from Wishbone’s successor [palantir](https://github.com/dpeerlab/Palantir) instead.

Intended for further analysis and visualization (heatmap, etc.).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**markers** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
Iterable of markers/genes to be plotted.

**show_variance** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Logical indicating if the trends should be accompanied with variance.

**no_bins** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `150`)  
Number of bins for calculating marker density.

**smoothing_factor** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)  
Parameter controlling the degree of smoothing.

**min_delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)  
Minimum difference in marker expression after normalization to show separate trends for the two branches.

**figsize** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
width, height

**return_fig** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return the matplotlib figure.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

Returns:  
Updates `adata` with the following fields:

`trunk_wishbone`[`pandas.DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") (`adata.uns`)  
Computed values before branching

`branch1_wishbone`[`pandas.DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") (`adata.uns`)  
Computed values for the first branch

`branch2_wishbone`[`pandas.DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") (`adata.uns`)  
Computed values for the second branch.
