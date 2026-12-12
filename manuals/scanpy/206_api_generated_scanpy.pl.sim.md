# scanpy.pl.sim

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.sim.html

scanpy.pl.sim(*adata*, *\**, *tmax_realization=None*, *as_heatmap=False*, *shuffle=False*, *show=None*, *marker='.'*, *rng=0(legacy)*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L1292-L1369)  
Plot results of simulation.

Deprecated: The function sim is deprecated and will be removed in the future.

Deprecated since version 1.13.0.

Parameters:  
**tmax_realization** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of observations in one realization of the time series. The data matrix adata.X consists in concatenated realizations.

**as_heatmap** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot the timeseries as heatmap.

**shuffle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Shuffle the data.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {{`'.pdf'`, `'.png'`, `'.svg'`}}.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
