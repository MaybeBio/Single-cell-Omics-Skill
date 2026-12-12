# scanpy.pl.StackedViolin

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html

class scanpy.pl.StackedViolin(*adata*, *var_names*, *groupby*, *\**, *use_raw=None*, *log=False*, *num_categories=7*, *categories_order=None*, *title=None*, *figsize=None*, *gene_symbols=None*, *var_group_positions=None*, *var_group_labels=None*, *var_group_rotation=None*, *layer=None*, *standard_scale=None*, *ax=None*, *vmin=None*, *vmax=None*, *vcenter=None*, *norm=None*, *\*\*kwds*)  
Bases: `BasePlot`

Stacked violin plots.

Makes a compact image composed of individual violin plots (from [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)")) stacked on top of each other. Useful to visualize gene expression per cluster.

Wraps [`seaborn.violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)") for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)").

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

**categories_order** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Order in which to show the categories. Note: add_dendrogram or add_totals can change the categories order.

**figsize** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Figure size when `multi_panel=True`. Otherwise the `rcParam['figure.figsize]` value is used. Format is (width, height)

**dendrogram**  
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

**title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Title for the figure

**stripplot**  
Add a stripplot on top of the violin plot. See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**jitter**  
Add jitter to the stripplot (only when stripplot is True) See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**size**  
Size of the jitter points.

**order**  
Order in which to show the categories. Note: if `dendrogram=True` the categories order will be given by the dendrogram and `order` will be ignored.

**density_norm**  
The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

**row_palette**  
The row palette determines the colors to use for the stacked violins. The value should be a valid seaborn or matplotlib palette name (see [`color_palette()`](https://seaborn.pydata.org/generated/seaborn.color_palette.html#seaborn.color_palette "(in seaborn v0.13.2)")). Alternatively, a single color name or hex value can be passed, e.g. `'red'` or `'#cc33ff'`.

**standard_scale** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'var'`, `'group'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether or not to standardize a dimension between 0 and 1, meaning for each variable or observation, subtract the minimum and divide each by its maximum.

**swap_axes**  
By default, the x axis contains `var_names` (e.g. genes) and the y axis the `groupby` categories. By setting `swap_axes` then x are the `groupby` categories and y the `var_names`. When swapping axes var_group_positions are no longer used

**kwds**  
Are passed to [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)").

See also

[`stacked_violin()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html#scanpy.pl.stacked_violin "scanpy.pl.stacked_violin")  
simpler way to call StackedViolin but with less options.

[`violin()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.violin.html#scanpy.pl.violin "scanpy.pl.violin")  
to plot marker genes identified using [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups")

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
    >>> sc.pl.StackedViolin(
    ...     adata, markers, groupby="bulk_labels", dendrogram=True
    ... )
    <scanpy.pl.StackedViolin object at 0x...>

Using var_names as dict:

    >>> markers = {"T-cell": "CD3D", "B-cell": "CD79A", "myeloid": "CST3"}
    >>> sc.pl.StackedViolin(
    ...     adata, markers, groupby="bulk_labels", dendrogram=True
    ... )
    <scanpy.pl.StackedViolin object at 0x...>

Attributes

|                                                                                                                                                                                                                                                            |     |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`DEFAULT_COLORMAP`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_COLORMAP.html#scanpy.pl.StackedViolin.DEFAULT_COLORMAP "scanpy.pl.StackedViolin.DEFAULT_COLORMAP")                                         |     |
| [`DEFAULT_COLOR_LEGEND_TITLE`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_COLOR_LEGEND_TITLE.html#scanpy.pl.StackedViolin.DEFAULT_COLOR_LEGEND_TITLE "scanpy.pl.StackedViolin.DEFAULT_COLOR_LEGEND_TITLE") |     |
| [`DEFAULT_CUT`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_CUT.html#scanpy.pl.StackedViolin.DEFAULT_CUT "scanpy.pl.StackedViolin.DEFAULT_CUT")                                                             |     |
| [`DEFAULT_DENSITY_NORM`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_DENSITY_NORM.html#scanpy.pl.StackedViolin.DEFAULT_DENSITY_NORM "scanpy.pl.StackedViolin.DEFAULT_DENSITY_NORM")                         |     |
| [`DEFAULT_INNER`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_INNER.html#scanpy.pl.StackedViolin.DEFAULT_INNER "scanpy.pl.StackedViolin.DEFAULT_INNER")                                                     |     |
| [`DEFAULT_JITTER`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_JITTER.html#scanpy.pl.StackedViolin.DEFAULT_JITTER "scanpy.pl.StackedViolin.DEFAULT_JITTER")                                                 |     |
| [`DEFAULT_JITTER_SIZE`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_JITTER_SIZE.html#scanpy.pl.StackedViolin.DEFAULT_JITTER_SIZE "scanpy.pl.StackedViolin.DEFAULT_JITTER_SIZE")                             |     |
| [`DEFAULT_LINE_WIDTH`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_LINE_WIDTH.html#scanpy.pl.StackedViolin.DEFAULT_LINE_WIDTH "scanpy.pl.StackedViolin.DEFAULT_LINE_WIDTH")                                 |     |
| [`DEFAULT_PLOT_X_PADDING`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_PLOT_X_PADDING.html#scanpy.pl.StackedViolin.DEFAULT_PLOT_X_PADDING "scanpy.pl.StackedViolin.DEFAULT_PLOT_X_PADDING")                 |     |
| [`DEFAULT_PLOT_YTICKLABELS`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_PLOT_YTICKLABELS.html#scanpy.pl.StackedViolin.DEFAULT_PLOT_YTICKLABELS "scanpy.pl.StackedViolin.DEFAULT_PLOT_YTICKLABELS")         |     |
| [`DEFAULT_PLOT_Y_PADDING`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_PLOT_Y_PADDING.html#scanpy.pl.StackedViolin.DEFAULT_PLOT_Y_PADDING "scanpy.pl.StackedViolin.DEFAULT_PLOT_Y_PADDING")                 |     |
| [`DEFAULT_ROW_PALETTE`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_ROW_PALETTE.html#scanpy.pl.StackedViolin.DEFAULT_ROW_PALETTE "scanpy.pl.StackedViolin.DEFAULT_ROW_PALETTE")                             |     |
| [`DEFAULT_SAVE_PREFIX`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_SAVE_PREFIX.html#scanpy.pl.StackedViolin.DEFAULT_SAVE_PREFIX "scanpy.pl.StackedViolin.DEFAULT_SAVE_PREFIX")                             |     |
| [`DEFAULT_STRIPPLOT`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_STRIPPLOT.html#scanpy.pl.StackedViolin.DEFAULT_STRIPPLOT "scanpy.pl.StackedViolin.DEFAULT_STRIPPLOT")                                     |     |
| [`DEFAULT_YLIM`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.DEFAULT_YLIM.html#scanpy.pl.StackedViolin.DEFAULT_YLIM "scanpy.pl.StackedViolin.DEFAULT_YLIM")                                                         |     |

Methods

|                                                                                                                                                                                                              |                                |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| [`style`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.style.html#scanpy.pl.StackedViolin.style "scanpy.pl.StackedViolin.style")(\*\[, cmap, stripplot, jitter, ...\]) | Modify plot visual parameters. |
