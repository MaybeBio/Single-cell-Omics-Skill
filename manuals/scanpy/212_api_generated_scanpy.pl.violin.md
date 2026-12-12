# scanpy.pl.violin

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.violin.html

Note

Both backends are accessible as `scanpy.pl.violin`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.violin(*adata*, */*, *vdims*, *\**, *kdims=()*, *color=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_core.py#L404-L509)  
Shortcut for a violin plot.

Overloads:  
- **adata** ([`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")), /, **vdims** ([`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")), \*, **kdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) = `()`, **color** ([`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → [`Violin`](https://holoviews.org/reference_manual/holoviews.element.stats.html#holoviews.element.stats.Violin "(in HoloViews v1.23.2)")

- **adata** ([`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")), /, **vdims** ([`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")), \*, **kdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) = `()`, **color** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) → [`Layout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.Layout "(in HoloViews v1.23.2)")

- **adata** ([`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")), /, **vdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]), \*, **kdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) = `()`, **color** ([`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → [`Layout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.Layout "(in HoloViews v1.23.2)")

- **adata** ([`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")), /, **vdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]), \*, **kdims** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) = `()`, **color** ([`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\]) → [`NdLayout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.NdLayout "(in HoloViews v1.23.2)")

If `vdims` is an `AdDim`, a single violin is returned:

    hv.Violin(adata, kdims, [vdims, color]).opts(violin_fill_color=color, ...)

If either `vdims` or `color` is a collection (not both), a layout is returned:

    hv.Layout([violin(adata, kdims, vdim, ...) for vdim in vdims]).opts(...)

If both are collections, a 2D [`NdLayout`](https://holoviews.org/reference_manual/holoviews.html#holoviews.NdLayout "(in HoloViews v1.23.2)") grid is returned, one violin per `(vdim, color)` combination.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

**vdims** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\] \| [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")  
The value dimension(s). If a collection is passed, multiple plots are created (see above).

**kdims** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\] (default: `()`)  
The key dimensions (`color` will be added automatically).

**color** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The (categorical) color dimension: for each category, a violin is drawn. If a collection is passed, multiple plots are created (see above).

Returns:  
A [`Violin`](https://holoviews.org/reference_manual/holoviews.html#holoviews.Violin "(in HoloViews v1.23.2)") plot or a [`Layout`](https://holoviews.org/reference_manual/holoviews.html#holoviews.Layout "(in HoloViews v1.23.2)") / [`NdLayout`](https://holoviews.org/reference_manual/holoviews.html#holoviews.NdLayout "(in HoloViews v1.23.2)") containing multiple violin plots.

Examples

bokeh

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
sc.pl.violin(adata, A.obs[["percent_mito", "n_counts", "n_genes"]]).opts(
    hv.opts.Violin(ylim=(0, None))
)
```

matplotlib

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
sc.pl.violin(adata, A.obs[["percent_mito", "n_counts", "n_genes"]]).opts(
    hv.opts.Violin(ylim=(0, None))
)
```

! plotly

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
sc.pl.violin(adata, A.obs[["percent_mito", "n_counts", "n_genes"]]).opts(
    hv.opts.Violin(ylim=(0, None))
)
```

bokeh

    sc.pl.violin(adata, A.obs["S_score"], color=A.obs["bulk_labels"]).opts(
        width=500, xrotation=30
    )

matplotlib

    sc.pl.violin(adata, A.obs["S_score"], color=A.obs["bulk_labels"]).opts(
        width=500, xrotation=30
    )

! plotly

    sc.pl.violin(adata, A.obs["S_score"], color=A.obs["bulk_labels"]).opts(
        width=500, xrotation=30
    )

bokeh

    sc.pl.violin(
        adata,
        vdims=A.obs[["percent_mito", "n_counts", "n_genes"]],
        color=A.obs[["phase", "louvain"]],
    )

matplotlib

    sc.pl.violin(
        adata,
        vdims=A.obs[["percent_mito", "n_counts", "n_genes"]],
        color=A.obs[["phase", "louvain"]],
    )

! plotly

    sc.pl.violin(
        adata,
        vdims=A.obs[["percent_mito", "n_counts", "n_genes"]],
        color=A.obs[["phase", "louvain"]],
    )

Legacy (matplotlib)

scanpy.pl.violin(*adata*, *keys*, *groupby=None*, *\**, *log=False*, *use_raw=None*, *stripplot=True*, *jitter=True*, *size=1*, *layer=None*, *density_norm='width'*, *order=None*, *multi_panel=False*, *ncols=None*, *xlabel=''*, *ylabel=None*, *rotation=None*, *show=None*, *ax=None*, *save=None*, *scale=density_norm*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L720-L1017)  
Violin plot.

Wraps [`seaborn.violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)") for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)").

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**keys** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
Keys for accessing variables of `.var_names` or fields of `.obs`.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The key of the observation grouping to consider.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot on logarithmic axis.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether to use `raw` attribute of `adata`. Defaults to `True` if `.raw` is present.

**stripplot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Add a stripplot on top of the violin plot. See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**jitter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Add jitter to the stripplot (only when stripplot is True) See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)  
Size of the jitter points.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the AnnData object layer that wants to be plotted. By default adata.raw.X is plotted. If `use_raw=False` is set, then `adata.X` is plotted. If `layer` is set to a valid layer name, then the layer is plotted. `layer` takes precedence over `use_raw`.

**density_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'area'`, `'count'`, `'width'`\] (default: `'width'`)  
The method used to scale the width of each violin. If ‘width’ (the default), each violin will have the same width. If ‘area’, each violin will have the same area. If ‘count’, a violin’s width corresponds to the number of observations.

**order** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Order in which to show the categories.

**multi_panel** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Display keys in multiple panels also when `groupby is not None`.

**ncols** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of panels per row. If `None` (default), all panels are placed in a single row (the original layout). If set to an integer, panels wrap into a grid with this many columns. Effective in the `multi_panel=True` path (no `groupby`) and in the multi-key `groupby` path; ignored when only a single panel would be produced.

**xlabel** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `''`)  
Label of the x axis. Defaults to `groupby` if `rotation` is `None`, otherwise, no label is shown.

**ylabel** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Label of the y axis. If `None` and `groupby` is `None`, defaults to `'value'`. If `None` and `groubpy` is not `None`, defaults to `keys`.

**rotation** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Rotation of xtick labels.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

**\*\*kwds**  
Are passed to [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)").

Return type:  
[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`FacetGrid`](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html#seaborn.FacetGrid "(in seaborn v0.13.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
A [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") object if `ax` is `None` else `None`.

Examples

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    sc.pl.violin(adata, keys='S_score')

![](https://scanpy.scverse.org/en/stable/_images/c891976fb14751e06a9a77d017b93e95fc86b944c45d13dac57284e0d18d7ff7.png)

Plot by category. Rotate x-axis labels so that they do not overlap.

    sc.pl.violin(adata, keys='S_score', groupby='bulk_labels', rotation=90)

![](https://scanpy.scverse.org/en/stable/_images/d901623013810bad50a7c49b0c1a77dfa9407ba250879aa060a01864a0f4dd84.png)

Set order of categories to be plotted or select specific categories to be plotted.

    groupby_order = ['CD34+', 'CD19+ B']
    sc.pl.violin(adata, keys='S_score', groupby='bulk_labels', rotation=90,
        order=groupby_order)

![](https://scanpy.scverse.org/en/stable/_images/bfb1f3de2d4048d82a96ece3025da6d5bdd5ce15b3c49835c1be12410bca3ab4.png)

Plot multiple keys.

    sc.pl.violin(adata, keys=['S_score', 'G2M_score'], groupby='bulk_labels',
        rotation=90)

![](https://scanpy.scverse.org/en/stable/_images/0b11a872f77c5426f624078a8687f488622333984b759a8b8a3d26785198ebd6.png)

For large datasets consider omitting the overlaid scatter plot.

    sc.pl.violin(adata, keys='S_score', stripplot=False)

![](https://scanpy.scverse.org/en/stable/_images/169ba9df560614b13f1950057ddf35d29a964fd0f303ed32edd5cdeb338c2f01.png)

Wrap multiple keys into a 2-column grid.

    sc.pl.violin(adata, keys=['S_score', 'G2M_score', 'n_counts'],
        multi_panel=True, ncols=2)

![](https://scanpy.scverse.org/en/stable/_images/3a1a136bf0177cb8073530ba43a2c7bf13acc7b22f4116f4b4edff1cf3eb1c6b.png)

See also

[`pl.stacked_violin`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html#scanpy.pl.stacked_violin "scanpy.pl.stacked_violin")
