# scanpy.external.pp.hashsolo

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pp.hashsolo.html

scanpy.external.pp.hashsolo(*adata*, *cell_hashing_columns*, *\**, *priors=(0.01, 0.8, 0.19)*, *pre_existing_clusters=None*, *number_of_noise_barcodes=None*, *inplace=True*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pp/_hashsolo.py#L22-L122)  
Probabilistic demultiplexing of cell hashing data using HashSolo \[[Bernstein *et al.*, 2020](https://scanpy.scverse.org/en/stable/references.html#id9 "Nicholas J. Bernstein, Nicole L. Fong, Irene Lam, Margaret A. Roy, David G. Hendrickson, and David R. Kelley. Solo: doublet identification in single-cell rna-seq via semi-supervised deep learning. Cell Systems, 11(1):95–101.e5, jul 2020. URL: https://doi.org/10.1016/j.cels.2020.05.010, doi:10.1016/j.cels.2020.05.010.")\].

Deprecated: The function hashsolo is deprecated and will be removed in the future. Use :func:\`scanpy.pp.hashsolo\` instead.

Deprecated since version 1.13.0: Use [`scanpy.pp.hashsolo()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.hashsolo.html#scanpy.pp.hashsolo "scanpy.pp.hashsolo") instead.

[`scanpy.pp.hashsolo()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.hashsolo.html#scanpy.pp.hashsolo "scanpy.pp.hashsolo") accepts [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "(in anndata v0.13.3.post0)") references, so the hashing counts may live in [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)") *or* in the data matrix, and it writes namespaced result fields.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The (annotated) data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**cell_hashing_columns** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
`.obs` columns that contain cell hashing counts.

**priors** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] (default: `(0.01, 0.8, 0.19)`)  
Prior probabilities of each hypothesis, in the order `[negative, singlet, doublet]`. The default is set to `[0.01, 0.8, 0.19]` assuming barcode counts are from cells that have passed QC in the transcriptome space, e.g. UMI counts, pct mito reads, etc.

**pre_existing_clusters** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The column in `.obs` containing pre-existing cluster assignments (e.g. Leiden clusters or cell types, but not batch assignments). If provided, demultiplexing will be performed separately for each cluster.

**number_of_noise_barcodes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of barcodes used to create the noise distribution. Defaults to `len(cell_hashing_columns) - 2`.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to update `adata` in-place or return a copy.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
A copy of the input `adata` if `inplace=False`, otherwise the input `adata`. The following fields are added:

`.obs["most_likely_hypothesis"]`  
Index of the most likely hypothesis, where `0` corresponds to negative, `1` to singlet, and `2` to doublet.

`.obs["cluster_feature"]`  
The cluster assignments used for demultiplexing.

`.obs["negative_hypothesis_probability"]`  
Probability of the negative hypothesis.

`.obs["singlet_hypothesis_probability"]`  
Probability of the singlet hypothesis.

`.obs["doublet_hypothesis_probability"]`  
Probability of the doublet hypothesis.

`.obs["Classification"]`:  
Classification of the cell, one of the barcodes in `cell_hashing_columns`, `"Negative"`, or `"Doublet"`.

Examples

    >>> import scanpy as sc
    >>> adata = sc.io.read_h5ad("data.h5ad")
    >>> sc.external.pp.hashsolo(adata, ["Hash1", "Hash2", "Hash3"])
    >>> adata.obs.head()
