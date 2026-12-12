# anndata.acc.Idx2D

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html

type anndata.acc.Idx2D = [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [slice](https://docs.python.org/3/builtins/functions.html#slice "(in Python v3.15)"), [slice](https://docs.python.org/3/builtins/functions.html#slice "(in Python v3.15)")\] \| [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[slice](https://docs.python.org/3/builtins/functions.html#slice "(in Python v3.15)"), [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [slice](https://docs.python.org/3/builtins/functions.html#slice "(in Python v3.15)")\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L63-L63)  
Index along the full length of one or both AnnData dimensions, resulting in a 1D or 2D array.

E.g. `a[:, "c"]`, `a["b", :]`, or `a[:, :]`
