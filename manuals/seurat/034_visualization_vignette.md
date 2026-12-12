# Data visualization methods in Seurat

> Source: https://satijalab.org/seurat/articles/visualization_vignette.html

#### Compiled: December 01, 2026

Source: [vignettes/visualization_vignette.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/visualization_vignette.Rmd) `visualization_vignette.Rmd`

Here, we demonstrate visualization techniques in Seurat using our previously computed Seurat object from the 2,700 PBMC guided clustering tutorial. You can access the dataset and load it into a Seurat object using [SeuratData](https://github.com/satijalab/seurat-data).

Install the required SeuratData datasets before starting the analysis.

```r
SeuratData::InstallData("pbmc3k")
```

```r
library(Seurat)
library(SeuratData)
library(ggplot2)
library(patchwork)
pbmc3k.final <- LoadData("pbmc3k", type = "pbmc3k.final")
pbmc3k.final[["RNA"]] <- as(pbmc3k.final[["RNA"]], Class = "Assay5")
pbmc3k.final <- NormalizeData(pbmc3k.final)
pbmc3k.final <- FindVariableFeatures(pbmc3k.final)
pbmc3k.final <- ScaleData(pbmc3k.final)
pbmc3k.final$groups <- sample(c("group1", "group2"), size = ncol(pbmc3k.final), replace = TRUE)
features <- c("LYZ", "CCL5", "IL32", "PTPRCAP", "FCGR3A", "PF4")
pbmc3k.final
```

    ## An object of class Seurat
    ## 13714 features across 2638 samples within 1 assay
    ## Active assay: RNA (13714 features, 2000 variable features)
    ##  3 layers present: data, counts, scale.data
    ##  2 dimensional reductions calculated: pca, umap

## Five visualizations of marker feature expression

```r
# Ridge plots - from ggridges. Visualize single cell expression distributions in each cluster
RidgePlot(pbmc3k.final, features = features, ncol = 2)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/expression-plots-1.png)

```r
# Violin plot - Visualize single cell expression distributions in each cluster
VlnPlot(pbmc3k.final, features = features)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/expression-plots-2.png)

```r
# Feature plot - visualize feature expression in low-dimensional space
FeaturePlot(pbmc3k.final, features = features)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/expression-plots-3.png)

```r
# Dot plots - the size of the dot corresponds to the percentage of cells expressing the feature in each cluster. The color represents the average expression level
DotPlot(pbmc3k.final, features = features) + RotatedAxis()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/expression-plots-2-1.png)

```r
# Single cell heatmap of feature expression
DoHeatmap(subset(pbmc3k.final, downsample = 100), features = features, size = 3)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/expression-plots-2-2.png)

## Customizing `FeaturePlot`

```r
# Plot a legend to map colors to expression levels
FeaturePlot(pbmc3k.final, features = 'MS4A1')
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/featureplot-1.png)

```r
# Adjust the contrast in the plot
FeaturePlot(pbmc3k.final, features = 'MS4A1', min.cutoff = 1, max.cutoff = 3)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/featureplot-2.png)

```r
# Calculate feature-specific contrast levels based on quantiles of non-zero expression. Particularly useful when plotting multiple markers
FeaturePlot(pbmc3k.final, features = c('MS4A1', "PTPRCAP"), min.cutoff = "q10", max.cutoff = "q90")
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/featureplot2-1.png)

```r
# Visualize co-expression of two features simultaneously
FeaturePlot(pbmc3k.final, features = c('MS4A1', 'CD79A'), blend = TRUE)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/featureplot2-2.png)

```r
# Split visualization to view expression by groups (replaces FeatureHeatmap)
FeaturePlot(pbmc3k.final, features = c('MS4A1', 'CD79A'), split.by = 'groups')
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/featureplot-split-1.png)

## Other visualization functionality

```r
# Violin plots can also be split on some variable. Simply add the splitting variable to object metadata and pass it to the split.by argument
VlnPlot(pbmc3k.final, features = 'percent.mt', split.by = 'groups')
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/new-functions-1.png)

```r
# SplitDotPlotGG is replaced with the `split.by` parameter for DotPlot
DotPlot(pbmc3k.final, features = features, split.by = 'groups') + RotatedAxis()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/new-functions-2.png)

```r
# DimPlot replaces TSNEPlot, PCAPlot, etc., and plots either "umap", "tsne", or "pca" by default, in that order
DimPlot(pbmc3k.final)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/new-functions-3.png)

```r
pbmc3k.final.no.umap <- pbmc3k.final
pbmc3k.final.no.umap[['umap']] <- NULL
DimPlot(pbmc3k.final.no.umap) + RotatedAxis()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/new-functions-4.png)

```r
# DoHeatmap now shows a grouping bar, splitting the heatmap into groups or clusters. This can be changed with the `group.by` parameter
DoHeatmap(pbmc3k.final, features = VariableFeatures(pbmc3k.final)[1:100], cells = 1:500, size = 4, angle = 90) + NoLegend()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/marker-heatmap-1.png)

## Applying themes to plots

With Seurat, all plotting functions return plots as ggplot2 objects by default, allowing one to easily customize plots just like any other ggplot2-based plot.

```r
baseplot <- DimPlot(pbmc3k.final, reduction = 'umap')
# Add custom labels and titles
baseplot + labs(title = 'Clustering of 2,700 PBMCs')
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/plot-themes-1.png)

```r
# Seurat also provides several built-in themes, such as DarkTheme; for more details see ?SeuratTheme
baseplot + DarkTheme()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/plot-themes-2.png)

We can also chain themes together:

```r
baseplot + FontSize(x.title = 20, y.title = 20) + NoLegend()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/plot-themes-2-1.png)

```r
plot <- baseplot + DarkTheme() +
    theme(axis.title = element_text(size = 18), legend.text = element_text(size = 18)) +
    guides(colour = guide_legend(override.aes = list(size = 10)))

plot
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/plot-themes-3-1.png)

```r
# ggsave(filename = "../output/images/visualization_vignette.jpg", height = 7, width = 12, plot = plot, quality = 50)
```

## Interactive plotting features

Seurat utilizes R’s `plotly` graphing library to create interactive plots. This interactive plotting feature works with any ggplot2-based scatter plots (requires a `geom_point` layer). To use, simply make a ggplot2-based scatter plot (such as [`DimPlot()`](/seurat/reference/dimplot) or [`FeaturePlot()`](/seurat/reference/featureplot)) and pass the resulting plot to [`HoverLocator()`](/seurat/reference/hoverlocator)

```r
# Include additional data to display alongside cell names by passing in a data frame of information.
# Works well when using FetchData
plot <- FeaturePlot(pbmc3k.final, features = 'MS4A1')
HoverLocator(plot = plot, information = FetchData(pbmc3k.final, vars = c('ident', 'PC_1', 'nFeature_RNA')))
```

Another interactive feature provided by Seurat is being able to manually select cells for further investigation. We have found this particularly useful for small clusters that do not always separate using unbiased clustering, but which look tantalizingly distinct. You can now select these cells by creating a ggplot2-based scatter plot (such as with [`DimPlot()`](/seurat/reference/dimplot) or [`FeaturePlot()`](/seurat/reference/featureplot)), and passing the returned plot to [`CellSelector()`](/seurat/reference/cellselector). [`CellSelector()`](/seurat/reference/cellselector) will return a vector with the names of the points selected, so that you can then set them to a new identity class and perform differential expression.

For example, let’s pretend that DCs had merged with monocytes in the clustering, but we wanted to see what was unique about them based on their position in the tSNE plot.

```r
pbmc3k.final <- RenameIdents(pbmc3k.final, "DC" = "CD14+ Mono")
plot <- DimPlot(pbmc3k.final, reduction = 'umap')
select.cells <- CellSelector(plot = plot)
```

![](assets/pbmc_select.gif)

We can then change the identity of these cells to turn them into their own mini-cluster.

```r
head(select.cells)
```

    ## [1] "AAGATTACCGCCTT" "AAGCCATGAACTGC" "AATTACGAATTCCT" "ACCCGTTGCTTCTA"
    ## [5] "ACGAGGGACAGGAG" "ACGTGATGCCATGA"

```r
Idents(pbmc3k.final, cells = select.cells) <- 'NewCells'

# Now, we find markers that are specific to the new cells, and find clear DC markers
newcells.markers <- FindMarkers(pbmc3k.final, ident.1 = "NewCells", ident.2 = "CD14+ Mono", min.diff.pct = 0.3, only.pos = TRUE)
head(newcells.markers)
```

    ##                 p_val avg_log2FC pct.1 pct.2    p_val_adj
    ## FCER1A   3.239004e-69   6.504163 0.800 0.017 4.441970e-65
    ## SERPINF1 7.761413e-36   5.456560 0.457 0.013 1.064400e-31
    ## HLA-DQB2 1.721094e-34   4.752397 0.429 0.010 2.360309e-30
    ## CD1C     2.304106e-33   4.929607 0.514 0.025 3.159851e-29
    ## ENHO     5.099765e-32   5.076634 0.400 0.010 6.993818e-28
    ## ITM2C    4.299994e-29   5.660234 0.371 0.010 5.897012e-25

Using `CellSelector` to Automatically Assign Cell Identities

In addition to returning a vector of cell names, [`CellSelector()`](/seurat/reference/cellselector) can also take the selected cells and assign a new identity to them, returning a Seurat object with the identity classes already set. This is done by passing the Seurat object used to make the plot into [`CellSelector()`](/seurat/reference/cellselector), as well as an identity class. As an example, we’re going to select the same set of cells as before, and set their identity class to “selected”

```r
pbmc3k.final <- CellSelector(plot = plot, object = pbmc3k.final, ident = 'selected')
```

![](assets/pbmc_select.gif)

```r
levels(pbmc3k.final)
```

    ## [1] "selected"     "Naive CD4 T"  "Memory CD4 T" "CD14+ Mono"   "B"
    ## [6] "CD8 T"        "FCGR3A+ Mono" "NK"           "Platelet"

## Plotting Accessories

Seurat also provides accessory functions for manipulating and combining plots.

```r
# LabelClusters and LabelPoints will label clusters (a coloring variable) or individual points on a ggplot2-based scatter plot
plot <- DimPlot(pbmc3k.final, reduction = 'pca') + NoLegend()
LabelClusters(plot = plot, id = 'ident')
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/labelling-1.png)

```r
# Both functions support `repel`, which will intelligently stagger labels and draw connecting lines from the labels to the points or clusters
LabelPoints(plot = plot, points = TopCells(object = pbmc3k.final[['pca']]), repel = TRUE)
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/labelling-2.png)

In early Seurat versions, we used the [`CombinePlots()`](/seurat/reference/combineplots) function to combine multiple plots together.

All plotting functions now use the `patchwork` system, which allows for more flexible plot arrangements and easier customization of combined plots; see the [patchwork website](https://patchwork.data-imaginist.com/) for more details and examples.

```r
plot1 <- DimPlot(pbmc3k.final)
# Create scatter plot with the Pearson correlation value as the title
plot2 <- FeatureScatter(pbmc3k.final, feature1 = 'LYZ', feature2 = 'CCL5')
# Combine two plots
plot1 + plot2
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/combining-plots-1.png)

```r
# Remove the legend from all plots
(plot1 + plot2) & NoLegend()
```

![](https://satijalab.org/seurat/articles/visualization_vignette_files/figure-html/combining-plots-2.png)

**Session Info**

```r
sessioninfo::session_info(pkgs = "attached")
```

    ## ─ Session info ───────────────────────────────────────────────────────────────
    ##  setting  value
    ##  version  R version 4.6.2 (2026-10-29)
    ##  os       Ubuntu 26.04.1 LTS
    ##  system   x86_64, linux-gnu
    ##  ui       X11
    ##  language en
    ##  collate  en_US.UTF-8
    ##  ctype    en_US.UTF-8
    ##  tz       Etc/UTC
    ##  date     2026-12-01
    ##  pandoc   3.7.0.2 @ /usr/bin/ (via rmarkdown)
    ##  quarto   NA
    ##
    ## ─ Packages ───────────────────────────────────────────────────────────────────
    ##  package                 * version    date (UTC) lib source
    ##  bmcite.SeuratData       * 0.3.0      2026-11-30 [1] local
    ##  ggplot2                 * 4.0.4      2026-11-14 [1] CRAN (R 4.6.2)
    ##  hcabm40k.SeuratData     * 3.0.0      2026-11-30 [1] local
    ##  ifnb.SeuratData         * 3.1.0      2026-11-30 [1] local
    ##  panc8.SeuratData        * 3.0.2      2026-11-30 [1] local
    ##  patchwork               * 1.3.2      2025-08-25 [1] CRAN (R 4.6.2)
    ##  pbmc3k.SeuratData       * 3.1.4      2026-11-30 [1] local
    ##  pbmcMultiome.SeuratData * 0.1.4      2026-11-30 [1] local
    ##  pbmcref.SeuratData      * 1.0.0      2026-11-30 [1] local
    ##  pbmcsca.SeuratData      * 3.0.0      2026-11-30 [1] local
    ##  Seurat                  * 6.0.1      2026-11-30 [1] Github (satijalab/seurat@540e547)
    ##  SeuratData              * 0.2.2.9002 2026-11-30 [1] Github (satijalab/seurat-data@3e51f44)
    ##  SeuratObject            * 5.4.0      2026-04-11 [1] RSPM (R 4.6.0)
    ##  sp                      * 2.2-4      2026-10-11 [1] CRAN (R 4.6.2)
    ##  ssHippo.SeuratData      * 3.1.4      2026-11-30 [1] local
    ##  stxBrain.SeuratData     * 0.1.2      2026-11-30 [1] local
    ##  thp1.eccite.SeuratData  * 3.1.5      2026-11-30 [1] local
    ##
    ##  [1] /usr/local/lib/R/site-library
    ##  [2] /usr/local/lib/R/library
    ##  [3] /usr/local/lib/R/custom-lib
    ##  * ── Packages attached to the search path.
    ##
    ## ──────────────────────────────────────────────────────────────────────────────
