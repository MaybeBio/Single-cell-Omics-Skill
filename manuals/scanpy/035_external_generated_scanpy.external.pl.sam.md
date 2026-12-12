# scanpy.external.pl.sam

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pl.sam.html

scanpy.external.pl.sam(*adata*, *projection='X_umap'*, *\**, *c=None*, *cmap='Spectral_r'*, *linewidth=0.0*, *edgecolor='k'*, *axes=None*, *colorbar=True*, *s=10.0*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pl.py#L184-L276)  
Scatter plot using the SAM projection or another input projection.

Deprecated: The function sam is deprecated and will be removed in the future. Use :func:\`scanpy.pl.embedding\` instead.

Deprecated since version 1.13.0: Use [`scanpy.pl.embedding()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.embedding.html#scanpy.pl.embedding "scanpy.pl.embedding") instead.

Parameters:  
**projection** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (default: `'X_umap'`)  
A case-sensitive string indicating the projection to display (a key in adata.obsm) or a 2D numpy array with cell coordinates. If None, projection defaults to UMAP.

**c** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Cell color values overlaid on the projection. Can be a string from adata.obs to overlay cluster assignments / annotations or a 1D numpy array.

**axes** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Plot output to the specified, existing axes. If None, create new figure window.

**kwargs** [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")  
all keyword arguments in matplotlib.pyplot.scatter are eligible.

Return type:  
[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")
