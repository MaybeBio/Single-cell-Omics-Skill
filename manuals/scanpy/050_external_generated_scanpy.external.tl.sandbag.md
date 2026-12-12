# scanpy.external.tl.sandbag

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.sandbag.html

scanpy.external.tl.sandbag(*adata*, *annotation=None*, *\**, *fraction=0.65*, *filter_genes=None*, *filter_samples=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_pypairs.py#L24-L95)  
Calculate marker pairs of genes \[[Fechtner, 2018](https://scanpy.scverse.org/en/stable/references.html#id19 "Ron Fechtner. Pypairs - a python scrna-seq classifier. https://github.com/rfechtner/pypairs, 2018. URL: https://github.com/rfechtner/pypairs."), [Scialdone *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id59 "Antonio Scialdone, Kedar N. Natarajan, Luis R. Saraiva, Valentina Proserpio, Sarah A. Teichmann, Oliver Stegle, John C. Marioni, and Florian Buettner. Computational assignment of cell-cycle stage from single-cell transcriptome data. Methods, 85:54–61, sep 2015. URL: https://doi.org/10.1016/j.ymeth.2015.06.021, doi:10.1016/j.ymeth.2015.06.021.")\].

Deprecated: The function sandbag is deprecated and will be removed in the future. For cell cycle scoring, use :func:\`scanpy.tl.score_genes_cell_cycle\` instead.

Deprecated since version 1.13.0: For cell cycle scoring, use [`scanpy.tl.score_genes_cell_cycle()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes_cell_cycle.html#scanpy.tl.score_genes_cell_cycle "scanpy.tl.score_genes_cell_cycle") instead.

Calculates the pairs of genes serving as marker pairs for each phase, based on a matrix of gene counts and an annotation of known phases.

This reproduces the approach of Scialdone *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id59 "Antonio Scialdone, Kedar N. Natarajan, Luis R. Saraiva, Valentina Proserpio, Sarah A. Teichmann, Oliver Stegle, John C. Marioni, and Florian Buettner. Computational assignment of cell-cycle stage from single-cell transcriptome data. Methods, 85:54–61, sep 2015. URL: https://doi.org/10.1016/j.ymeth.2015.06.021, doi:10.1016/j.ymeth.2015.06.021.")\] in the implementation of Fechtner \[[2018](https://scanpy.scverse.org/en/stable/references.html#id19 "Ron Fechtner. Pypairs - a python scrna-seq classifier. https://github.com/rfechtner/pypairs, 2018. URL: https://github.com/rfechtner/pypairs.")\].

More information and bug reports [here](https://github.com/rfechtner/pypairs).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**annotation** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Mapping from category to genes, e.g. `{'phase': [Gene1, ...]}`. Defaults to `data.vars['category']`.

**fraction** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.65`)  
Fraction of cells per category where marker criteria must be satisfied.

**filter_genes** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Genes for sampling the reference set. Defaults to all genes.

**filter_samples** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Cells for sampling the reference set. Defaults to all samples.

Return type:  
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\]\]

Returns:  
A dict mapping from category to lists of marker pairs, e.g.: `{'Category_1': [(Gene_1, Gene_2), ...], ...}`.

Examples

    >>> from scanpy.external.tl import sandbag
    >>> from pypairs import datasets
    >>> adata = datasets.leng15()
    >>> marker_pairs = sandbag(adata, fraction=0.5)
    FutureWarning: The function sandbag is deprecated and will be removed in the future. For cell cycle scoring, use :func:`scanpy.tl.score_genes_cell_cycle` instead.
        marker_pairs = sandbag(adata, fraction=0.5)
