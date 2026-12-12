# scanpy.external.exporting.spring_project

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.exporting.spring_project.html

scanpy.external.exporting.spring_project(*adata*, *project_dir*, *embedding_method*, *\**, *subplot_name=None*, *cell_groupings=None*, *custom_color_tracks=None*, *total_counts_key='n_counts'*, *neighbors_key=None*, *overwrite=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/exporting.py#L29-L250)  
Export to a SPRING project directory \[[Weinreb *et al.*, 2017](https://scanpy.scverse.org/en/stable/references.html#id75 "Caleb Weinreb, Samuel Wolock, and Allon M Klein. Spring: a kinetic interface for visualizing high dimensional single-cell expression data. Bioinformatics, 34(7):1246–1248, dec 2017. URL: https://doi.org/10.1093/bioinformatics/btx792, doi:10.1093/bioinformatics/btx792.")\].

Deprecated: The function spring_project is deprecated and will be removed in the future. Use a different viewer like e.g. \`vitessce \<https://vitessce.io/\>\`\_.

Deprecated since version 1.13.0: Use a different viewer like e.g. [vitessce](https://vitessce.io/).

Visualize annotation present in `adata`. By default, export all gene expression data from `adata.raw` and categorical and continuous annotations present in `adata.obs`.

See [SPRING](https://github.com/AllonKleinLab/SPRING) or Weinreb *et al.* \[[2017](https://scanpy.scverse.org/en/stable/references.html#id75 "Caleb Weinreb, Samuel Wolock, and Allon M Klein. Spring: a kinetic interface for visualizing high dimensional single-cell expression data. Bioinformatics, 34(7):1246–1248, dec 2017. URL: https://doi.org/10.1093/bioinformatics/btx792, doi:10.1093/bioinformatics/btx792.")\] for details.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix: `adata.uns['neighbors']` needs to be present.

**project_dir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Path to directory for exported SPRING files.

**embedding_method** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Name of a 2-D embedding in `adata.obsm`

**subplot_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Name of subplot folder to be created at `project_dir+"/"+subplot_name`

**cell_groupings** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Instead of importing all categorical annotations when `None`, pass a list of keys for `adata.obs`.

**custom_color_tracks** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Specify specific `adata.obs` keys for continuous coloring.

**total_counts_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'n_counts'`)  
Name of key for total transcript counts in `adata.obs`.

**overwrite** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
When `True`, existing counts matrices in `project_dir` are overwritten.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Examples

See this [tutorial](https://github.com/scverse/scanpy_usage/tree/master/171111_SPRING_export).
