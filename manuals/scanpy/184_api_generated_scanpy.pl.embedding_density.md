# scanpy.pl.embedding_density

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.embedding_density.html

Note

Both backends are accessible as `scanpy.pl.embedding_density`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.embedding_density(*adata*, *basis*, *\**, *groupby=None*, *use=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_tl.py#L182-L241)  
Plot embedding density.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**basis** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)")  
Embedding to plot (e.g. `A.obsm["umap"]`).

**groupby** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
`groupby` as specified in [`scanpy.tl.embedding_density()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.embedding_density.html#scanpy.tl.embedding_density "scanpy.tl.embedding_density"), e.g. `A.obs["phase"]`.

**use** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where [`embedding_density()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.embedding_density.html#scanpy.tl.embedding_density "scanpy.tl.embedding_density") wrote the densities, i.e. the `out` passed to it: `None` for the default place, or an accessor like `A.obs['density']`.

Return type:  
[`Scatter`](https://holoviews.org/reference_manual/holoviews.element.chart.html#holoviews.element.chart.Scatter "(in HoloViews v1.23.2)") \| [`NdLayout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.NdLayout "(in HoloViews v1.23.2)")

Returns:  
Scatter plot if `groupby is None`, else a layout of scatter plots.

Examples

bokeh

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
sc.tl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
sc.pl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
```

matplotlib

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
sc.tl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
sc.pl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
```

! plotly

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
sc.tl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
sc.pl.embedding_density(adata, A.obsm["umap"], groupby=A.obs["phase"])
```

Legacy (matplotlib)

scanpy.pl.embedding_density(*adata*, *basis='umap'*, *\**, *key=None*, *groupby=None*, *group='all'*, *color_map='YlOrRd'*, *bg_dotsize=80*, *fg_dotsize=180*, *vmax=1*, *vmin=0*, *vcenter=None*, *norm=None*, *ncols=4*, *hspace=0.25*, *wspace=None*, *title=None*, *show=None*, *ax=None*, *return_fig=None*, *save=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L1372-L1643)  
Plot the density of cells in an embedding (per condition).

Plots the gaussian kernel density estimates (over condition) from the `sc.tl.embedding_density()` output.

This function was written by Sophie Tritschler and implemented into Scanpy by Malte Luecken.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**basis** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'umap'`)  
The embedding over which the density was calculated. This embedded representation should be found in `` adata.obsm['X_[basis]']` ``.

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the `.obs` covariate that contains the density estimates. Alternatively, pass `groupby`.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the condition used in `tl.embedding_density`. Alternatively, pass `key`.

**group** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'all'`)  
The category in the categorical observation annotation to be plotted. For example, ‘G1’ in the cell cycle ‘phase’ covariate. If all categories are to be plotted use group=’all’ (default), If multiple categories want to be plotted use a list (e.g.: \[‘G1’, ‘S’\]. If the overall density wants to be ploted set group to ‘None’.

**color_map** [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'YlOrRd'`)  
Matplolib color map to use for density plotting.

**bg_dotsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `80`)  
Dot size for background data points not in the `group`.

**fg_dotsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `180`)  
Dot size for foreground data points in the `group`.

**vmin** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0`)  
The value representing the lower limit of the color scale. Values smaller than vmin are plotted with the same color as vmin. vmin can be a number, a string, a function or `None`. If vmin is a string and has the format `pN`, this is interpreted as a vmin=percentile(N). For example vmin=’p1.5’ is interpreted as the 1.5 percentile. If vmin is function, then vmin is interpreted as the return value of the function over the list of values to plot. For example to set vmin tp the mean of the values to plot, `def my_vmin(values): return np.mean(values)` and then set `vmin=my_vmin`. If vmin is None (default) an automatic minimum value is used as defined by matplotlib `scatter` function. When making multiple plots, vmin can be a list of values, one for each plot. For example `vmin=[0.1, 'p1', None, my_vmin]`

**vmax** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1`)  
The value representing the upper limit of the color scale. The format is the same as for `vmin`.

**vcenter** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The value representing the center of the color scale. Useful for diverging colormaps. The format is the same as for `vmin`. Example: `sc.pl.umap(adata, color='TREM2', vcenter='p50', cmap='RdBu_r')`

**ncols** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `4`)  
Number of panels per row.

**wspace** [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Adjust the width of the space between multiple panels.

**hspace** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0.25`)  
Adjust the height of the space between multiple panels.

**return_fig** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Return the matplotlib figure.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

Return type:  
[`Figure`](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.html#matplotlib.figure.Figure "(in Matplotlib v3.11.2)") \| [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Examples

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.umap(adata)
    sc.tl.embedding_density(adata, 'umap', groupby='phase')

Plot all categories be default

    sc.pl.embedding_density(adata, basis='umap', key='umap_density_phase')

![](https://scanpy.scverse.org/en/stable/_images/15db078ee9fcdf5322e9835ca068fdb579b5ae6afb0bdc611dea92234d6a9840.png)

Plot selected categories

    sc.pl.embedding_density(
        adata,
        basis='umap',
        key='umap_density_phase',
        group=['G1', 'S'],
    )

![](https://scanpy.scverse.org/en/stable/_images/b3360d5891d9f54d258d08b666ad534c44a76a680e1b3e7ef476761056e7de88.png)

See also

[`tl.embedding_density`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.embedding_density.html#scanpy.tl.embedding_density "scanpy.tl.embedding_density")
