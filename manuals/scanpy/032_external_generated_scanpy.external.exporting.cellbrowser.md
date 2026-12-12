# scanpy.external.exporting.cellbrowser

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.exporting.cellbrowser.html

scanpy.external.exporting.cellbrowser(*adata*, *data_dir*, *data_name*, *\**, *embedding_keys=None*, *annot_keys=('louvain', 'percent_mito', 'n_genes', 'n_counts')*, *cluster_field='louvain'*, *nb_marker=50*, *skip_matrix=False*, *html_dir=None*, *port=None*, *do_debug=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/exporting.py#L479-L603)  
Export adata to a UCSC Cell Browser project directory.

Deprecated: The function cellbrowser is deprecated and will be removed in the future. Use :doc:\`cb.scanpyToCellbrowser \<cellbrowser:scanpy\>\` directly.

Deprecated since version 1.13.0: Use [cb.scanpyToCellbrowser](https://cellbrowser.readthedocs.io/en/master/scanpy.html "(in cellbrowser v0.post0.dev474)") directly.

If `html_dir` is set, subsequently build the html files from the project directory into `html_dir`. If `port` is set, start an HTTP server in the background and serve `html_dir` on `port`.

By default, export all gene expression data from `adata.raw`, the annotations `louvain`, `percent_mito`, `n_genes` and `n_counts` and the top `nb_marker` cluster markers. All existing files in data_dir are overwritten, except `cellbrowser.conf`.

See [UCSC Cellbrowser](https://github.com/maximilianh/cellBrowser) for details.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix

**data_dir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Path to directory for exported Cell Browser files. Usually these are the files `exprMatrix.tsv.gz`, `meta.tsv`, coordinate files like `tsne.coords.tsv`, and cluster marker gene lists like `markers.tsv`. A file `cellbrowser.conf` is also created with pointers to these files. As a result, each adata object should have its own project_dir.

**data_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Name of dataset in Cell Browser, a string without special characters. This is written to `data_dir/cellbrowser.conf`. Ideally this is a short unique name for the dataset, like `"pbmc3k"` or `"tabulamuris"`.

**embedding_keys** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
2-D embeddings in `adata.obsm` to export. The prefix `X_` or `X_draw_graph_` is not necessary. Coordinates missing from `adata` are skipped. By default (or when specifying `'all'` or `None`), these keys are tried: \[`"tsne"`, `"umap"`, `"pagaFa"`, `"pagaFr"`, `"pagaUmap"`, `"phate"`, `"fa"`, `"fr"`, `"kk"`, `"drl"`, `"rt"`, `"trimap"`\]. For these, default display labels are automatically used. For other values, you can specify a mapping from coordinate name to display label, e.g. `{"tsne": "t-SNE by Scanpy"}`.

**annot_keys** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `('louvain', 'percent_mito', 'n_genes', 'n_counts')`)  
Annotations in `adata.obsm` to export. Can be a mapping from annotation column name to display label. Specify `None` for all available columns in `.obs`.

**skip_matrix** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Do not export the matrix. If you had previously exported this adata into the same `data_dir`, then there is no need to export the whole matrix again. This option will make the export a lot faster, e.g. when only coordinates or meta data were changed.

**html_dir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If this variable is set, the export will build html files from `data_dir` to `html_dir`, creating html/js/json files. Usually there is one global html output directory for all datasets. Often, `html_dir` is located under a webserver’s (like Apache) htdocs directory or is copied to one. A directory `html_dir`/`project_name` will be created and an index.html will be created under `html_dir` for all subdirectories. Existing files will be overwritten. If do not to use html_dir, you can use the command line tool `cbBuild` to build the html directory.

**port** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If this variable and `html_dir` are set, Python’s built-in web server will be spawned as a daemon in the background and serve the files under `html_dir`. To kill the process, call `cellbrowser.cellbrowser.stop()`.

**do_debug** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Activate debugging output

Examples

See this [tutorial](https://github.com/scverse/scanpy_usage/tree/master/181126_Cellbrowser_exports).
