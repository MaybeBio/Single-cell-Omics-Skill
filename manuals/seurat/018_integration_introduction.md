# Introduction to scRNA-seq integration

> Source: https://satijalab.org/seurat/articles/integration_introduction.html

#### Compiled: December 01, 2026

Source: [vignettes/integration_introduction.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/integration_introduction.Rmd) `integration_introduction.Rmd`

## Introduction to scRNA-seq integration

Integration of single-cell sequencing datasets, for example across experimental batches, donors, or conditions, is often an important step in scRNA-seq workflows. Integrative analysis can help to match shared cell types and states across datasets, which can boost statistical power, and most importantly, facilitate accurate comparative analysis across datasets. In previous versions of Seurat we introduced methods for integrative analysis, including our ‘anchor-based’ integration workflow. Many labs have also published powerful and pioneering methods, including [Harmony](https://portals.broadinstitute.org/harmony/) and [scVI](https://docs.scvi-tools.org/en/stable/index.html), for integrative analysis. Please see our [Integrating scRNA-seq data with multiple tools](https://satijalab.org/seurat/articles/integration) vignette.

## Integration goals

The following tutorial is designed to give you an overview of the kinds of comparative analyses on complex cell types that are possible using the Seurat integration procedure. Here, we address a few key goals:

- Identify cell subpopulations that are present in both datasets
- Obtain cell type markers that are conserved in both control and stimulated cells
- Compare the datasets to find cell-type specific responses to stimulation

## Setup the Seurat objects

For convenience, we distribute this dataset through our [SeuratData](https://github.com/satijalab/seurat-data) package.

```r
library(Seurat)
library(SeuratData)
library(patchwork)
```

Install the required SeuratData datasets before starting the analysis.

```r
InstallData('ifnb')
```

The object contains data from human PBMC from two conditions, interferon-stimulated and control cells (stored in the `stim` column in the object metadata). We will aim to integrate the two conditions together, so that we can jointly identify cell subpopulations across datasets, and then explore how each group differs across conditions

In previous versions of Seurat, we would require the data to be represented as two different Seurat objects. In Seurat v5, we keep all the data in one object, but simply split it into multiple ‘layers’. To learn more about layers, check out our [Seurat object interaction vignette](https://satijalab.org/seurat/articles/bpcells_interaction_vignette#load-data-from-multiple-h5ad-files).

```r
# load dataset
ifnb <- LoadData('ifnb')
# split the RNA measurements into two layers
# one for control cells, one for stimulated cells

ifnb[["RNA"]] <- split(ifnb[["RNA"]], f = ifnb$stim)
ifnb
```

## Perform analysis without integration

We can first analyze the dataset without integration. The resulting clusters are defined both by cell type and stimulation condition, which creates challenges for downstream analysis.

```r
# run standard analysis workflow
ifnb <- NormalizeData(ifnb)
ifnb <- FindVariableFeatures(ifnb)
ifnb <- ScaleData(ifnb)
ifnb <- RunPCA(ifnb)
```

```r
ifnb <- FindNeighbors(ifnb, dims=1:30, reduction = 'pca')
ifnb <- FindClusters(ifnb, resolution = 2)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 13999
    ## Number of edges: 555146
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8153
    ## Number of communities: 26
    ## Elapsed time: 1 seconds

```r
ifnb <- RunUMAP(ifnb, dims = 1:30, reduction = 'pca', reduction.name = 'umap.unintegrated')
DimPlot(ifnb, reduction = 'umap.unintegrated', group.by=c('stim','seurat_clusters'))
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/unintegrated-umap-1.png)

## Perform integration

We now aim to integrate data from the two conditions, so that cells from the same cell type/subpopulation will cluster together.

We often refer to this procedure as integration/alignment. When aligning two genome sequences together, identification of shared/homologous regions can help to interpret differences between the sequences as well. Similarly for scRNA-seq integration, our goal is not to remove biological differences across conditions, but to learn shared cell types/states in an initial step - specifically because that will enable us to compare stimulated and control profiles for these individual cell types.

The Seurat v5 integration procedure aims to return a single dimensional reduction that captures the shared sources of variance across multiple layers, so that cells in a similar biological state will cluster. The method returns a dimensional reduction (i.e. `integrated.cca`) which can be used for visualization and unsupervised clustering analysis. For evaluating performance, we can use cell type labels that are pre-loaded in the `seurat_annotations` metadata column.

```r
ifnb <- IntegrateLayers(
  object = ifnb, method = CCAIntegration,
  orig.reduction = "pca", new.reduction = 'integrated.cca',
  verbose = FALSE)

# re-join layers after integration
ifnb[["RNA"]] <- JoinLayers(ifnb[["RNA"]])

ifnb <- FindNeighbors(ifnb, reduction = "integrated.cca", dims = 1:30)
ifnb <- FindClusters(ifnb, resolution = 1)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 13999
    ## Number of edges: 588786
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8446
    ## Number of communities: 18
    ## Elapsed time: 1 seconds

```r
ifnb <- RunUMAP(ifnb,dims = 1:30,reduction = 'integrated.cca')
```

```r
# Visualization
DimPlot(ifnb, reduction = 'umap', group.by=c('stim','seurat_annotations'))
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/plot-integration-1.png)

To visualize the two conditions side-by-side, we can use the `split.by` argument to show each condition colored by cluster.

```r
DimPlot(ifnb, reduction = "umap", split.by = "stim")
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/split-dim-1.png)

## Identify conserved cell type markers

To identify canonical cell type marker genes that are conserved across conditions, we provide the [`FindConservedMarkers()`](/seurat/reference/findconservedmarkers) function. This function performs differential gene expression testing for each dataset/group and combines the p-values using meta-analysis methods from the MetaDE R package. For example, we can calculate the genes that are conserved markers irrespective of stimulation condition in cluster 6 (NK cells).

```r
Idents(ifnb) <- "seurat_annotations"
nk.markers <- FindConservedMarkers(ifnb, ident.1 = "NK", grouping.var = "stim", verbose = FALSE)
head(nk.markers)
```

    ##       CTRL_p_val CTRL_avg_log2FC CTRL_pct.1 CTRL_pct.2 CTRL_p_val_adj
    ## GNLY           0        6.854586      0.943      0.046              0
    ## NKG7           0        5.358881      0.953      0.085              0
    ## GZMB           0        5.078135      0.839      0.044              0
    ## CLIC3          0        5.765314      0.601      0.024              0
    ## CTSW           0        5.307246      0.537      0.030              0
    ## KLRD1          0        5.261553      0.507      0.019              0
    ##       STIM_p_val STIM_avg_log2FC STIM_pct.1 STIM_pct.2 STIM_p_val_adj max_pval
    ## GNLY           0        6.435910      0.956      0.059              0        0
    ## NKG7           0        4.971397      0.950      0.081              0        0
    ## GZMB           0        5.151924      0.897      0.060              0        0
    ## CLIC3          0        5.505208      0.623      0.031              0        0
    ## CTSW           0        5.240729      0.592      0.035              0        0
    ## KLRD1          0        4.852457      0.555      0.027              0        0
    ##       minimump_p_val
    ## GNLY               0
    ## NKG7               0
    ## GZMB               0
    ## CLIC3              0
    ## CTSW               0
    ## KLRD1              0

You can perform these same analyses on the unsupervised clustering results (stored in `seurat_clusters`), and use these conserved markers to annotate cell types in your dataset.

The [`DotPlot()`](/seurat/reference/dotplot) function with the `split.by` parameter can be useful for viewing conserved cell type markers across conditions, showing both the expression level and the percentage of cells in a cluster expressing any given gene. Here we plot 2-3 strong marker genes for each of our 14 clusters.

```r
Idents(ifnb) <- factor(
 Idents(ifnb),
 levels = c("pDC", "Eryth","Mk", "DC", "CD14 Mono", "CD16 Mono", "B Activated", "B", "CD8 T", "NK", "T activated", "CD4 Naive T", "CD4 Memory T"))

markers.to.plot <- c("CD3D","CREM","HSPH1","SELL","GIMAP5","CACYBP","GNLY","NKG7","CCL5","CD8A","MS4A1","CD79A","MIR155HG","NME1","FCGR3A","VMO1","CCL2","S100A9","HLA-DQA1","GPR183","PPBP","GNG11","HBA2","HBB","TSPAN13","IL3RA","IGJ","PRSS57")
DotPlot(ifnb, features = markers.to.plot, cols = c('blue', 'red'), dot.scale = 8, split.by = "stim") + RotatedAxis()
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/splitdotplot-1.png)

## Identify differentially expressed genes across conditions

Now that we’ve aligned the stimulated and control cells, we can start to do comparative analyses and look at the differences induced by stimulation.

We can aggregate cells of a similar type and condition together to create “pseudobulk” profiles using the `AggregateExpression` command. As an initial exploratory analysis, we can compare pseudobulk profiles of two cell types (naive CD4 T cells, and CD14 monocytes), and compare their gene expression profiles before and after stimulation. We highlight genes that exhibit dramatic responses to interferon stimulation. As you can see, many of the same genes are upregulated in both of these cell types and likely represent a conserved interferon response pathway, though CD14 monocytes exhibit a stronger transcriptional response.

```r
library(ggplot2)
library(cowplot)
theme_set(theme_cowplot())

aggregate_ifnb <- AggregateExpression(ifnb,group.by = c("seurat_annotations","stim"),return.seurat = TRUE)
genes.to.label = c("ISG15", "LY6E", "IFI6", "ISG20", "MX1", "IFIT2", "IFIT1", "CXCL10", "CCL8")

p1 <- CellScatter(aggregate_ifnb, "CD14 Mono_CTRL","CD14 Mono_STIM",highlight = genes.to.label)
p2 <- LabelPoints(plot = p1, points = genes.to.label, repel = TRUE)

p3 <- CellScatter(aggregate_ifnb, "CD4 Naive T_CTRL","CD4 Naive T_STIM",highlight = genes.to.label)
p4 <- LabelPoints(plot = p3, points = genes.to.label, repel = TRUE)

p2 + p4
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/scatterplots-1.png)

We can now ask what genes change in different conditions for cells of the same type. First, we create a column in the meta.data slot to hold both the cell type and stimulation information and switch the current ident to that column. Then we use [`FindMarkers()`](/seurat/reference/findmarkers) to find the genes that are different between stimulated and control B cells. Notice that many of the top genes that show up here are the same as the ones we plotted earlier as core interferon response genes. Additionally, genes like CXCL10 which we saw were specific to monocyte and B cell interferon response show up as highly significant in this list as well.

Please note that p-values obtained from this analysis should be interpreted with caution, as these tests treat each cell as an independent replicate, and ignore inherent correlations between cells originating from the same sample. As discussed [here](https://pubmed.ncbi.nlm.nih.gov/33257685/), DE tests across multiple conditions should expressly utilize multiple samples/replicates, and can be performed after aggregating (‘pseudobulking’) cells from the same sample and subpopulation together. We do not perform this analysis here, as there is a single replicate in the data, but please see our [vignette comparing healthy and diabetic samples](https://satijalab.org/seurat/articles/ParseBio_sketch_integration) as an example for how to perform DE analysis across conditions.

```r
ifnb$celltype.stim <- paste(ifnb$seurat_annotations, ifnb$stim, sep = "_")
Idents(ifnb) <- "celltype.stim"
b.interferon.response <- FindMarkers(ifnb, ident.1 = "B_STIM", ident.2 = "B_CTRL", verbose = FALSE)
head(b.interferon.response, n = 15)
```

    ##                 p_val avg_log2FC pct.1 pct.2     p_val_adj
    ## ISG15   5.387780e-159  5.0588481 0.998 0.233 7.571447e-155
    ## IFIT3   1.945114e-154  6.1124940 0.965 0.052 2.733468e-150
    ## IFI6    2.503577e-152  5.4933132 0.965 0.076 3.518277e-148
    ## ISG20   6.492599e-150  3.0549593 1.000 0.668 9.124049e-146
    ## IFIT1   1.951022e-139  6.2320388 0.907 0.029 2.741772e-135
    ## MX1     6.897639e-123  3.9798482 0.905 0.115 9.693253e-119
    ## LY6E    2.825649e-120  3.7907800 0.898 0.150 3.970885e-116
    ## TNFSF10 4.007285e-112  6.5802175 0.786 0.020 5.631437e-108
    ## IFIT2   2.672552e-108  5.5525558 0.786 0.037 3.755738e-104
    ## B2M      5.296483e-98  0.6104044 1.000 1.000  7.443148e-94
    ## PLSCR1   4.634658e-96  3.8010721 0.793 0.113  6.513085e-92
    ## IRF7     2.411149e-94  3.1992949 0.835 0.187  3.388388e-90
    ## CXCL10   3.708508e-86  8.0906108 0.651 0.010  5.211566e-82
    ## UBE2L6   5.547472e-83  2.5167981 0.851 0.297  7.795863e-79
    ## PSMB9    1.716262e-77  1.7715351 0.937 0.568  2.411863e-73

Another useful way to visualize these changes in gene expression is with the `split.by` option to the [`FeaturePlot()`](/seurat/reference/featureplot) or [`VlnPlot()`](/seurat/reference/vlnplot) function. This will display FeaturePlots of the list of given genes, split by a grouping variable (stimulation condition here). Genes such as CD3D and GNLY are canonical cell type markers (for T cells and NK/CD8 T cells) that are virtually unaffected by interferon stimulation and display similar gene expression patterns in the control and stimulated group. IFI6 and ISG15, on the other hand, are core interferon response genes and are upregulated accordingly in all cell types. Finally, CD14 and CXCL10 are genes that show a cell type specific interferon response. CD14 expression decreases after stimulation in CD14 monocytes, which could lead to misclassification in a supervised analysis framework, underscoring the value of integrated analysis. CXCL10 shows a distinct upregulation in monocytes and B cells after interferon stimulation but not in other cell types.

```r
FeaturePlot(ifnb, features = c("CD3D", "GNLY", "IFI6"), split.by = "stim", max.cutoff = 3, cols = c("grey", "red"), reduction='umap')
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/feature-heatmaps-1.png)

```r
plots <- VlnPlot(ifnb, features = c("LYZ", "ISG15", "CXCL10"), split.by = "stim", group.by = "seurat_annotations", pt.size = 0, combine = FALSE)
wrap_plots(plots = plots, ncol = 1)
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/splitvln-1.png)

## Perform integration with SCTransform-normalized datasets

As an alternative to log-normalization, Seurat also includes support for preprocessing of scRNA-seq using the [sctransform workflow](https://satijalab.org/seurat/articles/sctransform_vignette). The `IntegrateLayers` function also supports SCTransform-normalized data, by setting the `normalization.method` parameter, as shown below.

```r
ifnb <- LoadData('ifnb')

# split datasets and process without integration
ifnb[["RNA"]] <- split(ifnb[["RNA"]], f=ifnb$stim)
ifnb <- SCTransform(ifnb)
ifnb <- RunPCA(ifnb)
ifnb <- RunUMAP(ifnb,dims = 1:30)
DimPlot(ifnb,reduction = 'umap',group.by = c("stim","seurat_annotations"))
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/sct-integration-1.png)

```r
# integrate datasets
ifnb <- IntegrateLayers(object = ifnb,
                           method = CCAIntegration,
                           normalization.method="SCT",
                           verbose = F)
ifnb <- FindNeighbors(ifnb,reduction = 'integrated.dr',dims = 1:30)
ifnb <- FindClusters(ifnb,resolution = 0.6)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 13999
    ## Number of edges: 545077
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.9075
    ## Number of communities: 19
    ## Elapsed time: 1 seconds

```r
ifnb <- RunUMAP(ifnb,dims = 1:30,reduction = 'integrated.dr')
DimPlot(ifnb,reduction = 'umap',group.by = c("stim","seurat_annotations"))
```

![](https://satijalab.org/seurat/articles/integration_introduction_files/figure-html/sct-integration-2.png)

```r
# perform differential expression
ifnb <- PrepSCTFindMarkers(ifnb)
ifnb$celltype.stim <- paste(ifnb$seurat_annotations, ifnb$stim, sep = "_")
Idents(ifnb) <- 'celltype.stim'
b.interferon.response <- FindMarkers(ifnb, ident.1 = "B_STIM", ident.2 = "B_CTRL", verbose = FALSE)
head(b.interferon.response, n = 15)
```

    ##                 p_val avg_log2FC pct.1 pct.2     p_val_adj
    ## ISG15   1.492226e-159  5.1598904 0.998 0.229 1.985556e-155
    ## IFIT3   4.131361e-154  6.2286235 0.961 0.052 5.497189e-150
    ## IFI6    2.479476e-153  5.6463400 0.965 0.076 3.299190e-149
    ## ISG20   9.385626e-152  3.1715979 1.000 0.666 1.248851e-147
    ## IFIT1   2.363477e-139  6.2629059 0.904 0.029 3.144843e-135
    ## MX1     2.111944e-124  4.1490465 0.900 0.115 2.810153e-120
    ## LY6E    2.930414e-122  3.9278136 0.898 0.150 3.899209e-118
    ## TNFSF10 1.104024e-112  6.8254288 0.785 0.020 1.469014e-108
    ## IFIT2   3.491368e-108  5.5668205 0.783 0.037 4.645615e-104
    ## B2M      3.323231e-98  0.6075636 1.000 1.000  4.421891e-94
    ## IRF7     1.114291e-96  3.3721350 0.834 0.187  1.482675e-92
    ## PLSCR1   3.364901e-96  4.0217697 0.783 0.111  4.477338e-92
    ## UBE2L6   1.155610e-85  2.6732717 0.849 0.295  1.537655e-81
    ## CXCL10   5.690116e-84  8.0934233 0.639 0.010  7.571268e-80
    ## PSMB9    2.304426e-81  1.8684260 0.937 0.568  3.066269e-77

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
    ##  cowplot                 * 1.2.0      2025-07-07 [1] CRAN (R 4.6.2)
    ##  future                  * 1.82.0     2026-11-02 [1] CRAN (R 4.6.2)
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
