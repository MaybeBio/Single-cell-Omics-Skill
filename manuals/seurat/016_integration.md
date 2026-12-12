# Integrative analysis in Seurat v5

> Source: https://satijalab.org/seurat/articles/integration.html

#### Compiled: December 01, 2026

Source: [vignettes/integration.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/integration.Rmd) `integration.Rmd`

```r
library(Seurat)
library(SeuratData)
library(SeuratWrappers)
library(Azimuth)
library(ggplot2)
library(patchwork)
```

## Introduction

Integration of single-cell sequencing datasets, for example across experimental batches, donors, or conditions, is often an important step in scRNA-seq workflows. Integrative analysis can help to match shared cell types and states across datasets, which can boost statistical power, and most importantly, facilitate accurate comparative analysis across datasets. In previous versions of Seurat we introduced methods for integrative analysis, including our ‘anchor-based’ integration workflow. Many labs have also published powerful and pioneering methods, including [Harmony](https://github.com/immunogenomics/harmony) and [scVI](https://yoseflab.github.io/software/scvi-tools/), for integrative analysis. We recognize that while the goal of matching shared cell types across datasets may be important for many problems, users may also be concerned about which method to use, or that integration could result in a loss of biological resolution. In Seurat v5, we introduce more flexible and streamlined infrastructure to run different integration algorithms with a single line of code. This makes it easier to explore the results of different integration methods, and to compare these results to a workflow that excludes integration steps. For this vignette, we use a [dataset of human PBMC profiled with seven different technologies](https://www.nature.com/articles/s41587-020-0465-8), profiled as part of a systematic comparative analysis (`pbmcsca`). The data is available as part of our [SeuratData](https://github.com/satijalab/seurat-data) package.

## Layers in the Seurat v5 object

Seurat v5 assays store data in layers. These layers can store raw, un-normalized counts (`layer='counts'`), normalized data (`layer='data'`), or z-scored/variance-stabilized data (`layer='scale.data'`). We can load in the data, remove low-quality cells, and obtain predicted cell annotations (which will be useful for assessing integration later), using our [Azimuth pipeline](https://satijalab.github.io/azimuth/articles/run_azimuth_tutorial.html).

Install the required SeuratData datasets before starting the analysis.

```r
InstallData("pbmcref")
InstallData("pbmcsca")
```

```r
# load in the pbmc systematic comparative analysis dataset
obj <- LoadData("pbmcsca")
obj  <- subset(obj, nFeature_RNA > 1000)
obj <- RunAzimuth(obj, reference = "pbmcref")
# currently, the object has two layers in the RNA assay: counts, and data
obj
```

    ## An object of class Seurat
    ## 33789 features across 10434 samples within 4 assays
    ## Active assay: RNA (33694 features, 0 variable features)
    ##  2 layers present: counts, data
    ##  3 other assays present: prediction.score.celltype.l1, prediction.score.celltype.l2, prediction.score.celltype.l3
    ##  2 dimensional reductions calculated: integrated_dr, ref.umap

The object contains data from nine different batches (stored in the `Method` column in the object metadata), representing seven different technologies. We will aim to integrate the different batches together. In previous versions of Seurat, we would require the data to be represented as nine different Seurat objects. When using Seurat v5 assays, we can instead keep all the data in one object, but simply split the layers. After splitting, there are now 18 layers (a `counts` and `data` layer for each batch). We can also run a standard scRNA-seq analysis (i.e. without integration). Note that since the data is split into layers, normalization and variable feature identification is performed for each batch independently (a consensus set of variable features is automatically identified).

```r
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$Method)
obj
```

    ## An object of class Seurat
    ## 33789 features across 10434 samples within 4 assays
    ## Active assay: RNA (33694 features, 0 variable features)
    ##  18 layers present: counts.Smart-seq2, counts.CEL-Seq2, counts.10x_Chromium_v2_A, counts.10x_Chromium_v2_B, counts.10x_Chromium_v3, counts.Drop-seq, counts.Seq-Well, counts.inDrops, counts.10x_Chromium_v2, data.Smart-seq2, data.CEL-Seq2, data.10x_Chromium_v2_A, data.10x_Chromium_v2_B, data.10x_Chromium_v3, data.Drop-seq, data.Seq-Well, data.inDrops, data.10x_Chromium_v2
    ##  3 other assays present: prediction.score.celltype.l1, prediction.score.celltype.l2, prediction.score.celltype.l3
    ##  2 dimensional reductions calculated: integrated_dr, ref.umap

```r
obj <- NormalizeData(obj)
obj <- FindVariableFeatures(obj)
obj <- ScaleData(obj)
obj <- RunPCA(obj)
```

We can now visualize the results of a standard analysis without integration. Note that cells are grouping both by cell type and by underlying method. While a UMAP analysis is just a visualization of this, clustering this dataset would return predominantly batch-specific clusters. Especially if previous cell-type annotations were not available, this would make downstream analysis extremely challenging.

```r
obj <- FindNeighbors(obj, dims=1:30, reduction = 'pca')
obj <- FindClusters(obj, resolution = 2, cluster.name = "unintegrated_clusters")
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 10434
    ## Number of edges: 412660
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8981
    ## Number of communities: 48
    ## Elapsed time: 0 seconds

```r
obj <- RunUMAP(obj, dims = 1:30, reduction = 'pca', reduction.name = 'umap.unintegrated')
# visualize by batch and cell type annotation
# cell type annotations were previously added by Azimuth
DimPlot(obj, reduction = 'umap.unintegrated', group.by=c('Method','predicted.celltype.l2'))
```

![](https://satijalab.org/seurat/articles/integration_files/figure-html/unintegrated-umap-1.png)

## Perform streamlined (one-line) integrative analysis

Seurat v5 enables streamlined integrative analysis using the `IntegrateLayers` function. The method currently supports five integration methods. Each of these methods performs integration in low-dimensional space, and returns a dimensional reduction (i.e. `integrated.rpca`) that aims to co-embed shared cell types across batches:

- Anchor-based CCA integration (`method=CCAIntegration`)
- Anchor-based RPCA integration (`method=RPCAIntegration`)
- Harmony (`method=HarmonyIntegration`)
- FastMNN (`method= FastMNNIntegration`)
- scVI (`method=scVIIntegration`)

Note that our anchor-based RPCA integration represents a faster and more conservative (less correction) method for integration. For interested users, we discuss this method in more detail in our [previous RPCA vignette](/seurat/articles/integration#perform-streamlined-one-line-integrative-analysis).

You can find more detail on each method, and any installation prerequisites, in Seurat’s documentation (for example, [?scVIIntegration](https://rdrr.io/pkg/SeuratWrappers/man/scVIIntegration.html)). For example, scVI integration requires `reticulate` which can be installed from CRAN (`install.packages("reticulate")`) as well as `scvi-tools` and its dependencies installed in a conda environment. Please see scVI installation instructions [here](https://docs.scvi-tools.org/en/stable/installation.html).

Each of the following lines perform a new integration using a single line of code:

```r
obj <- IntegrateLayers(
  object = obj, method = CCAIntegration,
  orig.reduction = "pca", new.reduction = 'integrated.cca',
  verbose = FALSE)
```

```r
obj <- IntegrateLayers(
  object = obj, method = RPCAIntegration,
  orig.reduction = "pca", new.reduction = 'integrated.rpca',
  verbose = FALSE)
```

```r
obj <- IntegrateLayers(
  object = obj, method = HarmonyIntegration,
  orig.reduction = "pca", new.reduction = 'harmony',
  verbose = FALSE)
```

```r
obj <- IntegrateLayers(
  object = obj, method = FastMNNIntegration,
  new.reduction = 'integrated.mnn',
  verbose = FALSE)
```

```r
obj <- IntegrateLayers(
  object = obj, method = scVIIntegration,
  new.reduction = 'integrated.scvi',
  conda_env = '../miniconda3/envs/scvi-env', verbose = FALSE)
```

For any of the methods, we can now visualize and cluster the datasets. We show this for CCA integration and scVI, but you can do this for any method:

```r
obj <- FindNeighbors(obj, reduction = 'integrated.cca', dims = 1:30)
obj <- FindClusters(obj,resolution = 2, cluster.name = 'cca_clusters')
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 10434
    ## Number of edges: 617002
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8047
    ## Number of communities: 26
    ## Elapsed time: 1 seconds

```r
obj <- RunUMAP(obj, reduction = "integrated.cca", dims = 1:30, reduction.name = 'umap.cca')
p1 <- DimPlot(
  obj, reduction = "umap.cca",
  group.by = c("Method", "predicted.celltype.l2", "cca_clusters"),
  combine = FALSE, label.size = 2)

obj <- FindNeighbors(obj, reduction = 'integrated.scvi', dims = 1:30)
obj <- FindClusters(obj,resolution = 2, cluster.name = 'scvi_clusters')
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 10434
    ## Number of edges: 354664
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.7942
    ## Number of communities: 22
    ## Elapsed time: 0 seconds

```r
obj <- RunUMAP(obj, reduction = "integrated.scvi", dims = 1:30, reduction.name = 'umap.scvi')
p2 <- DimPlot(
  obj, reduction = "umap.scvi",
  group.by = c("Method", "predicted.celltype.l2", "scvi_clusters"),
  combine = FALSE, label.size = 2)

wrap_plots(c(p1, p2), ncol = 2, byrow = F)
```

![](https://satijalab.org/seurat/articles/integration_files/figure-html/integratedprojections-1.png)

We hope that by simplifying the process of performing integrative analysis, users can more carefully evaluate the biological information retained in the integrated dataset. For example, users can compare the expression of biological markers based on different clustering solutions, or visualize one method’s clustering solution on different UMAP visualizations.

```r
p1 <- VlnPlot(
  obj, features = "rna_CD8A", group.by = 'unintegrated_clusters'
) + NoLegend() + ggtitle("CD8A - Unintegrated Clusters")
p2 <- VlnPlot(
  obj, "rna_CD8A", group.by = 'cca_clusters'
) + NoLegend() + ggtitle("CD8A - CCA Clusters")
p3 <- VlnPlot(
  obj, "rna_CD8A", group.by = 'scvi_clusters'
) + NoLegend() + ggtitle("CD8A - scVI Clusters")
p1 | p2 | p3
```

![](https://satijalab.org/seurat/articles/integration_files/figure-html/vlnplots-1.png)

```r
obj <- RunUMAP(obj, reduction = "integrated.rpca", dims = 1:30, reduction.name = 'umap.rpca')
p4 <- DimPlot(obj, reduction="umap.unintegrated", group.by=c("cca_clusters"))
p5 <- DimPlot(obj, reduction="umap.rpca", group.by=c("cca_clusters"))
p6 <- DimPlot(obj, reduction="umap.scvi", group.by=c("cca_clusters"))
p4 | p5 | p6
```

![](https://satijalab.org/seurat/articles/integration_files/figure-html/umaps-1.png)

Once integrative analysis is complete, you can rejoin the layers - which collapses the individual datasets together and recreates the original `counts` and `data` layers. You will need to do this before performing any differential expression analysis. However, you can always resplit the layers in case you would like to reperform integrative analysis.

```r
obj <- JoinLayers(obj)
obj
```

    ## An object of class Seurat
    ## 35789 features across 10434 samples within 5 assays
    ## Active assay: RNA (33694 features, 2000 variable features)
    ##  3 layers present: data, counts, scale.data
    ##  4 other assays present: prediction.score.celltype.l1, prediction.score.celltype.l2, prediction.score.celltype.l3, mnn.reconstructed
    ##  12 dimensional reductions calculated: integrated_dr, ref.umap, pca, umap.unintegrated, integrated.cca, integrated.rpca, harmony, integrated.mnn, integrated.scvi, umap.cca, umap.scvi, umap.rpca

Lastly, users can also perform integration using sctransform-normalized data (see our [SCTransform vignette](https://satijalab.org/seurat/articles/sctransform_vignette) for more information), by first running SCTransform normalization, and then setting the `normalization.method` argument in `IntegrateLayers`.

```r
obj <- SCTransform(obj)
obj <- RunPCA(obj, npcs = 30, verbose = F)
obj <- IntegrateLayers(object = obj,
                           method = RPCAIntegration,
                           normalization.method="SCT",
                           verbose = F)
obj <- FindNeighbors(obj, dims = 1:30,reduction = 'integrated.dr')
obj <- FindClusters(obj, resolution = 2)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 10434
    ## Number of edges: 444764
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8354
    ## Number of communities: 29
    ## Elapsed time: 1 seconds

```r
obj <- RunUMAP(obj, dims = 1:30,reduction = 'integrated.dr')
```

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
    ##  Azimuth                 * 0.5.1      2026-11-30 [1] Github (satijalab/azimuth@ad59296)
    ##  bmcite.SeuratData       * 0.3.0      2026-11-30 [1] local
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
    ##  SeuratWrappers          * 0.4.0      2026-11-30 [1] Github (satijalab/seurat-wrappers@8728711)
    ##  shinyBS                 * 0.65.0     2026-03-18 [1] RSPM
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
