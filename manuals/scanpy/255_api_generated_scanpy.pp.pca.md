# scanpy.pp.pca

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html

scanpy.pp.pca(*data*, *n_comps=None*, *\**, *use=None*, *zero_center=True*, *svd_solver=None*, *chunked=False*, *chunk_size=None*, *rng=None*, *return_info=False*, *mask=adata.var.get('highly_variable')*, *dtype='float32'*, *out=False*, *key_added=None*, *copy=False*, *layer=None*, *obsm=None*, *mask_var=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_pca/__init__.py#L100-L478)  
Principal component analysis \[[Pedregosa *et al.*, 2011](https://scanpy.scverse.org/en/stable/references.html#id54 "Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, Vincent Michel, Bertrand Thirion, Olivier Grisel, Mathieu Blondel, Peter Prettenhofer, Ron Weiss, Vincent Dubourg, Jake Vanderplas, Alexandre Passos, David Cournapeau, Matthieu Brucher, Matthieu Perrot, and Édouard Duchesnay. Scikit-learn: machine learning in python. Journal of Machine Learning Research, 12(null):2825–2830, nov 2011.")\].

Computes PCA coordinates, loadings and variance decomposition. Uses the following implementations (and defaults for `svd_solver`):

|                                        | `ndarray`, `spmatrix`, or `sparray`     | `dask.array.Array`                                                                                                         |
|----------------------------------------|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `chunked=False`, `zero_center=True`    | sklearn `PCA` (`'arpack'`)              | dense : dask-ml PCA \[1\] ( 'auto' ); sparse or svd_solver='covariance_eigh' : custom implementation ( 'covariance_eigh' ) |
| `chunked=False`, `zero_center=False`   | sklearn `TruncatedSVD` (`'randomized'`) | dask-ml `TruncatedSVD`\[2\] (`'tsqr'`)                                                                                     |
| `chunked=True` (`zero_center` ignored) | sklearn `IncrementalPCA` (`'auto'`)     | dask-ml `IncrementalPCA`\[3\] (`'auto'`)                                                                                   |

\[[1](#id2)\]

Consider `svd_solver='covariance_eigh'` to reduce memory usage (see [dask/dask-ml#985](https://github.com/dask/dask-ml/issues/985)).

\[[2](#id3)\]

This implementation can not handle sparse chunks, try manually densifying them.

\[[3](#id4)\]

This implementation densifies sparse chunks and therefore has increased memory usage.

| Array type                                                                                                                                                                                                                                                                                                | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                    | ✅        | ✅                                                                                                                               |
| [`scipy.sparse.csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") / [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") | ✅        | ✅                                                                                                                               |
| [`scipy.sparse.csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") / [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**data** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")  
The (annotated) data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes.

**n_comps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of principal components to compute. Defaults to 50, or 1 - minimum dimension size of selected representation.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to run PCA on. Given by an accessor, e.g. `A.X`, `A.layers['counts']` or `A.obsm['pca']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

**obsm** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `obsm='k'` is `use=A.obsm['k']`.

**zero_center** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, compute (or approximate) PCA from covariance matrix. If `False`, performa a truncated SVD instead of PCA.

Our default PCA algorithms (see `svd_solver`) support implicit zero-centering, and therefore efficiently operating on sparse data.

**svd_solver** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, `'full'`, `'tsqr'`, `'randomized'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'tsqr'`, `'randomized'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`, `'full'`, `'randomized'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'arpack'`, `'covariance_eigh'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'arpack'`, `'covariance_eigh'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'arpack'`, `'randomized'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'covariance_eigh'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
SVD solver to use. See table above to see which solver class is used based on `chunked` and `zero_center`, as well as the default solver for each class when `svd_solver=None`.

Efficient computation of the principal components of a sparse matrix currently only works with the `'arpack`’ or `'covariance_eigh`’ solver.

`None`  
Choose automatically based on solver class (see table above).

`'arpack'`  
ARPACK wrapper in SciPy ([`svds()`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.svds.html#scipy.sparse.linalg.svds "(in SciPy v1.18.0)")). Not available for *dask* arrays.

`'covariance_eigh'`  
Classic eigendecomposition of the covariance matrix, suited for tall-and-skinny matrices. With dask, array must be CSR or dense and chunked as `(N, adata.shape[1])`.

`'randomized'`  
Randomized algorithm from Halko *et al.* \[[2009](https://scanpy.scverse.org/en/stable/references.html#id26 "Nathan Halko, Per-Gunnar Martinsson, and Joel A. Tropp. Finding structure with randomness: probabilistic algorithms for constructing approximate matrix decompositions. 2009. URL: https://arxiv.org/abs/0909.4061, doi:10.48550/ARXIV.0909.4061.")\]. For *dask* arrays, this will use [`svd_compressed()`](https://docs.dask.org/en/stable/generated/dask.array.linalg.svd_compressed.html#dask.array.linalg.svd_compressed "(in Dask)").

`'auto'`  
Choose automatically depending on the size of the problem: Will use `'full'` for small shapes and `'randomized'` for large shapes.

`'tsqr'`  
“tall-and-skinny QR” algorithm from Benson *et al.* \[[2013](https://scanpy.scverse.org/en/stable/references.html#id8 "Austin R. Benson, David F. Gleich, and James Demmel. Direct qr factorizations for tall-and-skinny matrices in mapreduce architectures. In 2013 IEEE International Conference on Big Data, 264–272. IEEE, oct 2013. URL: https://doi.org/10.1109/BigData.2013.6691583, doi:10.1109/bigdata.2013.6691583.")\]. Only available for dense *dask* arrays.

Changed in version 1.9.3: Default value changed from `'arpack'` to None.

Changed in version 1.4.5: Default value changed from `'auto'` to `'arpack'`.

**chunked** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `True`, perform an incremental PCA on segments of `chunk_size`. Automatically zero centers and ignores settings of `zero_center`, `random_seed` and `svd_solver`. If `False`, perform a full PCA/truncated SVD (see `svd_solver` and `zero_center`). See table above for which solver class is used.

**chunk_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of observations to include in each chunk. Required if `chunked=True` was passed.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

**return_info** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Only relevant when not passing an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)"): see “Returns”.

**mask** [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[`bool`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.bool "(in NumPy v2.5)")\] \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `adata.var.get('highly_variable')`)  
To run only on a certain set of genes. Given by a boolean array or a reference to one, e.g. `A.var['selected']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'var.selected'`. By default, uses `.var['highly_variable']` if available, else everything.

**mask_var** [`NDArray`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[`bool`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.bool "(in NumPy v2.5)")\] \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `mask` instead.

A boolean array, or a column of [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "(in anndata v0.13.3.post0)") named by a [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), i.e. `mask_var='selected'` is `mask=A.var['selected']`.

**dtype** [`DTypeLike`](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.DTypeLike "(in NumPy v2.5)") (default: `'float32'`)  
Numpy data type string to which to convert the result.

**out** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`PcaOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaOut.html#scanpy.pp.PcaOut "scanpy.preprocessing._pca.PcaOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A single accessor writes `embedding` to it and names the others after its key `k`: `k` in kinds of places no other output goes to, else `k_{name}`, e.g. `.obsp['k_distances']` next to `.obsp['k']`. Outputs that aren’t written by default stay unwritten. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'embedding': A.obsm['pca']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. The [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entry is named after `embedding`’s key, so a mapping has to include `embedding`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`PcaResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.html#scanpy.pp.PcaResult "scanpy.pp.PcaResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`embedding`  
The PCA representation. By default written to `A.obsm['X_pca']` (`A.obsm['pca']` if [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset") is [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")).

`loadings`  
The principal components containing the loadings. By default written to `A.varm['PCs']` (`A.varm['pca']` if [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset") is [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")). If `use` points to `.obsm`, stored in the `.uns` entry instead.

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out` instead.

`key_added='k'` is `out={'embedding': A.obsm['k'], 'loadings': A.varm['k']}`.

Only valid if `data` is an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)"). With `out=True`, the `.uns` entry (including the variance) is neither written nor returned, use array input with `return_info=True` to get it.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

If an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") is passed, determines whether a copy is returned. Is ignored otherwise.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`PcaResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.html#scanpy.pp.PcaResult "scanpy.preprocessing._pca.PcaResult") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `data` is array-like and `return_info=False` was passed,  
this function returns the PCA representation of `data` as an array of the same type as the input array. If `return_info=True` was passed, it returns a tuple of the PCA representation, components, variance ratio and variance.

Otherwise, it returns the outputs as a [`PcaResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.html#scanpy.pp.PcaResult "scanpy.pp.PcaResult") if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`.obsm['X_pca']`[`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (shape `(adata.n_obs, n_comps)`)  
PCA representation of data.

`.varm['PCs']`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (shape `(adata.n_vars, n_comps)`)  
The principal components containing the loadings *unless \`use\` points to \`.obsm\`*.

`.uns['pca']['components']`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (shape `(adata.obsm[...].shape[1], n_comps)`)  
The principal components containing the loadings *when \`use\` points to \`.obsm\`*.

`.uns['pca']['variance_ratio']`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (shape `(n_comps,)`)  
Ratio of explained variance.

`.uns['pca']['variance']`[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (shape `(n_comps,)`)  
Explained variance, equivalent to the eigenvalues of the covariance matrix.
