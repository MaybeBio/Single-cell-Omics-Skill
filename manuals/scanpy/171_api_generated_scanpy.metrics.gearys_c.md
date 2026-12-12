# scanpy.metrics.gearys_c

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.metrics.gearys_c.html

scanpy.metrics.gearys_c(*adata_or_graph*, */*, *vals=None*, *\**, *use_graph=None*, *neighbors_key=None*, *use=None*, *layer=None*, *obsm=None*, *obsp=None*, *use_raw=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/metrics/_gearys_c.py#L28-L132)  
scanpy.metrics.gearys_c(*graph*, */*, *vals*)  
scanpy.metrics.gearys_c(*graph*, */*, *vals*)  
Calculate [Geary’s C](https://en.wikipedia.org/wiki/Geary's_C).

Specifically as used by [VISION](https://doi.org/10.1038/s41467-019-12235-0).

Geary’s C is a measure of autocorrelation for some measure on a graph. This can be to whether measures are correlated between neighboring cells. Lower values indicate greater correlation.

$$C = \frac{(N - 1)\sum\limits_{i,j}w_{i,j}(x_{i} - x_{j})^{2}}{2W\sum\limits_{i}(x_{i} - \overline{x})^{2}}$$

Parameters:  
**adata_or_graph** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")  
AnnData object containing a graph (see `use`) or the graph itself. See the examples for more info.

**vals** [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)") \| [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") \| [`sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)") \| [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") \| [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Values to calculate Geary’s C for. If this is two dimensional, should be of shape `(n_features, n_cells)`. Otherwise should be of shape `(n_cells,)`. If `adata_or_graph` is an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)"), this can be an accessor, e.g. `A.obsm['X_pca']` or the 1D `A.obs['n_genes']` ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsm.X_pca'`), by default `A.X`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `vals=A....` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `vals=A.layers['k']`.

**obsm** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `vals=A....` instead.

A key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `obsm='k'` is `vals=A.obsm['k']`.

**obsp** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `vals=A....` instead.

A key of [`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), i.e. `obsp='k'` is `vals=A.obsp['k']`.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: [`raw`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.raw.html#anndata.AnnData.raw "(in anndata v0.13.3.post0)") is deprecated. Keep the data in a layer instead.

Whether to use `adata.raw.X` for `vals`.

**use_graph** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use=A.obsp[...]` instead.

Key of the graph in [`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), i.e. `use_graph='k'` is `use=A.obsp['k']`.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use=A.obsp[...]` instead.

Where to look for neighbors connectivities. If not specified, this retrieves `.obsp['connectivities']` for connectivities (default storage place for [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors")). If specified, this retrieves `.obsp[.uns[neighbors_key]['connectivities_key']]` for connectivities.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']` after `sc.pp.neighbors(adata, out=A.obsp['k'])`, or any other graph. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsp.k'`. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default.

Return type:  
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")

Returns:  
If vals is two dimensional, returns a 1 dimensional ndarray array. Returns a scalar if `vals` is 1d.

Examples

Calculate Geary’s C for each components of a dimensionality reduction:

    import scanpy as sc, numpy as np
    from anndata.acc import A

    pbmc = sc.datasets.pbmc68k_processed()
    pc_c = sc.metrics.gearys_c(pbmc, A.obsm["X_pca"])

It’s equivalent to call the function directly on the underlying arrays:

    alt = sc.metrics.gearys_c(pbmc.obsp["connectivities"], pbmc.obsm["X_pca"].T)
    np.testing.assert_array_equal(pc_c, alt)
