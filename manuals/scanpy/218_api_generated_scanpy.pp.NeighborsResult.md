# scanpy.pp.NeighborsResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.html

class scanpy.pp.NeighborsResult\[*T = [csr_matrix](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [csr_array](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")*\](*connectivities*, *distances*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/_types.py#L92-L98)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") and [`bbknn()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.bbknn.html#scanpy.pp.bbknn "scanpy.pp.bbknn").

Attributes

|                                                                                                                                                                                                          |                                                      |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`connectivities`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.connectivities.html#scanpy.pp.NeighborsResult.connectivities "scanpy.pp.NeighborsResult.connectivities") | Weighted adjacency matrix of the neighborhood graph. |
| [`distances`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.distances.html#scanpy.pp.NeighborsResult.distances "scanpy.pp.NeighborsResult.distances")                     | Distances to each observation’s nearest neighbors.   |
