# scanpy.pl.rank_genes_groups

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups.html

scanpy.pl.rank_genes_groups(*adata*, *groups=None*, *\**, *n_genes=20*, *gene_symbols=None*, *key='rank_genes_groups'*, *fontsize=8*, *ncols=4*, *sharey=True*, *show=None*, *ax=None*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L341-L503)  
Plot ranking of genes.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**groups** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The groups for which to show the gene ranking.

**gene_symbols** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key for field in `.var` that stores gene symbols if you do not want to use `.var_names`.

**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)  
Number of genes to show.

**fontsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `8`)  
Fontsize for gene names.

**ncols** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `4`)  
Number of panels shown per row.

**sharey** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Controls if the y-axis of each panels should be shared. But passing `sharey=False`, each panel has its own y-axis range.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

Return type:  
[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
List of each group’s matplotlib axis or `None` if `show=True`.

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.pl.rank_genes_groups(adata)

![](https://scanpy.scverse.org/en/stable/_images/16a73dd822025acc6891a5e6fbfd6f1e7bbb5e8bdcbf2a195584845c769a17e9.png)

Plot top 10 genes (default 20 genes)

    sc.pl.rank_genes_groups(adata, n_genes=10)

![](https://scanpy.scverse.org/en/stable/_images/290c75c701b8da1cf703a47937493760be178d11cb9da9e2e0818e4182b4f17c.png)

See also

[`tl.rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups")
