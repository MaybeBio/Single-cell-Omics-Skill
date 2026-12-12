# scanpy.pp.scrublet

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet.html

scanpy.pp.scrublet(*adata*, *adata_sim=None*, *\**, *batch=None*, *sim_doublet_ratio=2.0*, *expected_doublet_rate=0.05*, *stdev_doublet_rate=0.02*, *synthetic_doublet_umi_subsampling=1.0*, *knn_dist_metric='euclidean'*, *normalize_variance=True*, *log_transform=False*, *mean_center=True*, *n_prin_comps=30*, *use_approx_neighbors=None*, *get_doublet_neighbor_parents=False*, *n_neighbors=None*, *threshold=None*, *verbose=True*, *rng=None*, *use=None*, *out=False*, *copy=False*, *batch_key=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_scrublet/__init__.py#L58-L363)  
Predict doublets using Scrublet \[[Wolock *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id80 "Samuel L. Wolock, Romain Lopez, and Allon M. Klein. Scrublet: computational identification of cell doublets in single-cell transcriptomic data. Cell Systems, 8(4):281–291.e9, apr 2019. URL: https://doi.org/10.1016/j.cels.2018.11.005, doi:10.1016/j.cels.2018.11.005.")\].

Predict cell doublets using a nearest-neighbor classifier of observed transcriptomes and simulated doublets. Works best if the input is a raw (unnormalized) counts matrix from a single sample or a collection of similar samples from the same experiment. This function is a wrapper around functions that pre-process using Scanpy and directly call functions of Scrublet(). You may also undertake your own preprocessing, simulate doublets with [`scrublet_simulate_doublets()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet_simulate_doublets.html#scanpy.pp.scrublet_simulate_doublets "scanpy.pp.scrublet_simulate_doublets"), and run the core scrublet function [`scrublet()`](#scanpy.pp.scrublet "scanpy.pp.scrublet") with `adata_sim` set.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes. Expected to be un-normalised where adata_sim is not supplied, in which case doublets will be simulated and pre-processing applied to both objects. If adata_sim is supplied, this should be the observed transcriptomes processed consistently (filtering, transform, normalisaton, hvg) with adata_sim.

**adata_sim** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
(Advanced use case) Optional annData object generated by [`scrublet_simulate_doublets()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet_simulate_doublets.html#scanpy.pp.scrublet_simulate_doublets "scanpy.pp.scrublet_simulate_doublets"), with same number of vars as adata. This should have been built from adata_obs after filtering genes and cells and selcting highly-variable genes.

**batch** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Optional annotation discriminating between batches, e.g. `A.obs['batch']`.

**sim_doublet_ratio** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `2.0`)  
Number of doublets to simulate relative to the number of observed transcriptomes.

**expected_doublet_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)  
Where adata_sim not suplied, the estimated doublet rate for the experiment.

**stdev_doublet_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.02`)  
Where adata_sim not suplied, uncertainty in the expected doublet rate.

**synthetic_doublet_umi_subsampling** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
Where adata_sim not suplied, rate for sampling UMIs when creating synthetic doublets. If 1.0, each doublet is created by simply adding the UMI counts from two randomly sampled observed transcriptomes. For values less than 1, the UMI counts are added and then randomly sampled at the specified rate.

**knn_dist_metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'cityblock'`, `'cosine'`, `'euclidean'`, `'l1'`, `'l2'`, `'manhattan'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'braycurtis'`, `'canberra'`, `'chebyshev'`, `'correlation'`, `'dice'`, `'hamming'`, `'jaccard'`, `'kulsinski'`, `'mahalanobis'`, `'minkowski'`, `'rogerstanimoto'`, `'russellrao'`, `'seuclidean'`, `'sokalmichener'`, `'sokalsneath'`, `'sqeuclidean'`, `'yule'`\] \| [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\], [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] (default: `'euclidean'`)  
Distance metric used when finding nearest neighbors. For list of valid values, see the documentation for annoy (if `use_approx_neighbors` is True) or sklearn.neighbors.NearestNeighbors (if `use_approx_neighbors` is False).

**normalize_variance** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If True, normalize the data such that each gene has a variance of 1. [`sklearn.decomposition.TruncatedSVD`](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html#sklearn.decomposition.TruncatedSVD "(in scikit-learn v1.9)") will be used for dimensionality reduction, unless `mean_center` is True.

**log_transform** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to use [`log1p()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.log1p.html#scanpy.pp.log1p "scanpy.pp.log1p") to log-transform the data prior to PCA.

**mean_center** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If True, center the data such that each gene has a mean of 0. [`sklearn.decomposition.PCA`](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html#sklearn.decomposition.PCA "(in scikit-learn v1.9)") will be used for dimensionality reduction.

**n_prin_comps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of principal components used to embed the transcriptomes prior to k-nearest-neighbor graph construction.

**use_approx_neighbors** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use approximate nearest neighbor method (annoy) for the KNN classifier.

**get_doublet_neighbor_parents** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If True, return (in .uns) the parent transcriptomes that generated the doublet neighbors of each observed transcriptome. This information can be used to infer the cell states that generated a given doublet state.

**n_neighbors** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of neighbors used to construct the KNN graph of observed transcriptomes and simulated doublets. If `None`, this is automatically set to `np.round(0.5 * np.sqrt(n_obs))`.

**threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Doublet score threshold for calling a transcriptome a doublet. If `None`, this is set automatically by looking for the minimum between the two modes of the `doublet_scores_sim_` histogram. It is best practice to check the threshold visually using the `doublet_scores_sim_` histogram and/or based on co-localization of predicted doublets in a 2-D embedding.

**verbose** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), log progress updates.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix holds the raw counts. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**out** [`ScrubletOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletOut.html#scanpy.pp.ScrubletOut "scanpy.preprocessing._scrublet.ScrubletOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'doublet_score': A.obs['scrublet_score']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. The [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entry is named after `doublet_score`’s key, so a mapping has to include `doublet_score`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`ScrubletResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.html#scanpy.pp.ScrubletResult "scanpy.pp.ScrubletResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`doublet_score`  
By default written to `A.obs['doublet_score']`.

`predicted_doublet`  
By default written to `A.obs['predicted_doublet']`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), return a copy of the input `adata` with Scrublet results added. Otherwise, Scrublet results are added in place.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `batch` instead, e.g. `batch=A.obs['b']` for `batch_key='b'`.

The name of a `.obs` column, i.e. `batch_key='b'` is `batch=A.obs['b']`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ScrubletResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.html#scanpy.pp.ScrubletResult "scanpy.preprocessing._scrublet.ScrubletResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs as a [`ScrubletResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.html#scanpy.pp.ScrubletResult "scanpy.pp.ScrubletResult") if `out=True` (without the `.uns` entry), else `None`. By default sets the following fields (see `out` for others):

`.obs['doublet_score']`  
Doublet scores for each observed transcriptome

`.obs['predicted_doublet']`  
Boolean indicating predicted doublet status

`.uns['scrublet']['doublet_scores_sim']`  
Doublet scores for each simulated doublet transcriptome

`.uns['scrublet']['doublet_parents']`  
Pairs of `.obs_names` used to generate each simulated doublet transcriptome

`.uns['scrublet']['parameters']`  
Dictionary of Scrublet parameters

See also

[`scrublet_simulate_doublets()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet_simulate_doublets.html#scanpy.pp.scrublet_simulate_doublets "scanpy.pp.scrublet_simulate_doublets")  
Run Scrublet’s doublet simulation separately for advanced usage.

[`scrublet_score_distribution()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.scrublet_score_distribution.html#scanpy.pl.scrublet_score_distribution "scanpy.pl.scrublet_score_distribution")  
Plot histogram of doublet scores for observed transcriptomes and simulated doublets.
