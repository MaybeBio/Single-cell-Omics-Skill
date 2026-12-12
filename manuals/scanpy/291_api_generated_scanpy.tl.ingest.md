# scanpy.tl.ingest

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.ingest.html

scanpy.tl.ingest(*adata*, *adata_ref*, *\**, *obs=None*, *embedding_method=('umap', 'pca')*, *labeling_method='knn'*, *neighbors_key=None*, *inplace=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_ingest.py#L41-L158)  
Map labels and embeddings from reference data to new data.

[Integrating data using ingest and BBKNN](https://scanpy.scverse.org/en/stable/tutorials/basics/integrating-data-using-ingest.html)

Integrates embeddings and annotations of an `adata` with a reference dataset `adata_ref` through projecting on a PCA (or alternate model) that has been fitted on the reference data. The function uses a knn classifier for mapping labels and the UMAP package \[[McInnes *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id45 "Leland McInnes, John Healy, and James Melville. Umap: uniform manifold approximation and projection for dimension reduction. 2018. URL: https://arxiv.org/abs/1802.03426, doi:10.48550/ARXIV.1802.03426.")\] for mapping the embeddings.

Note

We refer to this *asymmetric* dataset integration as *ingesting* annotations from reference data to new data. This is different from learning a joint representation that integrates both datasets in an unbiased way, as CCA (e.g. in Seurat) or a conditional VAE (e.g. in scVI) would do.

You need to run [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") on `adata_ref` before passing it.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes. This is the dataset without labels and embeddings.

**adata_ref** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix of shape `n_obs` × `n_vars`. Rows correspond to cells and columns to genes. Variables (`n_vars` and `var_names`) of `adata_ref` should be the same as in `adata`. This is the dataset with labels and embeddings which need to be mapped to `adata`.

**obs** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Labels’ keys in `adata_ref.obs` which need to be mapped to `adata.obs` (inferred for observation of `adata`).

**embedding_method** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `('umap', 'pca')`)  
Embeddings in `adata_ref` which need to be mapped to `adata`. The only supported values are ‘umap’ and ‘pca’.

**labeling_method** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'knn'`)  
The method to map labels in `adata_ref.obs` to `adata.obs`. The only supported value is ‘knn’.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If not specified, ingest looks at adata_ref.uns\[‘neighbors’\] for neighbors settings and adata_ref.obsp\[‘distances’\] for distances (default storage places for pp.neighbors). If specified, ingest looks at adata_ref.uns\[neighbors_key\] for neighbors settings and adata_ref.obsp\[adata_ref.uns\[neighbors_key\]\[‘distances_key’\]\] for distances.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Only works if `return_joint=False`. Add labels and embeddings to the passed `adata` (if `True`) or return a copy of `adata` with mapped embeddings and labels.

Returns:  
Returns `None`, or a modified copy for the deprecated `inplace=False`. Sets the following fields:

`adata.obs[obs]`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `category`)  
Mapped labels.

`adata.obsm['X_umap' | 'X_pca']`[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (dtype `float`)  
Mapped embeddings. `'X_umap'` if `embedding_method` is `'umap'`, `'X_pca'` if `embedding_method` is `'pca'`.

Example

Call sequence:

    >>> import scanpy as sc
    >>> sc.pp.neighbors(adata_ref)
    >>> sc.tl.umap(adata_ref)
    >>> sc.tl.ingest(adata, adata_ref, obs="cell_type")
