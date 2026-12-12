# scanpy.pl.rank_genes_groups_dotplot

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_dotplot.html

scanpy.pl.rank_genes_groups_dotplot(*adata*, *groups=None*, *\**, *n_genes=None*, *groupby=None*, *values_to_plot=None*, *var_names=None*, *gene_symbols=None*, *min_logfoldchange=None*, *key=None*, *show=None*, *return_fig=False*, *save=None*, *\*\*kwds*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L814-L956)  
Plot ranking of genes using dotplot plot (see [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")).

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

**values_to_plot** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'scores'`, `'logfoldchanges'`, `'pvals'`, `'pvals_adj'`, `'log10_pvals'`, `'log10_pvals_adj'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Instead of the mean gene value, plot the values computed by `sc.rank_genes_groups`. The options are: \[‘scores’, ‘logfoldchanges’, ‘pvals’, ‘pvals_adj’, ‘log10_pvals’, ‘log10_pvals_adj’\]. When plotting logfoldchanges a divergent colormap is recommended. See examples below.

**var_names** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Genes to plot. Sometimes is useful to pass a specific list of var names (e.g. genes) to check their fold changes or p-values, instead of the top/bottom genes. The var_names could be a dictionary or a list as in [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot") or [`matrixplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.matrixplot.html#scanpy.pl.matrixplot "scanpy.pl.matrixplot"). See examples below.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}. (deprecated in favour of `sc.pl.plot(show=False).figure.savefig()`).

**ax**  
A matplotlib axes object. Only works if plotting a single component.

**return_fig** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Returns [`DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot") object. Useful for fine-tuning the plot. Takes precedence over `show=False`.

**\*\*kwds**  
Are passed to [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot").

Returns:  
If `return_fig` is `True`, returns a [`DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot") object, else if `show` is false, return axes dict

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc68k_reduced()
    sc.tl.rank_genes_groups(adata, 'bulk_labels', n_genes=adata.raw.shape[1])

Plot top 2 genes per group.

    sc.pl.rank_genes_groups_dotplot(adata,n_genes=2)

    WARNING: dendrogram data not found (using key=dendrogram_bulk_labels). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.

![](https://scanpy.scverse.org/en/stable/_images/dcd5606269a9b41896da97b5fd2c9c4301762436cc90ca3c2a05632c724cca5a.png)

Plot with scaled expressions for easier identification of differences.

    sc.pl.rank_genes_groups_dotplot(adata, n_genes=2, standard_scale='var')

![](https://scanpy.scverse.org/en/stable/_images/f1ed964000d0e529116fca2e816c52ffb781f2aa2d101bed96c3bd611a52d2d5.png)

Plot `logfoldchanges` instead of gene expression. In this case a diverging colormap like `bwr` or `seismic` works better. To center the colormap in zero, the minimum and maximum values to plot are set to -4 and 4 respectively. Also, only genes with a log fold change of 3 or more are shown.

    sc.pl.rank_genes_groups_dotplot(
        adata,
        n_genes=4,
        values_to_plot="logfoldchanges", cmap='bwr',
        vmin=-4,
        vmax=4,
        min_logfoldchange=3,
        colorbar_title='log fold change'
    )

![](https://scanpy.scverse.org/en/stable/_images/eda5a8c0ae15de5dce19fea93690fed01cd706d2b7be386f057468d4c9f12362.png)

Also, the last genes can be plotted. This can be useful to identify genes that are lowly expressed in a group. For this `n_genes=-4` is used

    sc.pl.rank_genes_groups_dotplot(
        adata,
        n_genes=-4,
        values_to_plot="logfoldchanges",
        cmap='bwr',
        vmin=-4,
        vmax=4,
        min_logfoldchange=3,
        colorbar_title='log fold change',
    )

![](https://scanpy.scverse.org/en/stable/_images/a843e544945e4b9a173fd1c43893ea21ed6190dfbcacdbfcc2f25bee9a2ede9d.png)

A list specific genes can be given to check their log fold change. If a dictionary, the dictionary keys will be added as labels in the plot.

    var_names = {'T-cell': ['CD3D', 'CD3E', 'IL32'],
                  'B-cell': ['CD79A', 'CD79B', 'MS4A1'],
                  'myeloid': ['CST3', 'LYZ'] }
    sc.pl.rank_genes_groups_dotplot(
        adata,
        var_names=var_names,
        values_to_plot="logfoldchanges",
        cmap='bwr',
        vmin=-4,
        vmax=4,
        min_logfoldchange=3,
        colorbar_title='log fold change',
    )

    WARNING: Groups are not reordered because the `groupby` categories and the `var_group_labels` are different.
    categories: CD4+/CD25 T Reg, CD4+/CD45RA+/CD25- Naive T, CD4+/CD45RO+ Memory, etc.
    var_group_labels: T-cell, B-cell, myeloid

![](https://scanpy.scverse.org/en/stable/_images/b6737f46786b05fdf9d43da64d93fa6d1d5f4160bc9c82b29b5b52fddcd8da13.png)

See also

[`tl.rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups")
