# scanpy.pl.clustermap

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.clustermap.html

scanpy.pl.clustermap(*adata*, *obs_keys=None*, *\**, *use_raw=None*, *show=None*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L1020-L1094)  
Hierarchically-clustered heatmap.

Wraps [`seaborn.clustermap()`](https://seaborn.pydata.org/generated/seaborn.clustermap.html#seaborn.clustermap "(in seaborn v0.13.2)") for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)").

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**obs_keys** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Categorical annotation to plot with a different color map. Currently, only a single key is supported.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether to use `raw` attribute of `adata`. Defaults to `True` if `.raw` is present.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax**  
A matplotlib axes object. Only works if plotting a single component.

**\*\*kwds**  
Keyword arguments passed to [`clustermap()`](https://seaborn.pydata.org/generated/seaborn.clustermap.html#seaborn.clustermap "(in seaborn v0.13.2)").

Return type:  
`ClusterGrid` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `show` is `False`, a `ClusterGrid` object (see [`clustermap()`](https://seaborn.pydata.org/generated/seaborn.clustermap.html#seaborn.clustermap "(in seaborn v0.13.2)")).

Examples

    import scanpy as sc
    with sc.settings.override(preset=sc.Preset.ScanpyV2Preview):  # unique obs names
        adata = sc.datasets.krumsiek11()
    sc.pl.clustermap(adata)

![](https://scanpy.scverse.org/en/stable/_images/1f1afe0f5dc6bb1f6a2616691932b802d96f8bbaa9bb972855929d56a897016b.png)

    sc.pl.clustermap(adata, obs_keys='cell_type')

![](https://scanpy.scverse.org/en/stable/_images/7d60ee49dff7140de7b7b4a447cb6ff109a501e50ef266c0fca9f78273331d0c.png)
