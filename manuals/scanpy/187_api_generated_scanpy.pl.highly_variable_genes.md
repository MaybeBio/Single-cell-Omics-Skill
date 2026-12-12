# scanpy.pl.highly_variable_genes

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.highly_variable_genes.html

Note

Both backends are accessible as `scanpy.pl.highly_variable_genes`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.highly_variable_genes(*adata*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_pp.py#L70-L123)  
Plot dispersions used to identify highly variable genes.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The AnnData object.

Return type:  
[`Layout`](https://holoviews.org/reference_manual/holoviews.core.layout.html#holoviews.core.layout.Layout "(in HoloViews v1.23.2)")

Returns:  
A layout containing two [`Scatter`](https://holoviews.org/reference_manual/holoviews.html#holoviews.Scatter "(in HoloViews v1.23.2)") plots, one normalized and one not.

Examples

bokeh

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
sc.pp.highly_variable_genes(adata, use=A.layers["counts"])  # TODO: this should be the default
sc.pl.highly_variable_genes(adata)
```

matplotlib

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
sc.pp.highly_variable_genes(adata, use=A.layers["counts"])  # TODO: this should be the default
sc.pl.highly_variable_genes(adata)
```

! plotly

``` literal-block
import scanpy as sc

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
sc.pp.highly_variable_genes(adata, use=A.layers["counts"])  # TODO: this should be the default
sc.pl.highly_variable_genes(adata)
```

Legacy (matplotlib)

scanpy.pl.highly_variable_genes(*adata_or_result*, *\**, *log=False*, *show=None*, *highly_variable_genes=True*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_preprocessing.py#L17-L122)  
Plot dispersions or normalized variance versus means for genes.

Produces Supp. Fig. 5c of Zheng et al. (2017) and MeanVarPlot() and VariableFeaturePlot() of Seurat.

Parameters:  
**adata**  
Result of [`highly_variable_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.highly_variable_genes.html#scanpy.pp.highly_variable_genes "scanpy.pp.highly_variable_genes").

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot on logarithmic axes.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {{`'.pdf'`, `'.png'`, `'.svg'`}}.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Examples

Compute and plot highly variable genes from raw PBMC data.

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc3k()
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, min_mean=0.0125, max_mean=3, min_disp=0.5)
    sc.pl.highly_variable_genes(adata)

![](https://scanpy.scverse.org/en/stable/_images/74c41daddeddf9e004347deaaea8b0a7b180a30eaed33ed7cd94735ceddb3e3b.png)

Plot on logarithmic axes.

    sc.pl.highly_variable_genes(adata, log=True)

![](https://scanpy.scverse.org/en/stable/_images/d9353fe4b78b7f72245d6389bada18153f81c62fb0d766bd10b86b541169579c.png)
