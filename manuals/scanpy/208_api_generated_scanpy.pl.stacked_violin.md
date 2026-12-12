# scanpy.pl.stacked_violin

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html

Note

Both backends are accessible as `scanpy.pl.stacked_violin`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.stacked_violin(*adata*, */*, *xdim*, *ydim*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_core.py#L512-L574)  
Stacked violin plot.

Groups data by `xdim` and `ydim` and then plots a single violin for each group.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

**xdim** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")  
The x dimension.

**ydim** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")  
The y dimension.

Return type:  
[`GridSpace`](https://holoviews.org/reference_manual/holoviews.core.spaces.html#holoviews.core.spaces.GridSpace "(in HoloViews v1.23.2)")

Returns:  
A [`GridSpace`](https://holoviews.org/reference_manual/holoviews.html#holoviews.GridSpace "(in HoloViews v1.23.2)") containing [`Violin`](https://holoviews.org/reference_manual/holoviews.html#holoviews.Violin "(in HoloViews v1.23.2)") objects.

Examples

bokeh

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.stacked_violin(adata[:, markers], A.var.index, A.obs["bulk_labels"])
```

matplotlib

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.stacked_violin(adata[:, markers], A.var.index, A.obs["bulk_labels"])
```

! plotly

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.stacked_violin(adata[:, markers], A.var.index, A.obs["bulk_labels"])
```

Legacy (matplotlib)

scanpy.pl.stacked_violin(*adata*, *var_names*, *groupby*, *\**, *log=False*, *use_raw=None*, *num_categories=7*, *title=None*, *colorbar_title='Median expression\nin group'*, *figsize=None*, *dendrogram=False*, *gene_symbols=None*, *var_group_positions=None*, *var_group_labels=None*, *standard_scale=None*, *var_group_rotation=None*, *layer=None*, *categories_order=None*, *swap_axes=False*, *show=None*, *return_fig=False*, *ax=None*, *vmin=None*, *vmax=None*, *vcenter=None*, *norm=None*, *cmap='Blues'*, *stripplot=False*, *jitter=False*, *size=1*, *row_palette=None*, *density_norm=width*, *yticklabels=False*, *order=ignored*, *scale=density_norm*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_stacked_violin.py#L606-L797)  
Stacked violin plots.

Makes a compact image composed of individual violin plots (from [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)")) stacked on top of each other. Useful to visualize gene expression per cluster.

Wraps [`seaborn.violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)") for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)").

This function provides a convenient interface to the [`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") class. If you need more flexibility, you should use [`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") directly.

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

**title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Title for the figure

**colorbar_title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'Median expression\nin group'`)  
Title for the color bar. New line character (n) can be used.

**cmap** [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'Blues'`)  
String denoting matplotlib color map.

**standard_scale** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'var'`, `'group'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether or not to standardize the given dimension between 0 and 1, meaning for each variable or group, subtract the minimum and divide each by its maximum.

**swap_axes** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
By default, the x axis contains `var_names` (e.g. genes) and the y axis the `groupby` categories. By setting `swap_axes` then x are the `groupby` categories and y the `var_names`.

**return_fig** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `False`)  
Returns [`DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot") object. Useful for fine-tuning the plot. Takes precedence over `show=False`.

**stripplot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Add a stripplot on top of the violin plot. See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**jitter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Add jitter to the stripplot (only when stripplot is True) See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1`)  
Size of the jitter points.

**density_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'area'`, `'count'`, `'width'`\] \| `Default` (default: `width`)  
The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

**yticklabels** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Set to true to view the y tick labels.

**row_palette** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Be default, median values are mapped to the violin color using a color map (see `cmap` argument). Alternatively, a ‘row_palette\` can be given to color each violin plot row using a different colors. The value should be a valid seaborn or matplotlib palette name (see [`color_palette()`](https://seaborn.pydata.org/generated/seaborn.color_palette.html#seaborn.color_palette "(in seaborn v0.13.2)")). Alternatively, a single color name or hex value can be passed, e.g. `'red'` or `'#cc33ff'`.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** `_AxesSubplot` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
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
Are passed to [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)").

Return type:  
[`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `return_fig` is `True`, returns a [`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") object, else if `show` is false, return axes dict

See also

[`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin")  
The StackedViolin class can be used to to control several visual parameters not available in this function.

[`rank_genes_groups_stacked_violin()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_stacked_violin.html#scanpy.pl.rank_genes_groups_stacked_violin "scanpy.pl.rank_genes_groups_stacked_violin")  
using the [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") function.

Examples

Visualization of violin plots of a few genes grouped by the category `bulk_labels`:

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
    sc.pl.stacked_violin(adata, markers, groupby='bulk_labels', dendrogram=True)

    WARNING: dendrogram data not found (using key=dendrogram_bulk_labels). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.

![](https://scanpy.scverse.org/en/stable/_images/7995d44bd7308d0c0e5c8313db09a54524762c9ab2a433088f036f6bde138eec.png)

Same visualization but passing var_names as dict, which adds a grouping of the genes on top of the image:

    markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
    sc.pl.stacked_violin(adata, markers, groupby='bulk_labels', dendrogram=True)

    WARNING: Groups are not reordered because the `groupby` categories and the `var_group_labels` are different.
    categories: CD4+/CD25 T Reg, CD4+/CD45RA+/CD25- Naive T, CD4+/CD45RO+ Memory, etc.
    var_group_labels: T-cell, B-cell, myeloid

![](https://scanpy.scverse.org/en/stable/_images/c69fc4ef6ba69bb6ce0d72a7c293e17aaeb9696ae7320523026e7289bf48861e.png)

Get StackedViolin object for fine tuning

    vp = sc.pl.stacked_violin(adata, markers, 'bulk_labels', return_fig=True)
    vp.add_totals().style(ylim=(0,5)).show()

![](https://scanpy.scverse.org/en/stable/_images/aea834267d7674fa12e809f7bd98125eb30cccdabd1150345c8bfbe196f33878.png)

The axes used can be obtained using the get_axes() method:

    axes_dict = vp.get_axes()
    print(axes_dict)
