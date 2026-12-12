# scanpy.tl.score_genes_cell_cycle

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes_cell_cycle.html

scanpy.tl.score_genes_cell_cycle(*adata*, *\**, *s_genes*, *g2m_genes*, *out=False*, *copy=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_score_genes.py#L368-L464)  
Score cell cycle genes \[[Satija *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id57 "Rahul Satija, Jeffrey A Farrell, David Gennert, Alexander F Schier, and Aviv Regev. Spatial reconstruction of single-cell gene expression data. Nature Biotechnology, 33(5):495–502, apr 2015. URL: https://doi.org/10.1038/nbt.3192, doi:10.1038/nbt.3192.")\].

Given two lists of genes associated to S phase and G2M phase, calculates scores and assigns a cell cycle phase (G1, S or G2M). See [`score_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes.html#scanpy.tl.score_genes "scanpy.tl.score_genes") for more explanation.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**s_genes** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
List of genes associated with S phase.

**g2m_genes** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
List of genes associated with G2M phase.

**out** [`CellCycleOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleOut.html#scanpy.tl.CellCycleOut "scanpy.tools._score_genes.CellCycleOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'phase': A.obs['cc_phase']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`CellCycleResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.html#scanpy.tl.CellCycleResult "scanpy.tl.CellCycleResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`s_score`  
By default written to `A.obs['S_score']`.

`g2m_score`  
By default written to `A.obs['G2M_score']`.

`phase`  
By default written to `A.obs['phase']`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Copy `adata` or modify it inplace.

**\*\*kwargs**  
Are passed to [`score_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes.html#scanpy.tl.score_genes "scanpy.tl.score_genes"). `ctrl_size` is not possible, as it’s set as `min(len(s_genes), len(g2m_genes))`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`CellCycleResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.html#scanpy.tl.CellCycleResult "scanpy.tools._score_genes.CellCycleResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs as a [`CellCycleResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.html#scanpy.tl.CellCycleResult "scanpy.tl.CellCycleResult") if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obs['S_score']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `object`)  
The score for S phase for each cell.

`adata.obs['G2M_score']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `object`)  
The score for G2M phase for each cell.

`adata.obs['phase']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `object`)  
The cell cycle phase (`S`, `G2M` or `G1`) for each cell.

See also

[`score_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes.html#scanpy.tl.score_genes "scanpy.tl.score_genes")

Examples

See this [notebook](https://github.com/scverse/scanpy_usage/tree/master/180209_cell_cycle).
