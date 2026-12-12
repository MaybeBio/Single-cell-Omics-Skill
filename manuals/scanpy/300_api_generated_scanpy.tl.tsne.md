# scanpy.tl.tsne

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.tsne.html

scanpy.tl.tsne(*adata*, *n_pcs=None*, *\**, *n_components=2*, *use=None*, *perplexity=30*, *metric='euclidean'*, *early_exaggeration=12*, *learning_rate=1000*, *rng=None*, *use_fast_tsne=False*, *n_jobs=None*, *out=False*, *key_added=None*, *copy=False*, *use_rep=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_tsne.py#L29-L205)  
t-SNE \[[Amir *et al.*, 2013](https://scanpy.scverse.org/en/stable/references.html#id3 "El-ad David Amir, Kara L Davis, Michelle D Tadmor, Erin F Simonds, Jacob H Levine, Sean C Bendall, Daniel K Shenfeld, Smita Krishnaswamy, Garry P Nolan, and Dana Pe’er. Visne enables visualization of high dimensional single-cell data and reveals phenotypic heterogeneity of leukemia. Nature Biotechnology, 31(6):545–552, may 2013. URL: https://doi.org/10.1038/nbt.2594, doi:10.1038/nbt.2594."), [Pedregosa *et al.*, 2011](https://scanpy.scverse.org/en/stable/references.html#id54 "Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, Vincent Michel, Bertrand Thirion, Olivier Grisel, Mathieu Blondel, Peter Prettenhofer, Ron Weiss, Vincent Dubourg, Jake Vanderplas, Alexandre Passos, David Cournapeau, Matthieu Brucher, Matthieu Perrot, and Édouard Duchesnay. Scikit-learn: machine learning in python. Journal of Machine Learning Research, 12(null):2825–2830, nov 2011."), [van der Maaten and Hinton, 2008](https://scanpy.scverse.org/en/stable/references.html#id83 "Laurens van der Maaten and Geoffrey Hinton. Visualizing data using t-sne. Journal of Machine Learning Research, 9(86):2579–2605, 2008. URL: http://jmlr.org/papers/v9/vandermaaten08a.html.")\].

t-distributed stochastic neighborhood embedding (tSNE, van der Maaten and Hinton \[[2008](https://scanpy.scverse.org/en/stable/references.html#id83 "Laurens van der Maaten and Geoffrey Hinton. Visualizing data using t-sne. Journal of Machine Learning Research, 9(86):2579–2605, 2008. URL: http://jmlr.org/papers/v9/vandermaaten08a.html.")\]) was proposed for visualizating single-cell data by Amir *et al.* \[[2013](https://scanpy.scverse.org/en/stable/references.html#id3 "El-ad David Amir, Kara L Davis, Michelle D Tadmor, Erin F Simonds, Jacob H Levine, Sean C Bendall, Daniel K Shenfeld, Smita Krishnaswamy, Garry P Nolan, and Dana Pe’er. Visne enables visualization of high dimensional single-cell data and reveals phenotypic heterogeneity of leukemia. Nature Biotechnology, 31(6):545–552, may 2013. URL: https://doi.org/10.1038/nbt.2594, doi:10.1038/nbt.2594.")\]. Here, by default, we use the implementation of *scikit-learn* \[[Pedregosa *et al.*, 2011](https://scanpy.scverse.org/en/stable/references.html#id54 "Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, Vincent Michel, Bertrand Thirion, Olivier Grisel, Mathieu Blondel, Peter Prettenhofer, Ron Weiss, Vincent Dubourg, Jake Vanderplas, Alexandre Passos, David Cournapeau, Matthieu Brucher, Matthieu Perrot, and Édouard Duchesnay. Scikit-learn: machine learning in python. Journal of Machine Learning Research, 12(null):2825–2830, nov 2011.")\]. You can achieve a huge speedup and better convergence if you install [Multicore-tSNE](https://github.com/DmitryUlyanov/Multicore-TSNE) by Ulyanov \[[2016](https://scanpy.scverse.org/en/stable/references.html#id71 "Dmitry Ulyanov. Multicore-tsne. https://github.com/DmitryUlyanov/Multicore-TSNE, 2016. URL: https://github.com/DmitryUlyanov/Multicore-TSNE.")\], which will be automatically detected by Scanpy.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**n_pcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use this many PCs. If `n_pcs==0` use `.X` if `use is None`.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use the indicated representation: a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") (e.g. `A.X`, `A.layers[...]`) or [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") (e.g. `A.obsm[...]`). [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsm.pca'`.

If `None`, the representation is chosen automatically: For `.n_vars` \< [`N_PCS`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.N_PCS "scanpy.settings.N_PCS") (default: 50), `.X` is used, otherwise the PCA representation (`.obsm['X_pca']`, or `.obsm['pca']` if it was computed under [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")). If it is not present, it’s computed with default parameters or `n_pcs` if present.

**use_rep** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

`'X'` or a key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `use_rep='k'` is `use=A.obsm['k']` and `use_rep='X'` is `use=A.X`.

**n_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)  
The number of dimensions of the embedding.

**perplexity** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `30`)  
The perplexity is related to the number of nearest neighbors that is used in other manifold learning algorithms. Larger datasets usually require a larger perplexity. Consider selecting a value between 5 and 50. The choice is not extremely critical since t-SNE is quite insensitive to this parameter.

**metric** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'euclidean'`)  
Distance metric calculate neighbors on.

**early_exaggeration** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `12`)  
Controls how tight natural clusters in the original space are in the embedded space and how much space will be between them. For larger values, the space between natural clusters will be larger in the embedded space. Again, the choice of this parameter is not very critical. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high.

**learning_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1000`)  
Note that the R-package “Rtsne” uses a default of 200. The learning rate can be a critical parameter. It should be between 100 and 1000. If the cost function increases during initial optimization, the early exaggeration factor or the learning rate might be too high. If the cost function gets stuck in a bad local minimum increasing the learning rate helps sometimes.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of jobs for parallel computation. `None` means using [`scanpy.settings.n_jobs`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.n_jobs "scanpy.settings.n_jobs").

**out** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the embedding. Given by an accessor, e.g. `A.obsm['tsne']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. Accompanying [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entries are stored under the same key. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the embedding is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `.obsm['X_tsne']` and `.uns['tsne']` (`.obsm['tsne']` if [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset") is [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")).

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out` instead.

`key_added='k'` is `out=A.obsm['k']`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Return a copy instead of writing to `adata`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the embedding if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obsm['X_tsne']`[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (dtype `float`)  
tSNE coordinates of data.

`adata.uns['tsne']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
tSNE parameters.
