# scanpy.pp.recipe_weinreb17

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.recipe_weinreb17.html

scanpy.pp.recipe_weinreb17(*adata*, *\**, *log=True*, *mean_threshold=0.01*, *cv_threshold=2*, *n_pcs=50*, *svd_solver='randomized'*, *rng=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_recipes/__init__.py#L21-L77)  
Normalize and filter as of \[[Weinreb *et al.*, 2017](https://scanpy.scverse.org/en/stable/references.html#id75 "Caleb Weinreb, Samuel Wolock, and Allon M Klein. Spring: a kinetic interface for visualizing high dimensional single-cell expression data. Bioinformatics, 34(7):1246–1248, dec 2017. URL: https://doi.org/10.1093/bioinformatics/btx792, doi:10.1093/bioinformatics/btx792.")\].

Deprecated: The function recipe_weinreb17 is deprecated and will be removed in the future. Compose :func:\`~scanpy.pp.normalize_total\`, :func:\`~scanpy.pp.log1p\`, :func:\`~scanpy.pp.highly_variable_genes\`, :func:\`~scanpy.pp.scale\`, and :func:\`~scanpy.pp.pca\` instead.

Deprecated since version 1.13.0: Compose [`normalize_total()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.normalize_total.html#scanpy.pp.normalize_total "scanpy.pp.normalize_total"), [`log1p()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.log1p.html#scanpy.pp.log1p "scanpy.pp.log1p"), [`highly_variable_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.highly_variable_genes.html#scanpy.pp.highly_variable_genes "scanpy.pp.highly_variable_genes"), [`scale()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scale.html#scanpy.pp.scale "scanpy.pp.scale"), and [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca") instead.

Expects non-logarithmized data. If using logarithmized data, pass `log=False`.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Logarithmize data?

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy if true.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
