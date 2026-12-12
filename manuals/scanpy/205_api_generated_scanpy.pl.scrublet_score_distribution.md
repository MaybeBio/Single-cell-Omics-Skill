# scanpy.pl.scrublet_score_distribution

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.scrublet_score_distribution.html

Note

Both backends are accessible as `scanpy.pl.scrublet_score_distribution`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.scrublet_score_distribution(*adata*, *\**, *use=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_pp.py#L126-L199)  
Plot the doublet score distribution.

Plots the doublet score probability densities for observed transcriptomes and simulated doublets.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

**use** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where [`scrublet()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet.html#scanpy.pp.scrublet "scanpy.pp.scrublet") wrote its results, i.e. the `out` passed to it: `None` for the default places, or a mapping like `{'doublet_score': A.obs['score']}`.

Return type:  
[`Layout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.Layout "(in HoloViews v1.23.2)")

Returns:  
Layout containing two histograms.

Examples

bokeh

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
adata_sim = sc.pp.scrublet_simulate_doublets(adata)
sc.pp.scrublet(adata, adata_sim)
sc.pl.scrublet_score_distribution(adata)
```

matplotlib

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
adata_sim = sc.pp.scrublet_simulate_doublets(adata)
sc.pp.scrublet(adata, adata_sim)
sc.pl.scrublet_score_distribution(adata)
```

! plotly

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
adata_sim = sc.pp.scrublet_simulate_doublets(adata)
sc.pp.scrublet(adata, adata_sim)
sc.pl.scrublet_score_distribution(adata)
```

Legacy (matplotlib)

scanpy.pl.scrublet_score_distribution(*adata*, *\**, *scale_hist_obs='log'*, *scale_hist_sim='linear'*, *figsize=(8, 3)*, *return_fig=False*, *show=True*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_scrublet.py#L22-L134)  
Plot histogram of doublet scores for observed transcriptomes and simulated doublets.

The histogram for simulated doublets is useful for determining the correct doublet score threshold.

Scrublet must have been run previously with the input object.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
An AnnData object resulting from [`scrublet()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet.html#scanpy.pp.scrublet "scanpy.pp.scrublet").

**scale_hist_obs** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'linear'`, `'log'`, `'symlog'`, `'logit'`\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'log'`)  
Set y axis scale transformation in matplotlib for the plot of observed transcriptomes

**scale_hist_sim** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'linear'`, `'log'`, `'symlog'`, `'logit'`\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'linear'`)  
Set y axis scale transformation in matplotlib for the plot of simulated doublets

**figsize** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `(8, 3)`)  
width, height

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Show the plot, do not return axis.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)") or a [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}.

Return type:  
[`Figure`](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.html#matplotlib.figure.Figure "(in Matplotlib v3.11.2)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)"), [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\]\] \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)"), [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `return_fig` is True, a [`Figure`](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.html#matplotlib.figure.Figure "(in Matplotlib v3.11.2)"). If `show==False` a list of [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)").

See also

[`scrublet()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet.html#scanpy.pp.scrublet "scanpy.pp.scrublet")  
Main way of running Scrublet, runs preprocessing, doublet simulation and calling.

[`scrublet_simulate_doublets()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet_simulate_doublets.html#scanpy.pp.scrublet_simulate_doublets "scanpy.pp.scrublet_simulate_doublets")  
Run Scrublet’s doublet simulation separately for advanced usage.
