# scanpy.pl.rank_genes_groups_violin

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_violin.html

scanpy.pl.rank_genes_groups_violin(*adata*, *groups=None*, *\**, *n_genes=20*, *gene_names=None*, *gene_symbols=None*, *use_raw=None*, *key=None*, *split=True*, *density_norm='width'*, *strip=True*, *jitter=True*, *size=1*, *ax=None*, *show=None*, *save=None*, *scale=density_norm*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L1152-L1289)  
Plot ranking of genes for all tested comparisons.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**groups** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
List of group names.

**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)  
Number of genes to show. Is ignored if `gene_names` is passed.

**gene_names** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
List of genes to plot. Is only useful if interested in a custom gene list, which is not the result of [`scanpy.tl.rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

**gene_symbols** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key for field in `.var` that stores gene symbols if you do not want to use `.var_names` displayed in the plot.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use `raw` attribute of `adata` if present. Defaults to the value that was used in [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

**split** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to split the violins or not.

**density_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'area'`, `'count'`, `'width'`\] (default: `'width'`)  
See [`violinplot()`](https://seaborn.pydata.org/generated/seaborn.violinplot.html#seaborn.violinplot "(in seaborn v0.13.2)").

**strip** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Show a strip plot on top of the violin plot.

**jitter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If set to 0, no points are drawn. See [`stripplot()`](https://seaborn.pydata.org/generated/seaborn.stripplot.html#seaborn.stripplot "(in seaborn v0.13.2)").

**size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)  
Size of the jitter points.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object. Only works if plotting a single component.

Examples

Plot violin distributions of top-ranked genes per group.

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.rank_genes_groups(adata, "bulk_labels")
    sc.pl.rank_genes_groups_violin(adata, groups=["CD34+"], n_genes=5)

![](https://scanpy.scverse.org/en/stable/_images/1ba35f05f143b64fba35e714cd78bed445ba94b19232b689dbe0121468982194.png)
