# scanpy.external.tl.cyclone

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.cyclone.html

scanpy.external.tl.cyclone(*adata*, *marker_pairs=None*, *\**, *iterations=1000*, *min_iter=100*, *min_pairs=50*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_pypairs.py#L98-L164)  
Assign scores and predicted class to observations \[[Scialdone *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id59 "Antonio Scialdone, Kedar N. Natarajan, Luis R. Saraiva, Valentina Proserpio, Sarah A. Teichmann, Oliver Stegle, John C. Marioni, and Florian Buettner. Computational assignment of cell-cycle stage from single-cell transcriptome data. Methods, 85:54–61, sep 2015. URL: https://doi.org/10.1016/j.ymeth.2015.06.021, doi:10.1016/j.ymeth.2015.06.021.")\] \[[Fechtner, 2018](https://scanpy.scverse.org/en/stable/references.html#id19 "Ron Fechtner. Pypairs - a python scrna-seq classifier. https://github.com/rfechtner/pypairs, 2018. URL: https://github.com/rfechtner/pypairs.")\].

Deprecated: The function cyclone is deprecated and will be removed in the future. For cell cycle scoring, use :func:\`scanpy.tl.score_genes_cell_cycle\` instead.

Deprecated since version 1.13.0: For cell cycle scoring, use [`scanpy.tl.score_genes_cell_cycle()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes_cell_cycle.html#scanpy.tl.score_genes_cell_cycle "scanpy.tl.score_genes_cell_cycle") instead.

Calculates scores for each observation and each phase and assigns prediction based on marker pairs indentified by [`sandbag()`](https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.sandbag.html#scanpy.external.tl.sandbag "scanpy.external.tl.sandbag").

This reproduces the approach of Scialdone *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id59 "Antonio Scialdone, Kedar N. Natarajan, Luis R. Saraiva, Valentina Proserpio, Sarah A. Teichmann, Oliver Stegle, John C. Marioni, and Florian Buettner. Computational assignment of cell-cycle stage from single-cell transcriptome data. Methods, 85:54–61, sep 2015. URL: https://doi.org/10.1016/j.ymeth.2015.06.021, doi:10.1016/j.ymeth.2015.06.021.")\] in the implementation of Fechtner \[[2018](https://scanpy.scverse.org/en/stable/references.html#id19 "Ron Fechtner. Pypairs - a python scrna-seq classifier. https://github.com/rfechtner/pypairs, 2018. URL: https://github.com/rfechtner/pypairs.")\].

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**marker_pairs** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Mapping of categories to lists of marker pairs. See [`sandbag()`](https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.sandbag.html#scanpy.external.tl.sandbag "scanpy.external.tl.sandbag") output.

**iterations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)  
An integer scalar specifying the number of iterations for random sampling to obtain a cycle score.

**min_iter** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)  
An integer scalar specifying the minimum number of iterations for score estimation.

**min_pairs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)  
An integer scalar specifying the minimum number of pairs for score estimation.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
A [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") with samples as index and categories as columns  
with scores for each category for each sample and a additional column with the name of the max scoring category for each sample.

If `marker_pairs` contains only the cell cycle categories G1, S and G2M an additional column `pypairs_cc_prediction` will be added. Where category S is assigned to samples where G1 and G2M score are \< 0.5.
