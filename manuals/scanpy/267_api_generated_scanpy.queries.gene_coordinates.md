# scanpy.queries.gene_coordinates

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.queries.gene_coordinates.html

scanpy.queries.gene_coordinates(*org*, *gene_name*, *\**, *gene_attr='external_gene_name'*, *chr_exclude=()*, *host='www.ensembl.org'*, *use_cache=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/queries/_queries.py#L120-L171)  
Retrieve gene coordinates for specific organism through BioMart.

Deprecated: The function gene_coordinates is deprecated and will be removed in the future. Use :func:\`~scanpy.queries.biomart_annotations\` and filter its result instead.

Deprecated since version 1.13.0: Use [`biomart_annotations()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.queries.biomart_annotations.html#scanpy.queries.biomart_annotations "scanpy.queries.biomart_annotations") and filter its result instead.

Parameters:  
**org** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

**gene_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The gene symbol (e.g. “hgnc_symbol” for human) for which to retrieve coordinates.

**gene_attr** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'external_gene_name'`)  
The biomart attribute the gene symbol should show up for.

**chr_exclude** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `()`)  
A list of chromosomes to exclude from query.

**host** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'www.ensembl.org'`)  
A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

**use_cache** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether pybiomart should use a cache for requests. Will create a `.pybiomart.sqlite` file in current directory if used.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
Dataframe containing gene coordinates for the specified gene symbol.

Examples

    >>> import scanpy as sc
    >>> sc.queries.gene_coordinates("hsapiens", "MT-TF")
    FutureWarning: The function gene_coordinates is deprecated and will be removed in the future. Use :func:`~scanpy.queries.biomart_annotations` and filter its result instead.
        sc.queries.gene_coordinates("hsapiens", "MT-TF")
