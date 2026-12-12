# scanpy.pp.ScrubletResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.html

class scanpy.pp.ScrubletResult\[*S = [NDArray](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[float64](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.float64 "(in NumPy v2.5)")\]*, *P = [NDArray](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[bool](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.bool "(in NumPy v2.5)")\]*\](*doublet_score*, *predicted_doublet*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_scrublet/__init__.py#L32-L38)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`scrublet()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scrublet.html#scanpy.pp.scrublet "scanpy.pp.scrublet").

Attributes

|                                                                                                                                                                                                                   |                                                 |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`doublet_score`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.doublet_score.html#scanpy.pp.ScrubletResult.doublet_score "scanpy.pp.ScrubletResult.doublet_score")                 | Doublet scores for each observed transcriptome. |
| [`predicted_doublet`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.ScrubletResult.predicted_doublet.html#scanpy.pp.ScrubletResult.predicted_doublet "scanpy.pp.ScrubletResult.predicted_doublet") | Boolean indicating predicted doublet status.    |
