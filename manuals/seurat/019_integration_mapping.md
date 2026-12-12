# Mapping and annotating query datasets

> Source: https://satijalab.org/seurat/articles/integration_mapping.html

#### Compiled: December 01, 2026

Source: [vignettes/integration_mapping.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/integration_mapping.Rmd) `integration_mapping.Rmd`

## Introduction to single-cell reference mapping

In this vignette, we first build an integrated reference and then demonstrate how to leverage this reference to annotate new query datasets. Generating an integrated reference follows the same workflow described in more detail in the integration introduction [vignette](/seurat/articles/integration_introduction). Once generated, this reference can be used to analyze additional query datasets through tasks like cell type label transfer and projecting query cells onto reference UMAPs. Notably, this does not require correction of the underlying raw query data and can therefore be an efficient strategy if a high quality reference is available.

## Dataset preprocessing

For the purposes of this example, we’ve chosen human pancreatic islet cell datasets produced across four technologies, CelSeq (GSE81076) CelSeq2 (GSE85241), Fluidigm C1 (GSE86469), and SMART-Seq2 (E-MTAB-5061). For convenience, we distribute this dataset through our [SeuratData](https://github.com/satijalab/seurat-data) package. The metadata contains the technology (`tech` column) and cell type annotations (`celltype` column) for each cell in the four datasets.

```r
library(Seurat)
library(SeuratData)
library(ggplot2)
```

Install the required SeuratData datasets before starting the analysis.

```r
InstallData('panc8')
```

As a demonstration, we will use a subset of technologies to construct a reference. We will then map the remaining datasets onto this reference. We start by selecting cells from two technologies, and performing an analysis without integration.

```r
panc8 <- LoadData('panc8')
table(panc8$tech)
```

    ##
    ##     celseq    celseq2 fluidigmc1     indrop  smartseq2
    ##       1004       2285        638       8569       2394

```r
# we will use data from 2 technologies for the reference
pancreas.ref <- subset(panc8, tech %in% c("celseq2", "smartseq2"))
pancreas.ref[["RNA"]] <- split(pancreas.ref[["RNA"]], f = pancreas.ref$tech)

# pre-process dataset (without integration)
pancreas.ref <- NormalizeData(pancreas.ref)
pancreas.ref <- FindVariableFeatures(pancreas.ref)
pancreas.ref <- ScaleData(pancreas.ref)
pancreas.ref <- RunPCA(pancreas.ref)
pancreas.ref <- FindNeighbors(pancreas.ref, dims=1:30)
pancreas.ref <- FindClusters(pancreas.ref)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 4679
    ## Number of edges: 174953
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.9180
    ## Number of communities: 19
    ## Elapsed time: 0 seconds

```r
pancreas.ref <- RunUMAP(pancreas.ref, dims = 1:30)
DimPlot(pancreas.ref,group.by = c("celltype","tech"))
```

![](https://satijalab.org/seurat/articles/integration_mapping_files/figure-html/preprocessing1-1.png)

Next, we integrate the datasets into a shared reference. Please see our [introduction to integration vignette](https://satijalab.org/seurat/articles/integration_introduction).

```r
pancreas.ref <- IntegrateLayers(
  object = pancreas.ref, method = CCAIntegration,
  orig.reduction = "pca", new.reduction = 'integrated.cca',
  verbose = FALSE)
pancreas.ref <- FindNeighbors(pancreas.ref,reduction='integrated.cca',dims=1:30)
pancreas.ref <- FindClusters(pancreas.ref)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 4679
    ## Number of edges: 190137
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.8672
    ## Number of communities: 16
    ## Elapsed time: 0 seconds

```r
pancreas.ref <- RunUMAP(pancreas.ref,reduction='integrated.cca',dims=1:30)
DimPlot(pancreas.ref,group.by = c("tech","celltype"))
```

![](https://satijalab.org/seurat/articles/integration_mapping_files/figure-html/preprocessing3-1.png)

## Cell type classification using an integrated reference

Seurat also supports the projection of reference data (or meta data) onto a query object. While many of the methods are conserved (both procedures begin by identifying anchors), there is an important distinction between data transfer and integration: in data transfer, Seurat does not correct or modify the query expression data. Seurat has an option (set by default) to project the PCA structure of a reference onto the query, instead of learning a joint structure with CCA. We generally suggest using this option when projecting data between scRNA-seq datasets.

After finding anchors, we use the [`TransferData()`](/seurat/reference/transferdata) function to classify the query cells based on reference data (a vector of reference cell type labels). [`TransferData()`](/seurat/reference/transferdata) returns a matrix with predicted IDs and prediction scores, which we can add to the query metadata.

```r
# select two technologies for the query datasets
pancreas.query <- subset(panc8, tech %in% c("fluidigmc1", "celseq"))
pancreas.query <- NormalizeData(pancreas.query)
pancreas.anchors <- FindTransferAnchors(reference = pancreas.ref, query = pancreas.query, dims = 1:30, reference.reduction="pca")
predictions <- TransferData(anchorset = pancreas.anchors, refdata = pancreas.ref$celltype, dims = 1:30)
pancreas.query <- AddMetaData(pancreas.query, metadata = predictions)
```

Because we have the original label annotations from our full integrated analysis, we can evaluate how well our predicted cell type annotations match the full reference. In this example, we find that there is a high agreement in cell type classification, with over 96% of cells being labeled correctly.

```r
pancreas.query$prediction.match <- pancreas.query$predicted.id == pancreas.query$celltype
table(pancreas.query$prediction.match)
```

    ##
    ## FALSE  TRUE
    ##    63  1579

To verify this further, we can examine some canonical cell type markers for specific pancreatic islet cell populations. Note that even though some of these cell types are only represented by one or two cells (e.g. epsilon cells), we are still able to classify them correctly.

```r
table(pancreas.query$predicted.id)
```

    ##
    ##             acinar activated_stellate              alpha               beta
    ##                262                 39                436                419
    ##              delta             ductal        endothelial              gamma
    ##                 73                330                 19                 41
    ##         macrophage               mast            schwann
    ##                 15                  2                  6

```r
VlnPlot(pancreas.query, c("REG1A", "PPY", "SST", "GHRL", "VWF", "SOX10"), group.by = "predicted.id")
```

![](https://satijalab.org/seurat/articles/integration_mapping_files/figure-html/vlnplots-1.png)

## Unimodal UMAP Projection

We also enable projection of a query onto the reference UMAP structure. This can be achieved by computing the reference UMAP model and then calling [`MapQuery()`](/seurat/reference/mapquery) instead of [`TransferData()`](/seurat/reference/transferdata).

```r
pancreas.ref <- RunUMAP(pancreas.ref, dims = 1:30, reduction = "integrated.cca", return.model = TRUE)
pancreas.query <- MapQuery(
  anchorset = pancreas.anchors,
  reference = pancreas.ref,
  query = pancreas.query,
  refdata = list(celltype = 'celltype'),
  reference.reduction = "pca",
  reduction.model = 'umap'
)
```

**What is `MapQuery` doing?**

[`MapQuery()`](/seurat/reference/mapquery) is a wrapper around three functions: [`TransferData()`](/seurat/reference/transferdata), [`IntegrateEmbeddings()`](/seurat/reference/integrateembeddings), and [`ProjectUMAP()`](/seurat/reference/projectumap). [`TransferData()`](/seurat/reference/transferdata) is used to transfer cell type labels and impute the ADT values; [`IntegrateEmbeddings()`](/seurat/reference/integrateembeddings) is used to integrate reference with query by correcting the query’s projected low-dimensional embeddings; and finally [`ProjectUMAP()`](/seurat/reference/projectumap) is used to project the query data onto the UMAP structure of the reference. The equivalent code for doing this with the intermediate functions is below:

```r
pancreas.query <- TransferData(
  anchorset = pancreas.anchors,
  reference = pancreas.ref,
  query = pancreas.query,
  refdata = list(celltype = "celltype")
)
pancreas.query <- IntegrateEmbeddings(
  anchorset = pancreas.anchors,
  reference = pancreas.ref,
  query = pancreas.query,
  new.reduction.name = "ref.pca"
)
pancreas.query <- ProjectUMAP(
  query = pancreas.query,
  query.reduction = "ref.pca",
  reference = pancreas.ref,
  reference.reduction = "pca",
  reduction.model = "umap"
)
```

We can now visualize the query cells alongside our reference.

```r
p1 <- DimPlot(pancreas.ref, reduction = "umap", group.by = "celltype", label = TRUE,
             label.size = 3 ,repel = TRUE) + NoLegend() + ggtitle("Reference annotations")
p2 <- DimPlot(pancreas.query, reduction = "ref.umap", group.by = "predicted.celltype", label = TRUE,
             label.size = 3 ,repel = TRUE) + NoLegend() + ggtitle("Query transferred labels")
p1 + p2
```

![](https://satijalab.org/seurat/articles/integration_mapping_files/figure-html/panc-refdimplots-1.png)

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
