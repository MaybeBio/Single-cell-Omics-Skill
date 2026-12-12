# scanpy.tl.DptResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.html

class scanpy.tl.DptResult(*pseudotime*, *groups*, *order*, *order_indices*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_dpt.py#L30-L44)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`dpt()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dpt.html#scanpy.tl.dpt "scanpy.tl.dpt").

Each is `None` if not computed: `pseudotime` needs a root cell, the others need `n_branchings > 0`.

Attributes

|                                                                                                                                                                                    |                                                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.groups.html#scanpy.tl.DptResult.groups "scanpy.tl.DptResult.groups")                             | The subgroup id (`'0'`, `'1'`, …) of each cell.                       |
| [`order`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.order.html#scanpy.tl.DptResult.order "scanpy.tl.DptResult.order")                                 | The position of each cell in the ordering by segments and pseudotime. |
| [`order_indices`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.order_indices.html#scanpy.tl.DptResult.order_indices "scanpy.tl.DptResult.order_indices") | The cell indices in that ordering.                                    |
| [`pseudotime`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.pseudotime.html#scanpy.tl.DptResult.pseudotime "scanpy.tl.DptResult.pseudotime")             | The pseudotime of each cell, i.e. the DPT distance to the root cell.  |
