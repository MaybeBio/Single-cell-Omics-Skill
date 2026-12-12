# scanpy.pl.tracksplot

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.tracksplot.html

Note

Both backends are accessible as `scanpy.pl.tracksplot`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.tracksplot(*adata*, */*, *vdims*, *\**, *kdim=None*, *color=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_core.py#L265-L326)  
Tracksplot.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

**vdims** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]  
The value dimensions (one per curve).

**kdim** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The key dimension (inferred if `None`).

**color** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The color dimension.

Return type:  
[`NdLayout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.NdLayout "(in HoloViews v1.23.2)")

Returns:  
A [`NdLayout`](https://holoviews.org/reference_manual/holoviews.html#holoviews.NdLayout "(in HoloViews v1.23.2)") containing [`Curve`](https://holoviews.org/reference_manual/holoviews.html#holoviews.Curve "(in HoloViews v1.23.2)") objects.

Examples

bokeh

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.tracksplot(
    adata, A.X[:, markers], color=A.obs["bulk_labels"]
).opts(hv.opts.Curve(aspect=20))
```

matplotlib

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.tracksplot(
    adata, A.X[:, markers], color=A.obs["bulk_labels"]
).opts(hv.opts.Curve(aspect=20))
```

! plotly

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
markers = ["C1QA", "PSAP", "CD79A", "CD79B", "CST3", "LYZ"]
sc.pl.tracksplot(
    adata, A.X[:, markers], color=A.obs["bulk_labels"]
).opts(hv.opts.Curve(aspect=20))
```

Legacy (matplotlib)

scanpy.pl.tracksplot(*adata*, *var_names*, *groupby*, *\**, *use_raw=None*, *log=False*, *dendrogram=False*, *gene_symbols=None*, *var_group_positions=None*, *var_group_labels=None*, *layer=None*, *show=None*, *save=None*, *figsize=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L1485-L1743)  
Compact plot of expression of a list of genes.

In this type of plot each var_name is plotted as a filled line plot where the y values correspond to the var_name values and x is each of the cells. Best results are obtained when using raw counts that are not log.

`groupby` is required to sort and order the values using the respective group and should be a categorical value.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**var_names** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\]  
`var_names` should be a valid subset of `adata.var_names` or, when `gene_symbols` is set, of the `adata.var[gene_symbols]` column. When `use_raw` is in effect, `adata.raw.var` is used instead of `adata.var`. If `var_names` is a mapping, then the key is used as label to group the values (see `var_group_labels`). The mapping values should be sequences of valid `var_names`. In this case either coloring or ‘brackets’ are used for the grouping of var names depending on the plot. When `var_names` is a mapping, then the `var_group_labels` and `var_group_positions` are set.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The key of the observation grouping to consider.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use `raw` attribute of `adata` if present.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot on logarithmic axis.

**num_categories**  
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

**var_group_rotation**  
Label rotation degrees. By default, labels larger than 4 characters are rotated 90 degrees.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If `use_raw=False` is set, then `adata.X` is plotted. If `layer` is set to a valid layer name, then the layer is plotted. `layer` takes precedence over `use_raw`.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax**  
A matplotlib axes object. Only works if plotting a single component.

**\*\*kwds**  
Are passed to [`heatmap()`](https://seaborn.pydata.org/generated/seaborn.heatmap.html#seaborn.heatmap "(in seaborn v0.13.2)").

Return type:  
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
A list of [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)").

Examples

Using var_names as list:

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ']
    sc.pl.tracksplot(adata, markers, groupby='bulk_labels', dendrogram=True)

    WARNING: dendrogram data not found (using key=dendrogram_bulk_labels). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.

![](https://scanpy.scverse.org/en/stable/_images/703ce63afc13eda8afe022419c32ca901b0c08b4be95f757efaf2f900212c13f.png)

Using var_names as dict:

    markers = {'T-cell': 'CD3D', 'B-cell': 'CD79A', 'myeloid': 'CST3'}
    sc.pl.tracksplot(adata, markers, groupby='bulk_labels', dendrogram=True)

    WARNING: Groups are not reordered because the `groupby` categories and the `var_group_labels` are different.
    categories: CD4+/CD25 T Reg, CD4+/CD45RA+/CD25- Naive T, CD4+/CD45RO+ Memory, etc.
    var_group_labels: T-cell, B-cell, myeloid

![](https://scanpy.scverse.org/en/stable/_images/4882baf1e8a6f1d82a782d5edc29c2867b02494b9c5ca7a3de345697dd4d794a.png)

See also

[`pl.rank_genes_groups_tracksplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_tracksplot.html#scanpy.pl.rank_genes_groups_tracksplot "scanpy.pl.rank_genes_groups_tracksplot")  
to plot marker genes identified using the [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") function.
