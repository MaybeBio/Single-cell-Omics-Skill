# scanpy.pl.paga_compare

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_compare.html

scanpy.pl.paga_compare(*adata*, *basis=None*, *\**, *edges=False*, *color=None*, *alpha=None*, *groups=None*, *components=None*, *projection='2d'*, *legend_loc='on data'*, *legend_fontsize=None*, *legend_fontweight='bold'*, *legend_fontoutline=None*, *color_map=None*, *palette=None*, *frameon=False*, *size=None*, *title=None*, *right_margin=None*, *left_margin=0.05*, *show=None*, *save=None*, *title_graph=None*, *groups_graph=None*, *pos=None*, *\*\*paga_graph_params*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/paga.py#L53-L206)  
Scatter and PAGA graph side-by-side.

Consists in a scatter plot and the abstracted graph. See [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga") for all related parameters.

See [`paga_path()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_path.html#scanpy.pl.paga_path "scanpy.pl.paga_path") for visualizing gene changes along paths through the abstracted graph.

Additional parameters are as follows.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**kwds_scatter**  
Keywords for [`scatter()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.scatter.html#scanpy.pl.scatter "scanpy.pl.scatter").

**kwds_paga**  
Keywords for [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga").

Returns:  
A list of [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") if `show` is `False`.

Examples

Compute a PAGA graph on the bundled PBMC dataset and show it next to the UMAP embedding.

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.paga(adata, groups="bulk_labels")
    sc.pl.paga_compare(adata, basis="umap")

![](https://scanpy.scverse.org/en/stable/_images/3ce0597fedbe03de4f7b3154c7c90a0253bc6b3b4ba45e8b8e569b3f22146035.png)

    [<Axes: xlabel='UMAP1', ylabel='UMAP2'>, <Axes: >]
