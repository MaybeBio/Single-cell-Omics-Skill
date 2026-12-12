# scanpy.pl.pca_loadings

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_loadings.html

scanpy.pl.pca_loadings(*adata*, *components=None*, *\**, *include_lowest=True*, *n_points=None*, *show=None*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/__init__.py#L109-L177)  
Rank genes according to contributions to PCs.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**components** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
For example, `'1,2,3'` means `[1, 2, 3]`, first, second, third principal component.

**include_lowest** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to show the variables with both highest and lowest loadings.

**show** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Show the plot, do not return axis.

**n_points** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of variables to plot for each component.

**save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}.

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc3k_processed()

Show first 3 components loadings

    sc.pl.pca_loadings(adata, components = '1,2,3')

![](https://scanpy.scverse.org/en/stable/_images/3f6c30a6c4ce8ed39c1f1fc0dbfe43004c37f4fb7ae4cd203df68ac17f0f03c0.png)
