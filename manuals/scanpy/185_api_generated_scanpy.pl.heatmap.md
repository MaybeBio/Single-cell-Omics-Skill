# scanpy.pl.heatmap

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html

Note

Both backends are accessible as `scanpy.pl.heatmap`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.heatmap(*adata*, *base=A.X*, */*, *vdims=()*, *\**, *transpose=False*, *add_dendrogram=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_core.py#L174-L262)  
Shortcut for a heatmap.

Basically just

    hv.HeatMap(adata, [A.obs.index, A.var.index], [base[:, :], *vdims]).opts(...)

Set `base` to e.g. `A` or `A.layers[key]`, and `transpose=True` to switch the order of the dims.

If `add_dendrogram` is True, the dendrogram is added. Call it directly to customize the dendrogram:

    hv.operation.dendrogram(heatmap, adjoint_dims=..., main_dim=base[:, :])

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

**base** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") (default: `A.X`)  
The base layer/graph of the heatmap.

**vdims** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\] (default: `()`)  
The value dimensions.

**transpose** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to transpose the dims.

**add_dendrogram** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\] (default: `False`)  
Where to add dendrograms to the heatmap: `True` for both, `"obs"`/`"var"` for one, and `False` for none.

Return type:  
[`HeatMap`](https://holoviews.org/reference_manual/holoviews.element.raster.html#holoviews.element.raster.HeatMap "(in HoloViews v1.23.2)")

Returns:  
A heatmap object

Examples

bokeh

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.heatmap(
    adata[:, markers], A.X, [A.obs["n_counts"]]
).opts(hv.opts.HeatMap(xticks=0, aspect=2))
```

matplotlib

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.heatmap(
    adata[:, markers], A.X, [A.obs["n_counts"]]
).opts(hv.opts.HeatMap(xticks=0, aspect=2))
```

! plotly

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.heatmap(
    adata[:, markers], A.X, [A.obs["n_counts"]]
).opts(hv.opts.HeatMap(xticks=0, aspect=2))
```

With dendrogram:

bokeh

    sc.pl.heatmap(
        adata[:, markers], A.X, [A.obs["n_counts"]], add_dendrogram="obs"
    ).opts(hv.opts.HeatMap(xticks=0, aspect=2))

matplotlib

    sc.pl.heatmap(
        adata[:, markers], A.X, [A.obs["n_counts"]], add_dendrogram="obs"
    ).opts(hv.opts.HeatMap(xticks=0, aspect=2))

! plotly

    sc.pl.heatmap(
        adata[:, markers], A.X, [A.obs["n_counts"]], add_dendrogram="obs"
    ).opts(hv.opts.HeatMap(xticks=0, aspect=2))

Legacy (matplotlib)

scanpy.pl.heatmap(*adata*, *var_names*, *groupby*, *\**, *use_raw=None*, *log=False*, *num_categories=7*, *dendrogram=False*, *gene_symbols=None*, *var_group_positions=None*, *var_group_labels=None*, *var_group_rotation=None*, *layer=None*, *standard_scale=None*, *swap_axes=False*, *show_gene_labels=None*, *show=None*, *save=None*, *figsize=None*, *vmin=None*, *vmax=None*, *vcenter=None*, *norm=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L1097-L1482)  
Heatmap of the expression values of genes.

If `groupby` is given, the heatmap is ordered by the respective group. For example, a list of marker genes can be plotted, ordered by clustering. If the `groupby` observation annotation is not categorical the observation annotation is turned into a categorical by binning the data into the number specified in `num_categories`.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**var_names** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\]  
`var_names` should be a valid subset of `adata.var_names` or, when `gene_symbols` is set, of the `adata.var[gene_symbols]` column. When `use_raw` is in effect, `adata.raw.var` is used instead of `adata.var`. If `var_names` is a mapping, then the key is used as label to group the values (see `var_group_labels`). The mapping values should be sequences of valid `var_names`. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When `var_names` is a mapping, then the `var_group_labels` and `var_group_positions` are set.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
The key of the observation grouping to consider.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use `raw` attribute of `adata` if present.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot on logarithmic axis.

**num_categories** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `7`)  
Only used if groupby observation is not categorical. This value determines the number of groups into which the groupby observation should be subdivided.

**categories_order**  
Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

**figsize** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Figure size when `multi_panel=True`. Otherwise the `rcParam['figure.figsize]` value is used. Format is (width, height)

**dendrogram** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `False`)  
If True or a valid dendrogram key, a dendrogram based on the hierarchical clustering between the `groupby` categories is added. The dendrogram information is computed using [`scanpy.tl.dendrogram()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram"). If `tl.dendrogram` has not been called previously the function is called with default parameters.

**gene_symbols** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Column name in `.var` DataFrame that stores gene symbols. By default `var_names` are looked up in the index column of the `.var` DataFrame; setting this option looks them up in the `gene_symbols` column instead.

**var_group_positions** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use this parameter to highlight groups of `var_names`. This will draw a ‘bracket’ or a color block between the given start and end positions. If the parameter `var_group_labels` is set, the corresponding labels are added on top/left. E.g. `var_group_positions=[(4,10)]` will add a bracket between the fourth `var_name` and the tenth `var_name`. By giving more positions, more brackets/color blocks are drawn.

**var_group_labels** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Labels for each of the `var_group_positions` that want to be highlighted.

**var_group_rotation** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If `use_raw=False` is set, then `adata.X` is plotted. If `layer` is set to a valid layer name, then the layer is plotted. `layer` takes precedence over `use_raw`.

**standard_scale** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'var'`, `'obs'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether or not to standardize that dimension between 0 and 1, meaning for each variable or observation, subtract the minimum and divide each by its maximum.

**swap_axes** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
By default, the x axis contains `var_names` (e.g. genes) and the y axis the `groupby` categories (if any). By setting `swap_axes` then x are the `groupby` categories and y the `var_names`.

**show_gene_labels** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
By default gene labels are shown when there are 50 or less genes. Otherwise the labels are removed.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax**  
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
Are passed to [`matplotlib.pyplot.imshow()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html#matplotlib.pyplot.imshow "(in Matplotlib v3.11.2)").

Return type:  
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Dict of [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")

Examples

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
    sc.pl.heatmap(adata, markers, groupby='bulk_labels', swap_axes=True)

![](https://scanpy.scverse.org/en/stable/_images/4524066492893113f1b5cbb010c57fce5727feb6cb66b90b44f3de083b75c95f.png)

See also

[`pl.rank_genes_groups_heatmap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_heatmap.html#scanpy.pl.rank_genes_groups_heatmap "scanpy.pl.rank_genes_groups_heatmap"), [`tl.rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups")
