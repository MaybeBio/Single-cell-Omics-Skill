# scanpy.logging.print_header

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.logging.print_header.html

scanpy.logging.print_header(*\**, *file=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/logging.py#L140-L159)  
Versions that might influence the numerical results.

Overloads:  
- \*, **file** ([`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → [`SessionInfo`](https://session-info2.readthedocs.io/en/stable/api.html#session_info2.SessionInfo "(in session-info2)")

- \*, **file** ([`IO`](https://docs.python.org/3/library/typing.html#typing.IO "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]) → [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Matplotlib and Seaborn are excluded from this.

Parameters:  
**file** [`IO`](https://docs.python.org/3/library/typing.html#typing.IO "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Optional path for dependency output.
