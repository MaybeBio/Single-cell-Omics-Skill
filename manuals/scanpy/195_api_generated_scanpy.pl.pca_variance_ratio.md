# scanpy.pl.pca_variance_ratio

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_variance_ratio.html

scanpy.pl.pca_variance_ratio(*adata*, *n_pcs=30*, *\**, *log=False*, *show=None*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L180-L230)  
Plot the variance ratio.

Parameters:  
**n_pcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of PCs to show.

**log** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Plot on logarithmic scale..

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}.

Examples

Plot the variance ratio for the first 30 PCs.

    import scanpy as sc
    adata = sc.datasets.pbmc3k_processed()
    sc.pl.pca_variance_ratio(adata)

![](https://scanpy.scverse.org/en/stable/_images/7a8a5032f0e337c69c3cfc8abc9d127accc4417e28581fea33c72481b38d7624.png)

Plot on a logarithmic scale.

    sc.pl.pca_variance_ratio(adata, log=True)

![](https://scanpy.scverse.org/en/stable/_images/d5522c49313267df11f9dbad5e4fca97ab27aeb47d4bc6c00b305c43a6c2e9dd.png)
