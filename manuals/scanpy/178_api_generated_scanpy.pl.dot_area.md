# scanpy.pl.dot_area

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dot_area.html

scanpy.pl.dot_area\[*V: [NDArray](https://numpy.org/doc/stable/reference/typing.html#numpy.typing.NDArray "(in NumPy v2.5)")\[[floating](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.floating "(in NumPy v2.5)")\] \| [dim](https://holoviews.org/reference_manual/holoviews.util.transform.html#holoviews.util.transform.dim "(in HoloViews v1.23.2)")*\](*vec*, *\**, *dot_min=0*, *dot_max=1*, *smallest_dot=0*, *largest_dot=200*, *size_exponent=1.5*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/_common.py#L79-L122)  
Dot area transform, e.g. for [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot").

Normalizes `vec` by its maximum, clips/rescales it between `dot_min`/`dot_max`, raises it to `size_exponent`, and finally scales it into `[smallest_dot, largest_dot]`.

`smallest_dot`/`largest_dot` are marker *areas*, matching Matplotlib’s `s` (as used by the legacy, Matplotlib-only [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")). HoloViews’ `size` style option means a diameter on Bokeh/Plotly, unlike Matplotlib’s area-based `s`, so callers targeting those backends need to take the square root of the result.

Parameters:  
**vec** `V`  
Vector or dimension to transform.

**dot_min** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)  
Normalized values below this are clipped to it.

**dot_max** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1`)  
Normalized values above this are clipped to it.

**smallest_dot** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)  
The dot area mapped to `dot_min`.

**largest_dot** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `200`)  
The dot area mapped to `dot_max`.

**size_exponent** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.5`)  
Exponent applied before rescaling to `[smallest_dot, largest_dot]`.

Return type:  
`V`

Returns:  
Transformed vector or [`dim`](https://holoviews.org/reference_manual/holoviews.html#holoviews.dim "(in HoloViews v1.23.2)") expression to pass as `.opts(s=...)`.
