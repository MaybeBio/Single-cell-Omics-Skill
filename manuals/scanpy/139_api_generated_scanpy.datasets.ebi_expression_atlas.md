# scanpy.datasets.ebi_expression_atlas

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.ebi_expression_atlas.html

scanpy.datasets.ebi_expression_atlas(*accession*, *\**, *filter_boring=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_ebi_expression_atlas.py#L111-L173)  
Load a dataset from the EBI Single Cell Expression Atlas.

The [atlas](https://www.ebi.ac.uk/gxa/sc/experiments) can be browsed online to find the `accession` you want. Downloaded datasets are saved in the directory specified by [`datasetdir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.datasetdir "scanpy.settings.datasetdir").

Parameters:  
**accession** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Dataset accession. Like `E-GEOD-98816` or `E-MTAB-4888`. This can be found in the url on the datasets page, for example [E-GEOD-98816](https://www.ebi.ac.uk/gxa/sc/experiments/E-GEOD-98816/results/tsne).

**filter_boring** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether boring labels in `.obs` should be automatically removed, such as labels with a single or [`n_obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.n_obs.html#anndata.AnnData.n_obs "(in anndata v0.13.3.post0)") distinct values.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Example

    >>> import scanpy as sc
    >>> sc.datasets.ebi_expression_atlas("E-ENAD-19")
    AnnData object with n_obs × n_vars = 26 × 3644
        obs: 'Sample Characteristic[organism]', 'Sample Characteristic Ontology Term[organism]', ..., 'Factor Value[single cell identifier]', 'Factor Value Ontology Term[single cell identifier]'
        layers: None (.X)
