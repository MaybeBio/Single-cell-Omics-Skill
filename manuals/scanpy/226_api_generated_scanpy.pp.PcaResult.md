# scanpy.pp.PcaResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.html

class scanpy.pp.PcaResult\[*E = [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [Array](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)")*, *L = [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")*\](*embedding*, *loadings*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_pca/__init__.py#L64-L75)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca").

Attributes

|                                                                                                                                                                    |                                                                                 |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`embedding`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.embedding.html#scanpy.pp.PcaResult.embedding "scanpy.pp.PcaResult.embedding") | PCA representation (coordinates) of the observations, shape `(n_obs, n_comps)`. |
| [`loadings`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.PcaResult.loadings.html#scanpy.pp.PcaResult.loadings "scanpy.pp.PcaResult.loadings")     | The principal components containing the loadings, shape `(n_vars, n_comps)`.    |
