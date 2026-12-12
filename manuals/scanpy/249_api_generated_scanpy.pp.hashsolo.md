# scanpy.pp.hashsolo

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.hashsolo.html

scanpy.pp.hashsolo(*adata*, *hashes*, *\**, *priors=(0.01, 0.8, 0.19)*, *groupby=None*, *n_noise_barcodes=None*, *out=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_hashsolo.py#L266-L400)  
Probabilistic demultiplexing of cell hashing data using HashSolo \[[Bernstein *et al.*, 2020](https://scanpy.scverse.org/en/stable/references.html#id9 "Nicholas J. Bernstein, Nicole L. Fong, Irene Lam, Margaret A. Roy, David G. Hendrickson, and David R. Kelley. Solo: doublet identification in single-cell rna-seq via semi-supervised deep learning. Cell Systems, 11(1):95–101.e5, jul 2020. URL: https://doi.org/10.1016/j.cels.2020.05.010, doi:10.1016/j.cels.2020.05.010.")\].

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The (annotated) data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**hashes** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\] \| [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
References to the vectors holding the cell hashing counts, e.g. `A.obs[["Hash1", "Hash2"]]` for columns in [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)") or `A.X[:, ["Hash1", "Hash2"]]` for hashing barcodes among the [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "(in anndata v0.13.3.post0)"). A [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") such as `A.obsm["hto"]` refers to *all* columns of what it points to, named after the [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")’s columns or, for a plain array, its column positions.

**priors** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] (default: `(0.01, 0.8, 0.19)`)  
Prior probabilities of each hypothesis, in the order `[negative, singlet, doublet]`. The default is set to `[0.01, 0.8, 0.19]` assuming barcode counts are from cells that have passed QC in the transcriptome space, e.g. UMI counts, pct mito reads, etc.

**groupby** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Reference to a vector of pre-existing cluster assignments (e.g. Leiden clusters or cell types, but not batch assignments). If provided, demultiplexing is performed separately for each cluster.

**n_noise_barcodes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of barcodes used to create the noise distribution. Defaults to `len(hashes) - 2`.

**out** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`HashsoloOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloOut.html#scanpy.pp.HashsoloOut "scanpy.preprocessing._hashsolo.HashsoloOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A single accessor writes `classification` to it and names the others after its key `k`: `k` in kinds of places no other output goes to, else `k_{name}`, e.g. `.obsp['k_distances']` next to `.obsp['k']`. Outputs that aren’t written by default stay unwritten. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'classification': A.obs['hto']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`HashsoloResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.html#scanpy.pp.HashsoloResult "scanpy.pp.HashsoloResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`classification`  
Classification of each cell. By default written to `A.obs['hashsolo']`.

`probabilities`  
Probabilities of each hypothesis. By default written to `A.obsm['hashsolo']`.

Return type:  
[`HashsoloResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.html#scanpy.pp.HashsoloResult "scanpy.preprocessing._hashsolo.HashsoloResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs as a [`HashsoloResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.html#scanpy.pp.HashsoloResult "scanpy.pp.HashsoloResult") if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obs['hashsolo']`[`Categorical`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Categorical.html#pandas.Categorical "(in pandas v3.1)") (shape `(n_obs,)`)  
Classification of each cell: the name of one of the `hashes`, `"Negative"`, or `"Doublet"`.

`adata.obsm['hashsolo']`[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") (shape `(n_obs, 3)`)  
Probability of the `negative`, `singlet`, and `doublet` hypothesis.

Examples

Simulate 300 cells, each carrying one of 3 hashtag oligos:

    >>> import numpy as np
    >>> import scanpy as sc
    >>> from anndata import AnnData
    >>> from anndata.acc import A
    >>>
    >>> rng = np.random.default_rng(0)
    >>> hto = rng.poisson(20, size=(300, 3))  # ambient background
    >>> hto[np.arange(300), np.arange(300) % 3] = rng.poisson(1000, 300)  # signal
    >>> adata = AnnData(rng.poisson(1, (300, 5)).astype("f4"), obsm=dict(hto=hto))

A [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") demultiplexes using every column it points to. A plain array has no column names, so the barcodes are named after their positions:

    >>> sc.pp.hashsolo(adata, A.obsm["hto"])
    >>> adata.obs["hashsolo"].cat.categories.astype("string")
    Index(['0', '1', '2'], dtype='string')
    >>> adata.obs["hashsolo"].value_counts().tolist()
    [100, 100, 100]

The same counts as [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)") columns (as in a Cell Ranger run’s “Multiplexing Capture” features), referenced one by one:

    >>> adata.obs[["Hash1", "Hash2", "Hash3"]] = hto
    >>> sc.pp.hashsolo(adata, A.obs[["Hash1", "Hash2", "Hash3"]], out=A.obs["hs2"])
    >>> adata.obs["hs2"].cat.categories.astype("string")
    Index(['Hash1', 'Hash2', 'Hash3'], dtype='string')
