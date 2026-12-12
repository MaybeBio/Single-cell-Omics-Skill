# scanpy.tl.filter_rank_genes_groups

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.filter_rank_genes_groups.html

scanpy.tl.filter_rank_genes_groups(*adata*, *\**, *key=None*, *groupby=None*, *use=None*, *use_raw=None*, *min_in_group_fraction=0.25*, *min_fold_change=1*, *max_out_group_fraction=0.5*, *compare_abs=False*, *out=False*, *key_added=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_rank_genes_groups.py#L1101-L1309)  
Filter out genes based on two criteria.

1.  log fold change and

2.  fraction of genes expressing the gene within and outside the `groupby` categories.

See [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

Results are stored in `adata.uns['rank_genes_groups_filtered']` (see `out`).

To preserve the original structure of adata.uns\[‘rank_genes_groups’\], filtered genes are set to `NaN`.

The log2 fold changes and fractions of expressing cells are taken from the [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") results if they are stored there (`'logfoldchanges'`, and `'pts'` and `'pts_rest'` if `pts=True` was passed), `groupby` and `use_raw` are the same as for that call, and it compared each group to `reference='rest'`. Otherwise, they are computed from the expression values, comparing each group to all other cells.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix containing the results of [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The key in `adata.uns` where the results of [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") are stored (its `key_added`). Defaults to `'rank_genes_groups'`.

**groupby** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The key of the observations grouping to consider. Defaults to the one used for [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to compute fractions and fold changes from. Defaults to `A.X` (or `adata.raw`, see `use_raw`). Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`. Unlike `use_raw`, it is not taken from the results.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: [`raw`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.raw.html#anndata.AnnData.raw "(in anndata v0.13.3.post0)") is deprecated. Keep the data in a layer instead.

Use `raw` attribute of `adata` when fractions or fold changes are computed. Defaults to the value used for [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups"), or to `False` if `use` is specified.

**min_in_group_fraction** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.25`)  
Only keep genes expressed (i.e. with a non-zero value) in more than this fraction of the cells in the group.

**min_fold_change** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1`)  
Only keep genes whose log2 fold change between the group and all other cells is greater than this. See `compare_abs`.

**max_out_group_fraction** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.5`)  
Only keep genes expressed in less than this fraction of the cells outside the group.

**compare_abs** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `True`, compare absolute values of log fold change with `min_fold_change`.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the filtered results. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the filtered results is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `.uns['rank_genes_groups_filtered']`.

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of the [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entry to write to instead (until there are `.uns` accessors).

Return type:  
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Same output as [`scanpy.tl.rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups") but with filtered genes names set to `nan`. Returned as a [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") if `out=True`, else `None`.

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> sc.tl.rank_genes_groups(adata, "bulk_labels", method="wilcoxon")
    >>> sc.tl.filter_rank_genes_groups(adata, min_fold_change=3)
    >>> # visualize results
    >>> sc.pl.rank_genes_groups(adata, key="rank_genes_groups_filtered")
    >>> # visualize results using dotplot
    >>> sc.pl.rank_genes_groups_dotplot(adata, key="rank_genes_groups_filtered")
