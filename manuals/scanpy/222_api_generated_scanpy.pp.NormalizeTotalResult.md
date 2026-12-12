# scanpy.pp.NormalizeTotalResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NormalizeTotalResult.html

class scanpy.pp.NormalizeTotalResult\[*M = [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [csr_matrix](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [csr_array](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [Array](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)")*, *V = [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [Array](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)")*\](*normalized*, *norm_factor*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_normalization.py#L38-L47)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`normalize_total()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.normalize_total.html#scanpy.pp.normalize_total "scanpy.pp.normalize_total").

Attributes

|                                                                                                                                                                                                             |                                                                                           |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| [`norm_factor`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NormalizeTotalResult.norm_factor.html#scanpy.pp.NormalizeTotalResult.norm_factor "scanpy.pp.NormalizeTotalResult.norm_factor") | The normalization factor (counts per cell before normalization, divided by `target_sum`). |
| [`normalized`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NormalizeTotalResult.normalized.html#scanpy.pp.NormalizeTotalResult.normalized "scanpy.pp.NormalizeTotalResult.normalized")     | The normalized matrix.                                                                    |
