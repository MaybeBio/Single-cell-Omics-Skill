# scanpy.pl.rank_genes_groups_heatmap

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_heatmap.html

scanpy.pl.rank_genes_groups_heatmap(*adata*, *groups=None*, *\**, *n_genes=None*, *groupby=None*, *gene_symbols=None*, *var_names=None*, *min_logfoldchange=None*, *key=None*, *show=None*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L693-L760)  
Plot ranking of genes using heatmap plot (see [`heatmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html#scanpy.pl.heatmap "scanpy.pl.heatmap")).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**groups** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The groups for which to show the gene ranking.

**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of genes to show. This can be a negative number to show for example the down regulated genes. eg: num_genes=-10. Is ignored if `gene_names` is passed.

**gene_symbols** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Column name in `.var` DataFrame that stores gene symbols. By default `var_names` refer to the index column of the `.var` DataFrame. Setting this option allows alternative names to be used.

**groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The key of the observation grouping to consider. By default, the groupby is chosen from the rank genes groups parameter but other groupby options can be used. It is expected that groupby is a categorical. If groupby is not a categorical observation, it would be subdivided into `num_categories` (see [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")).

**min_logfoldchange** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Value to filter genes in groups if their logfoldchange is less than the min_logfoldchange

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key used to store the ranking results in `adata.uns`.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax**  
A matplotlib axes object. Only works if plotting a single component.

**\*\*kwds**  
Are passed to [`heatmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html#scanpy.pl.heatmap "scanpy.pl.heatmap").

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.rank_genes_groups(adata, 'bulk_labels')
    sc.pl.rank_genes_groups_heatmap(adata)

    WARNING: dendrogram data not found (using key=dendrogram_bulk_labels). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.
    WARNING: Gene labels are not shown when more than 50 genes are visualized. To show gene labels set `show_gene_labels=True`

![](https://scanpy.scverse.org/en/stable/_images/71e1af348f803fb47cfb50413c3b7cc96ab471a213735339820896b524e3a61a.png)

Show gene names per group on the heatmap

    sc.pl.rank_genes_groups_heatmap(adata, show_gene_labels=True)

![](https://scanpy.scverse.org/en/stable/_images/a9718532fb5c072090d2a94585e2f8d1f08b65ff078b2cfe1c5ea6e97544b0dd.png)

Plot top 5 genes per group (default 10 genes)

    sc.pl.rank_genes_groups_heatmap(adata, n_genes=5, show_gene_labels=True)

![](https://scanpy.scverse.org/en/stable/_images/57121daba55d52c25937cf832bdcd9fdb1336a45a0b053ecbaa36c1dd1d6a4cf.png)

See also

[`tl.rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups"), [`tl.dendrogram`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram")
