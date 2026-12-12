# scanpy.pl.ranking

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.ranking.html

Note

Both backends are accessible as `scanpy.pl.ranking`. The active backend is chosen by [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): the default is the legacy matplotlib backend; set it to [`scanpy.Preset.ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview") to use the HoloViews backend.

New (HoloViews)

scanpy.plotting.\_v2.ranking(*adata*, *ref*, */*, *n_points=10*, *\**, *include_lowest=True*, *label_dim=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_v2/_tl.py#L88-L179)  
Plot (e.g. PCA) score ranking.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**ref** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)")  
Dimension containing scores to rank.

**n_points** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)  
Number of points to plot.

**include_lowest** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to include the lowest-scored names in addition to the highest-scored ones.

**label_dim** [`AdDim`](https://hv-anndata.readthedocs.io/en/latest/api/hv_anndata.AdDim.html#hv_anndata.AdDim "(in hv-anndata)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Dimension to use for labels. The default is `dim`’s axis index (e.g. `A.obs.index` for `A.obs["scores"]`).

Return type:  
[`Labels`](https://holoviews.org/reference_manual/holoviews.element.annotation.html#holoviews.element.annotation.Labels "(in HoloViews v1.23.2)")

Returns:  
Holoviews plot with labels and points.

Examples

Rank genes by their loading on a principal component (replaces the legacy [`pca_loadings()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_loadings.html#scanpy.pl.pca_loadings "scanpy.pl.pca_loadings")):

bokeh

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('bokeh')

adata = sc.datasets.pbmc68k_reduced()
hv.Layout([
    sc.pl.ranking(adata, A.varm["PCs"][0]).opts(aspect=1.2),
    sc.pl.ranking(adata, A.varm["PCs"][0], include_lowest=False).opts(aspect=0.6),
]).opts(shared_axes=False)
```

matplotlib

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('matplotlib')

adata = sc.datasets.pbmc68k_reduced()
hv.Layout([
    sc.pl.ranking(adata, A.varm["PCs"][0]).opts(aspect=1.2),
    sc.pl.ranking(adata, A.varm["PCs"][0], include_lowest=False).opts(aspect=0.6),
]).opts(shared_axes=False)
```

! plotly

``` literal-block
import scanpy as sc
import holoviews as hv

sc.settings.preset = sc.Preset.ScanpyV2Preview
A = sc.pl.hv_init('plotly')

adata = sc.datasets.pbmc68k_reduced()
hv.Layout([
    sc.pl.ranking(adata, A.varm["PCs"][0]).opts(aspect=1.2),
    sc.pl.ranking(adata, A.varm["PCs"][0], include_lowest=False).opts(aspect=0.6),
]).opts(shared_axes=False)
```

Rank principal components by their explained variance ratio (replaces the legacy [`pca_variance_ratio()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_variance_ratio.html#scanpy.pl.pca_variance_ratio "scanpy.pl.pca_variance_ratio")), using [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.get.pca.html#scanpy.get.pca "scanpy.get.pca") to expose it as a `.var` column:

bokeh

    pca_adata = sc.get.pca(adata)
    sc.pl.ranking(pca_adata, A.var["variance_ratio"], include_lowest=False)

matplotlib

    pca_adata = sc.get.pca(adata)
    sc.pl.ranking(pca_adata, A.var["variance_ratio"], include_lowest=False)

! plotly

    pca_adata = sc.get.pca(adata)
    sc.pl.ranking(pca_adata, A.var["variance_ratio"], include_lowest=False)

Legacy (matplotlib)

scanpy.pl.ranking(*adata*, *attr*, *keys*, *\**, *dictionary=None*, *indices=None*, *labels=None*, *color='black'*, *n_points=30*, *log=False*, *include_lowest=False*, *show=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_anndata.py#L583-L717)  
Plot rankings.

See, for example, how this is used in pl.pca_loadings.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The data.

**attr** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'var'`, `'obs'`, `'uns'`, `'varm'`, `'obsm'`\]  
The attribute of AnnData that contains the score.

**keys** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
The scores to look up an array from the attribute of adata.

Return type:  
[`GridSpec`](https://matplotlib.org/stable/api/_as_gen/matplotlib.gridspec.GridSpec.html#matplotlib.gridspec.GridSpec "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns matplotlib gridspec with access to the axes.

Examples

Show the genes with the highest loading on the first three principal components. PCA in [`pbmc68k_reduced()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.pbmc68k_reduced.html#scanpy.datasets.pbmc68k_reduced "scanpy.datasets.pbmc68k_reduced") was computed on highly-variable genes only, so we subset to those genes before ranking.

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV1
    adata = sc.datasets.pbmc68k_reduced()
    adata_hv = adata[:, adata.var["highly_variable"]].copy()
    sc.pl.ranking(adata_hv, attr="varm", keys="PCs", indices=[0, 1, 2])

![](https://scanpy.scverse.org/en/stable/_images/b3b807da3ca1c4443eb0900815543dfca3eba94122dbf31dd9b8aba3857c37aa.png)

Include the lowest-loading genes alongside the highest.

    sc.pl.ranking(adata_hv, attr="varm", keys="PCs", indices=[0, 1, 2], include_lowest=True)

![](https://scanpy.scverse.org/en/stable/_images/25a65ff111f045bf46f2ebc8ca0230d7850bfb48e320a901b698fdcf62430a92.png)
