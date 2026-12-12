# scanpy.pp.ScaleResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScaleResult.html

class scanpy.pp.ScaleResult\[*M = [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [csr_array](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [csc_array](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [csr_matrix](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [csc_matrix](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [Array](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)")*, *V = [NDArray](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[float64](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.float64 "(in NumPy v2.5)")\] \| [Array](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)")*\](*scaled*, *mean*, *std*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_scale.py#L47-L58)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`scale()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scale.html#scanpy.pp.scale "scanpy.pp.scale").

Attributes

|                                                                                                                                                              |                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`mean`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScaleResult.mean.html#scanpy.pp.ScaleResult.mean "scanpy.pp.ScaleResult.mean")         | Means per variable before scaling.               |
| [`scaled`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScaleResult.scaled.html#scanpy.pp.ScaleResult.scaled "scanpy.pp.ScaleResult.scaled") | The scaled matrix.                               |
| [`std`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScaleResult.std.html#scanpy.pp.ScaleResult.std "scanpy.pp.ScaleResult.std")             | Standard deviations per variable before scaling. |
