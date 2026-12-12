# scanpy.queries.enrich

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.queries.enrich.html

scanpy.queries.enrich(*container*, *\**, *org='hsapiens'*, *gprofiler_kwargs=mappingproxy({})*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/queries/_queries.py#L223-L304)  
scanpy.queries.enrich(*adata*, *group*, *\**, *org='hsapiens'*, *key='rank_genes_groups'*, *pval_cutoff=0.05*, *log2fc_min=None*, *log2fc_max=None*, *gene_symbols=None*, *gprofiler_kwargs=mappingproxy({})*)  
Get enrichment for DE results.

This is a thin convenience wrapper around the very useful [gprofiler](https://pypi.org/project/gprofiler-official/#description).

This method dispatches on the first argument, leading to the following two signatures:

    enrich(container, ...)
    enrich(adata: AnnData, group, key: str, ...)

Where:

    enrich(adata, group, key, ...) = enrich(adata.uns[key]["names"][group], ...)

Parameters:  
**container** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\]  
Contains list of genes you’d like to search. If container is a `dict` all enrichment queries are made at once.

**adata**  
AnnData object whose group will be looked for.

**group**  
The group whose genes should be used for enrichment.

**key**  
Key in `uns` to find group under.

**org** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'hsapiens'`)  
Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

**gprofiler_kwargs** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Keyword arguments to pass to `GProfiler.profile`, see [gprofiler](https://pypi.org/project/gprofiler-official/#description). Some useful options are `no_evidences=False` which reports gene intersections, `sources=['GO:BP']` which limits gene sets to only GO biological processes and `all_results=True` which returns all results including the non-significant ones.

**\*\*kwargs**  
All other keyword arguments are passed to `sc.get.rank_genes_groups_df`. E.g. pval_cutoff, log2fc_min.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
Dataframe of enrichment results.

Examples

Using `sc.queries.enrich` on a list of genes:

    >>> import scanpy as sc
    >>> sc.queries.enrich(["KLF4", "PAX5", "SOX2", "NANOG"], org="hsapiens")
    >>> sc.queries.enrich(
    ...     {"set1": ["KLF4", "PAX5"], "set2": ["SOX2", "NANOG"]}, org="hsapiens"
    ... )

Using `sc.queries.enrich` on an [`anndata.AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object:

    >>> pbmcs = sc.datasets.pbmc68k_reduced()
    >>> sc.tl.rank_genes_groups(pbmcs, "bulk_labels")
    >>> sc.queries.enrich(pbmcs, "CD34+")
