# scanpy.pp.recipe_seurat

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.recipe_seurat.html

scanpy.pp.recipe_seurat(*adata*, *\**, *log=True*, *plot=False*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_recipes/__init__.py#L80-L127)  
Normalize and filter as of Seurat \[[Satija *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id57 "Rahul Satija, Jeffrey A Farrell, David Gennert, Alexander F Schier, and Aviv Regev. Spatial reconstruction of single-cell gene expression data. Nature Biotechnology, 33(5):495–502, apr 2015. URL: https://doi.org/10.1038/nbt.3192, doi:10.1038/nbt.3192.")\].

This uses a particular preprocessing.

Expects non-logarithmized data. If using logarithmized data, pass `log=False`.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Logarithmize data?

**plot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Show a plot of the gene dispersion vs. mean relation.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Return a copy if true.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
