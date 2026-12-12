# scanpy.queries.biomart_annotations

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.queries.biomart_annotations.html

scanpy.queries.biomart_annotations(*org*, *attrs*, *\**, *host='www.ensembl.org'*, *use_cache=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/queries/_queries.py#L82-L117)  
Retrieve gene annotations from ensembl biomart.

Parameters:  
**org** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

**attrs** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
Attributes to query biomart for.

**host** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'www.ensembl.org'`)  
A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

**use_cache** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether pybiomart should use a cache for requests. Will create a `.pybiomart.sqlite` file in current directory if used.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
Dataframe containing annotations.

Examples

Retrieve genes coordinates and chromosomes

    >>> import scanpy as sc
    >>> annot = sc.queries.biomart_annotations(
    ...     "hsapiens",
    ...     ["ensembl_gene_id", "start_position", "end_position", "chromosome_name"],
    ... ).set_index("ensembl_gene_id")
    >>> adata.var[annot.columns] = annot
