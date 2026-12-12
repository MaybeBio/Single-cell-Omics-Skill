# scanpy.pl.rank_genes_groups_stacked_violin

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_stacked_violin.html

scanpy.pl.rank_genes_groups_stacked_violin(*adata*, *groups=None*, *\**, *n_genes=None*, *groupby=None*, *gene_symbols=None*, *var_names=None*, *min_logfoldchange=None*, *key=None*, *show=None*, *return_fig=False*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L959-L1020)  
Plot ranking of genes using stacked_violin plot.

(See [`stacked_violin()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html#scanpy.pl.stacked_violin "scanpy.pl.stacked_violin"))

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

**return_fig** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Returns [`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") object. Useful for fine-tuning the plot. Takes precedence over `show=False`.

**\*\*kwds**  
Are passed to [`stacked_violin()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html#scanpy.pl.stacked_violin "scanpy.pl.stacked_violin").

Returns:  
If `return_fig` is `True`, returns a [`StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") object, else if `show` is false, return axes dict

Examples

Plot top marker genes per group as a stacked violin.

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.rank_genes_groups(adata, "bulk_labels")
    sc.pl.rank_genes_groups_stacked_violin(adata, n_genes=4, min_logfoldchange=4, figsize=(8, 6))

    WARNING: dendrogram data not found (using key=dendrogram_bulk_labels). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.

![](https://scanpy.scverse.org/en/stable/_images/8aed7a9618dab94e3fc511d86ec0bc34412e4d13c469528622d3a9cd09bd02fb.png)
