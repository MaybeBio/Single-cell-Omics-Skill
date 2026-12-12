# Plotting:pl

> Source: https://scanpy.scverse.org/en/stable/api/plotting.html

# Plotting: `pl`

The plotting module [`scanpy.pl`](#module-scanpy.pl "scanpy.pl") largely parallels the `tl.*` and a few of the `pp.*` functions. For most tools and for some preprocessing functions, you’ll find a plotting function with the same name.

See [Core plotting functions](https://scanpy.scverse.org/en/stable/tutorials/plotting/core.html) for an overview of how to use these functions.

Note

See the [Settings](https://scanpy.scverse.org/en/stable/api/settings.html#settings) section for all important plotting configurations.

## Generic

Functions with both backends:

|                                                                                                                                                             |                                                                             |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`pl.scatter`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.scatter.html#scanpy.pl.scatter "scanpy.pl.scatter")                             | Scatter plot along observations or variables axes.                          |
| [`pl.heatmap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html#scanpy.pl.heatmap "scanpy.pl.heatmap")                             | Heatmap of the expression values of genes.                                  |
| [`pl.dotplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")                             | Make a *dot plot* of the expression values of `var_names`.                  |
| [`pl.tracksplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.tracksplot.html#scanpy.pl.tracksplot "scanpy.pl.tracksplot")                 | Compact plot of expression of a list of genes.                              |
| [`pl.violin`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.violin.html#scanpy.pl.violin "scanpy.pl.violin")                                 | Violin plot.                                                                |
| [`pl.stacked_violin`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.stacked_violin.html#scanpy.pl.stacked_violin "scanpy.pl.stacked_violin") | Stacked violin plots.                                                       |
| [`pl.matrixplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.matrixplot.html#scanpy.pl.matrixplot "scanpy.pl.matrixplot")                 | Create a heatmap of the mean expression values per group of each var_names. |
| [`pl.ranking`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.ranking.html#scanpy.pl.ranking "scanpy.pl.ranking")                             | Plot rankings.                                                              |

Helper for computing dot areas, e.g. for [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot"):

|                                                                                                                                     |                                                                                                                                                              |
|-------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`pl.dot_area`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dot_area.html#scanpy.pl.dot_area "scanpy.pl.dot_area") | Dot area transform, e.g. for [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot"). |

Legacy (matplotlib) only:

|                                                                                                                                             |                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| [`pl.clustermap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.clustermap.html#scanpy.pl.clustermap "scanpy.pl.clustermap") | Hierarchically-clustered heatmap.                         |
| [`pl.dendrogram`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dendrogram.html#scanpy.pl.dendrogram "scanpy.pl.dendrogram") | Plot a dendrogram of the categories defined in `groupby`. |

## Classes

These classes allow fine tuning of visual parameters.

|                                                                                                                                                                 |                                                                                |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`pl.DotPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.DotPlot.html#scanpy.pl.DotPlot "scanpy.pl.DotPlot")                         | Allows the visualization of two values that are encoded as dot size and color. |
| [`pl.MatrixPlot`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.MatrixPlot.html#scanpy.pl.MatrixPlot "scanpy.pl.MatrixPlot")             | Allows the visualization of values using a color map.                          |
| [`pl.StackedViolin`](https://scanpy.scverse.org/en/stable/api/generated/classes/scanpy.pl.StackedViolin.html#scanpy.pl.StackedViolin "scanpy.pl.StackedViolin") | Stacked violin plots.                                                          |

## Preprocessing

Methods for visualizing quality control and results of preprocessing functions.

|                                                                                                                                                                                                                 |                                                                                      |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| [`pl.highest_expr_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.highest_expr_genes.html#scanpy.pl.highest_expr_genes "scanpy.pl.highest_expr_genes")                                     | Fraction of counts assigned to each gene over all cells.                             |
| [`pl.highly_variable_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.highly_variable_genes.html#scanpy.pl.highly_variable_genes "scanpy.pl.highly_variable_genes")                         | Plot dispersions or normalized variance versus means for genes.                      |
| [`pl.scrublet_score_distribution`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.scrublet_score_distribution.html#scanpy.pl.scrublet_score_distribution "scanpy.pl.scrublet_score_distribution") | Plot histogram of doublet scores for observed transcriptomes and simulated doublets. |

## Tools

Methods that extract and visualize tool-specific annotation in an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object. For any method in module `tl`, there is a method with the same name in `pl`.

### PCA

|                                                                                                                                 |                                  |
|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| [`pl.pca`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca.html#scanpy.pl.pca "scanpy.pl.pca")                 | Scatter plot in PCA coordinates. |
| [`pl.ranking`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.ranking.html#scanpy.pl.ranking "scanpy.pl.ranking") | Plot rankings.                   |

[`ranking()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.ranking.html#scanpy.pl.ranking "scanpy.pl.ranking") replaces [`pca_loadings()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_loadings.html#scanpy.pl.pca_loadings "scanpy.pl.pca_loadings") and [`pca_variance_ratio()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_variance_ratio.html#scanpy.pl.pca_variance_ratio "scanpy.pl.pca_variance_ratio") in the new (HoloViews) backend.

|                                                                                                                                                                             |                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`pl.pca_loadings`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_loadings.html#scanpy.pl.pca_loadings "scanpy.pl.pca_loadings")                         | Rank genes according to contributions to PCs. |
| [`pl.pca_variance_ratio`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_variance_ratio.html#scanpy.pl.pca_variance_ratio "scanpy.pl.pca_variance_ratio") | Plot the variance ratio.                      |
| [`pl.pca_overview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.pca_overview.html#scanpy.pl.pca_overview "scanpy.pl.pca_overview")                         | Plot PCA results.                             |

### Embeddings

Functions with both backends:

|                                                                                                                                             |                                      |
|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| [`pl.umap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.umap.html#scanpy.pl.umap "scanpy.pl.umap")                         | Scatter plot in UMAP basis.          |
| [`pl.tsne`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.tsne.html#scanpy.pl.tsne "scanpy.pl.tsne")                         | Scatter plot in tSNE basis.          |
| [`pl.diffmap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.diffmap.html#scanpy.pl.diffmap "scanpy.pl.diffmap")             | Scatter plot in Diffusion Map basis. |
| [`pl.draw_graph`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.draw_graph.html#scanpy.pl.draw_graph "scanpy.pl.draw_graph") | Scatter plot in graph-drawing basis. |

Compute densities on embeddings.

|                                                                                                                                                                         |                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| [`pl.embedding_density`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.embedding_density.html#scanpy.pl.embedding_density "scanpy.pl.embedding_density") | Plot the density of cells in an embedding (per condition). |

Legacy (matplotlib) only:

|                                                                                                                                         |                                                                        |
|-----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`pl.spatial`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.spatial.html#scanpy.pl.spatial "scanpy.pl.spatial")         | Scatter plot in spatial coordinates.                                   |
| [`pl.embedding`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.embedding.html#scanpy.pl.embedding "scanpy.pl.embedding") | Scatter plot for user specified embedding basis (e.g. umap, pca, etc). |

### Branching trajectories and pseudotime, clustering

Visualize clusters using one of the embedding methods passing e.g. `color='leiden'`.

|                                                                                                                                                                                         |                                                                             |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`pl.dpt_groups_pseudotime`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dpt_groups_pseudotime.html#scanpy.pl.dpt_groups_pseudotime "scanpy.pl.dpt_groups_pseudotime") | Plot groups and pseudotime.                                                 |
| [`pl.dpt_timeseries`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dpt_timeseries.html#scanpy.pl.dpt_timeseries "scanpy.pl.dpt_timeseries")                             | Heatmap of pseudotime series.                                               |
| [`pl.paga`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga")                                                                     | Plot the PAGA graph through thresholding low-connectivity edges.            |
| [`pl.paga_path`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_path.html#scanpy.pl.paga_path "scanpy.pl.paga_path")                                                 | Gene expression and annotation changes along paths in the abstracted graph. |
| [`pl.paga_compare`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_compare.html#scanpy.pl.paga_compare "scanpy.pl.paga_compare")                                     | Scatter and PAGA graph side-by-side.                                        |

Visualize hierarchical clustering results as a heatmap.

|                                                                                                                                                                             |                                                                                                                                                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`pl.correlation_matrix`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.correlation_matrix.html#scanpy.pl.correlation_matrix "scanpy.pl.correlation_matrix") | Plot the correlation matrix computed as part of [`scanpy.tl.dendrogram()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dendrogram.html#scanpy.tl.dendrogram "scanpy.tl.dendrogram"). |

### Marker genes

|                                                                                                                                                                                                                                     |                                                                                                                                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`pl.rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups.html#scanpy.pl.rank_genes_groups "scanpy.pl.rank_genes_groups")                                                             | Plot ranking of genes.                                                                                                                                                                        |
| [`pl.rank_genes_groups_violin`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_violin.html#scanpy.pl.rank_genes_groups_violin "scanpy.pl.rank_genes_groups_violin")                                 | Plot ranking of genes for all tested comparisons.                                                                                                                                             |
| [`pl.rank_genes_groups_stacked_violin`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_stacked_violin.html#scanpy.pl.rank_genes_groups_stacked_violin "scanpy.pl.rank_genes_groups_stacked_violin") | Plot ranking of genes using stacked_violin plot.                                                                                                                                              |
| [`pl.rank_genes_groups_heatmap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_heatmap.html#scanpy.pl.rank_genes_groups_heatmap "scanpy.pl.rank_genes_groups_heatmap")                             | Plot ranking of genes using heatmap plot (see [`heatmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html#scanpy.pl.heatmap "scanpy.pl.heatmap")).                |
| [`pl.rank_genes_groups_dotplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_dotplot.html#scanpy.pl.rank_genes_groups_dotplot "scanpy.pl.rank_genes_groups_dotplot")                             | Plot ranking of genes using dotplot plot (see [`dotplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.dotplot.html#scanpy.pl.dotplot "scanpy.pl.dotplot")).                |
| [`pl.rank_genes_groups_matrixplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_matrixplot.html#scanpy.pl.rank_genes_groups_matrixplot "scanpy.pl.rank_genes_groups_matrixplot")                 | Plot ranking of genes using matrixplot plot (see [`matrixplot()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.matrixplot.html#scanpy.pl.matrixplot "scanpy.pl.matrixplot")). |
| [`pl.rank_genes_groups_tracksplot`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.rank_genes_groups_tracksplot.html#scanpy.pl.rank_genes_groups_tracksplot "scanpy.pl.rank_genes_groups_tracksplot")                 | Plot ranking of genes using heatmap plot (see [`heatmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.heatmap.html#scanpy.pl.heatmap "scanpy.pl.heatmap")).                |
