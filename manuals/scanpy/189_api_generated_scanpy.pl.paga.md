# scanpy.pl.paga

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html

scanpy.pl.paga(*adata*, *\**, *threshold=None*, *color=None*, *layout=None*, *layout_kwds=mappingproxy({})*, *init_pos=None*, *root=0*, *labels=None*, *single_component=False*, *solid_edges='connectivities'*, *dashed_edges=None*, *transitions=None*, *fontsize=None*, *fontweight='bold'*, *fontoutline=None*, *text_kwds=mappingproxy({})*, *node_size_scale=1.0*, *node_size_power=0.5*, *edge_width_scale=1.0*, *min_edge_width=None*, *max_edge_width=None*, *arrowsize=30*, *title=None*, *left_margin=0.01*, *rng=None*, *pos=None*, *normalize_to_color=False*, *cmap=None*, *cax=None*, *colorbar=None*, *cb_kwds=mappingproxy({})*, *ncols=None*, *frameon=None*, *add_pos=True*, *export_to_gexf=False*, *use_raw=True*, *colors=None*, *groups=None*, *plot=True*, *show=None*, *ax=None*, *save=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/plotting/legacy/_tools/paga.py#L353-L746)  
Plot the PAGA graph through thresholding low-connectivity edges.

Compute a coarse-grained layout of the data. Reuse this by passing `init_pos='paga'` to [`umap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.umap.html#scanpy.tl.umap "scanpy.tl.umap") or [`draw_graph()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.draw_graph.html#scanpy.tl.draw_graph "scanpy.tl.draw_graph") and obtain embeddings with more meaningful global topology \[[Wolf *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\].

This uses ForceAtlas2 or igraph’s layout algorithms for most layouts \[[Csárdi and Nepusz, 2006](https://scanpy.scverse.org/en/stable/references.html#id17 "G. Csárdi and T. Nepusz. The igraph software package for complex network research. InterJournal Complex Systems, pages 1695, 2006. URL: https://www.bibsonomy.org/bibtex/252e3e774bac8424cc9a3845a9c597344/lantiq.")\].

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Do not draw edges for weights below this threshold. Set to 0 if you want all edges. Discarding low-connectivity edges helps in getting a much clearer picture of the graph.

**color** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Gene name or `obs` annotation defining the node colors. Also plots the degree of the abstracted graph when passing {`'degree_dashed'`, `'degree_solid'`}.

Can be also used to visualize pie chart at each node in the following form: `{<group name or index>: {<color>: <fraction>, ...}, ...}`. If the fractions do not sum to 1, a new category called `'rest'` colored grey will be created.

**labels** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The node labels. If `None`, this defaults to the group labels stored in the categorical for which [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.paga.html#scanpy.tl.paga "scanpy.tl.paga") has been computed.

**pos** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Two-column array-like storing the x and y coordinates for drawing. Otherwise, path to a `.gdf` file that has been exported from Gephi or a similar graph visualization software.

**layout** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'fr'`, `'drl'`, `'kk'`, `'grid_fr'`, `'lgl'`, `'rt'`, `'rt_circular'`, `'fa'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'eq_tree'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Plotting layout that computes positions. `'fa'` stands for “ForceAtlas2”, `'fr'` stands for “Fruchterman-Reingold”, `'rt'` stands for “Reingold-Tilford”, `'eq_tree'` stands for “eqally spaced tree”. All but `'fa'` and `'eq_tree'` are igraph layouts. All other igraph layouts are also permitted. See also parameter `pos` and [`draw_graph()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.draw_graph.html#scanpy.tl.draw_graph "scanpy.tl.draw_graph").

**layout_kwds** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Keywords for the layout.

**init_pos** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Two-column array storing the x and y coordinates for initializing the layout.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

Applies to layouts with random initialization like `'fr'`.

**root** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0`)  
If choosing a tree layout, this is the index of the root node or a list of root node indices. If this is a non-empty vector then the supplied node IDs are used as the roots of the trees (or a single tree if the graph is connected). If this is `None` or an empty list, the root vertices are automatically calculated based on topological sorting.

**transitions** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key for `.uns['paga']` that specifies the matrix that stores the arrows, for instance `'transitions_confidence'`.

**solid_edges** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'connectivities'`)  
Key for `.uns['paga']` that specifies the matrix that stores the edges to be drawn solid black.

**dashed_edges** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key for `.uns['paga']` that specifies the matrix that stores the edges to be drawn dashed grey. If `None`, no dashed edges are drawn.

**single_component** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Restrict to largest connected component.

**fontsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Font size for node labels.

**fontoutline** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Width of the white outline around fonts.

**text_kwds** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Keywords for [`text()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.text.html#matplotlib.axes.Axes.text "(in Matplotlib v3.11.2)").

**node_size_scale** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
Increase or decrease the size of the nodes.

**node_size_power** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.5`)  
The power with which groups sizes influence the radius of the nodes.

**edge_width_scale** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
Edge with scale in units of `rcParams['lines.linewidth']`.

**min_edge_width** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Min width of solid edges.

**max_edge_width** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Max width of solid and dashed edges.

**arrowsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
For directed graphs, choose the size of the arrow head head’s length and width. See :py:class: `matplotlib.patches.FancyArrowPatch` for attribute `mutation_scale` for more info.

**export_to_gexf** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Export to gexf format to be read by graph visualization programs such as Gephi.

**normalize_to_color** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to normalize categorical plots to `color` or the underlying grouping.

**cmap** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Colormap`](https://matplotlib.org/stable/api/_as_gen/matplotlib.colors.Colormap.html#matplotlib.colors.Colormap "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The color map.

**cax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object for a potential colorbar.

**cb_kwds** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Keyword arguments for [`Colorbar`](https://matplotlib.org/stable/api/colorbar_api.html#matplotlib.colorbar.Colorbar "(in Matplotlib v3.11.2)"), for instance, `ticks`.

**ncols** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of panels shown per row when plotting multiple colors. If `None`, all panels are shown in a single row.

**add_pos** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Add the positions to `adata.uns['paga']`.

**title** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Provide a title.

**frameon** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Draw a frame around the PAGA graph.

**plot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `False`, do not create the figure, simply compute the layout.

**save** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or a `str`, save the figure. A string is appended to the default filename. Infer the filetype if ending on {`'.pdf'`, `'.png'`, `'.svg'`}.

**ax** [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A matplotlib axes object.

Return type:  
[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `show==False`, one or more [`Axes`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.html#matplotlib.axes.Axes "(in Matplotlib v3.11.2)") objects. Adds `'pos'` to `adata.uns['paga']` if `add_pos` is `True`.

Examples

    import scanpy as sc
    adata = sc.datasets.pbmc3k_processed()
    sc.tl.paga(adata, groups='louvain')
    sc.pl.paga(adata)

![](https://scanpy.scverse.org/en/stable/_images/96933aa992712e9a66710f8f88970f68b347fa3d6ffd530990a8b95d2546a153.png)

You can increase node and edge sizes by specifying additional arguments.

    sc.pl.paga(adata, node_size_scale=10, edge_width_scale=2)

![](https://scanpy.scverse.org/en/stable/_images/b8c41ce869c2bbf78f4d777736110775c853797c74c43ea3b2720af94238da15.png)

Notes

When initializing the positions, note that – for some reason – igraph mirrors coordinates along the x axis… that is, you should increase the `maxiter` parameter by 1 if the layout is flipped.

See also

[`tl.paga`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.paga.html#scanpy.tl.paga "scanpy.tl.paga"), [`pl.paga_compare`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_compare.html#scanpy.pl.paga_compare "scanpy.pl.paga_compare"), [`pl.paga_path`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_path.html#scanpy.pl.paga_path "scanpy.pl.paga_path")
