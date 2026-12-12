# scanpy.queries.mitochondrial_genes

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.queries.mitochondrial_genes.html

scanpy.queries.mitochondrial_genes(*org*, *\**, *attrname='external_gene_name'*, *host='www.ensembl.org'*, *use_cache=False*, *chromosome='MT'*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/queries/_queries.py#L174-L220)  
Mitochondrial gene symbols for specific organism through BioMart.

Parameters:  
**org** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Organism to query. Must be an organism in ensembl biomart. “hsapiens”, “mmusculus”, “drerio”, etc.

**attrname** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'external_gene_name'`)  
Biomart attribute field to return. Possible values include “external_gene_name”, “ensembl_gene_id”, “hgnc_symbol”, “mgi_symbol”, and “zfin_id_symbol”.

**host** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'www.ensembl.org'`)  
A valid BioMart host URL. Alternative values include archive urls (like “grch37.ensembl.org”) or regional mirrors (like “useast.ensembl.org”).

**use_cache** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether pybiomart should use a cache for requests. Will create a `.pybiomart.sqlite` file in current directory if used.

**chromosome** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'MT'`)  
Mitochrondrial chromosome name used in BioMart for organism.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
Dataframe containing identifiers for mitochondrial genes.

Examples

    >>> import scanpy as sc
    >>> mito_gene_names = sc.queries.mitochondrial_genes("hsapiens")
    >>> mito_ensembl_ids = sc.queries.mitochondrial_genes(
    ...     "hsapiens", attrname="ensembl_gene_id"
    ... )
    >>> mito_gene_names_fly = sc.queries.mitochondrial_genes(
    ...     "dmelanogaster", chromosome="mitochondrion_genome"
    ... )
