# scanpy.pl.DotPlot

> Source: https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html

class scanpy.pl.DotPlot(*adata*, *var_names*, *groupby*, *\**, *use_raw=None*, *log=False*, *num_categories=7*, *categories_order=None*, *title=None*, *figsize=None*, *gene_symbols=None*, *var_group_positions=None*, *var_group_labels=None*, *var_group_rotation=None*, *layer=None*, *expression_cutoff=0.0*, *mean_only_expressed=False*, *standard_scale=None*, *dot_color_df=None*, *dot_size_df=None*, *ax=None*, *vmin=None*, *vmax=None*, *vcenter=None*, *norm=None*, *group_colors=None*, *\*\*kwds*)  
Bases: `BasePlot`

Allows the visualization of two values that are encoded as dot size and color.

The size usually represents the fraction of cells (obs) that have a non-zero value for genes (var).

For each var_name and each `groupby` category a dot is plotted. Each dot represents two values: mean expression within each category (visualized by color) and fraction of cells expressing the `var_name` in the category (visualized by the size of the dot). If `groupby` is not given, the dotplot assumes that all data belongs to a single category.

Note

A gene is considered expressed if the expression value in the `adata` (or `adata.raw`) is above the specified threshold which is zero by default.

An example of dotplot usage is to visualize, for multiple marker genes, the mean value and the percentage of cells expressing the gene across multiple clusters.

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

**expression_cutoff** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)  
Expression cutoff that is used for binarizing the gene expression and determining the fraction of cells expressing given genes. A gene is expressed only if the expression value is greater than this threshold.

**mean_only_expressed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If True, gene expression is averaged only over the cells expressing the given genes.

**standard_scale** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'var'`, `'group'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether or not to standardize that dimension between 0 and 1, meaning for each variable or group, subtract the minimum and divide each by its maximum.

**kwds**  
Are passed to [`matplotlib.pyplot.scatter()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html#matplotlib.pyplot.scatter "(in Matplotlib v3.11.2)").

See also

[`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")  
Simpler way to call DotPlot but with less options.

[`rank_genes_groups_dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_dotplot.html#scanpy.pl.rank_genes_groups_dotplot "scanpy.pl.rank_genes_groups_dotplot")  
to plot marker genes identified using the [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") function.

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
    >>> sc.pl.DotPlot(adata, markers, groupby="bulk_labels").show()

Using var_names as dict:

    >>> markers = {"T-cell": "CD3D", "B-cell": "CD79A", "myeloid": "CST3"}
    >>> sc.pl.DotPlot(adata, markers, groupby="bulk_labels").show()

Attributes

|                                                                                                                                                                                                                                          |     |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`DEFAULT_COLORMAP`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_COLORMAP.html#scanpy.pl.DotPlot.DEFAULT_COLORMAP "scanpy.pl.DotPlot.DEFAULT_COLORMAP")                                         |     |
| [`DEFAULT_COLOR_LEGEND_TITLE`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_COLOR_LEGEND_TITLE.html#scanpy.pl.DotPlot.DEFAULT_COLOR_LEGEND_TITLE "scanpy.pl.DotPlot.DEFAULT_COLOR_LEGEND_TITLE") |     |
| [`DEFAULT_COLOR_ON`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_COLOR_ON.html#scanpy.pl.DotPlot.DEFAULT_COLOR_ON "scanpy.pl.DotPlot.DEFAULT_COLOR_ON")                                         |     |
| [`DEFAULT_DOT_EDGECOLOR`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_DOT_EDGECOLOR.html#scanpy.pl.DotPlot.DEFAULT_DOT_EDGECOLOR "scanpy.pl.DotPlot.DEFAULT_DOT_EDGECOLOR")                     |     |
| [`DEFAULT_DOT_EDGELW`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_DOT_EDGELW.html#scanpy.pl.DotPlot.DEFAULT_DOT_EDGELW "scanpy.pl.DotPlot.DEFAULT_DOT_EDGELW")                                 |     |
| [`DEFAULT_DOT_MAX`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_DOT_MAX.html#scanpy.pl.DotPlot.DEFAULT_DOT_MAX "scanpy.pl.DotPlot.DEFAULT_DOT_MAX")                                             |     |
| [`DEFAULT_DOT_MIN`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_DOT_MIN.html#scanpy.pl.DotPlot.DEFAULT_DOT_MIN "scanpy.pl.DotPlot.DEFAULT_DOT_MIN")                                             |     |
| [`DEFAULT_LARGEST_DOT`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_LARGEST_DOT.html#scanpy.pl.DotPlot.DEFAULT_LARGEST_DOT "scanpy.pl.DotPlot.DEFAULT_LARGEST_DOT")                             |     |
| [`DEFAULT_LEGENDS_WIDTH`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_LEGENDS_WIDTH.html#scanpy.pl.DotPlot.DEFAULT_LEGENDS_WIDTH "scanpy.pl.DotPlot.DEFAULT_LEGENDS_WIDTH")                     |     |
| [`DEFAULT_PLOT_X_PADDING`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_PLOT_X_PADDING.html#scanpy.pl.DotPlot.DEFAULT_PLOT_X_PADDING "scanpy.pl.DotPlot.DEFAULT_PLOT_X_PADDING")                 |     |
| [`DEFAULT_PLOT_Y_PADDING`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_PLOT_Y_PADDING.html#scanpy.pl.DotPlot.DEFAULT_PLOT_Y_PADDING "scanpy.pl.DotPlot.DEFAULT_PLOT_Y_PADDING")                 |     |
| [`DEFAULT_SAVE_PREFIX`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_SAVE_PREFIX.html#scanpy.pl.DotPlot.DEFAULT_SAVE_PREFIX "scanpy.pl.DotPlot.DEFAULT_SAVE_PREFIX")                             |     |
| [`DEFAULT_SIZE_EXPONENT`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_SIZE_EXPONENT.html#scanpy.pl.DotPlot.DEFAULT_SIZE_EXPONENT "scanpy.pl.DotPlot.DEFAULT_SIZE_EXPONENT")                     |     |
| [`DEFAULT_SIZE_LEGEND_TITLE`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_SIZE_LEGEND_TITLE.html#scanpy.pl.DotPlot.DEFAULT_SIZE_LEGEND_TITLE "scanpy.pl.DotPlot.DEFAULT_SIZE_LEGEND_TITLE")     |     |
| [`DEFAULT_SMALLEST_DOT`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.DEFAULT_SMALLEST_DOT.html#scanpy.pl.DotPlot.DEFAULT_SMALLEST_DOT "scanpy.pl.DotPlot.DEFAULT_SMALLEST_DOT")                         |     |

Methods

|                                                                                                                                                                                                     |                                              |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`legend`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.legend.html#scanpy.pl.DotPlot.legend "scanpy.pl.DotPlot.legend")(\*\[, show, show_size_legend, ...\])       | Configure dot size and the colorbar legends. |
| [`style`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.style.html#scanpy.pl.DotPlot.style "scanpy.pl.DotPlot.style")(\*\[, cmap, color_on, dot_max, dot_min, ...\]) | Modify plot visual parameters.               |
