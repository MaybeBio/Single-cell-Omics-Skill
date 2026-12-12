# Analysis, visualization, and integration of Visium HD spatial datasets with Seurat

> Source: https://satijalab.org/seurat/articles/visiumhd_analysis_vignette.html

#### Compiled: December 01, 2026

Source: [vignettes/visiumhd_analysis_vignette.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/visiumhd_analysis_vignette.Rmd) `visiumhd_analysis_vignette.Rmd`

## Visium HD support in Seurat

We have [previously released support](https://satijalab.org/seurat/articles/spatial_vignette) in Seurat for sequencing-based spatial transcriptomic (ST) technologies, including 10x Visium and SLIDE-seq. With Seurat v5.1+, we introduce support for analyzing data generated with Visium HD technology, which performs profiling at substantially higher spatial resolution than previous versions.

We note that Visium HD data is generated from spatially patterned oligonucleotides labeled in $2\mu m \times 2\mu m$ bins. However, since the data from this resolution is sparse, adjacent bins are pooled together to create $8\mu m$ and $16\mu m$ resolutions. 10x recommends the use of $8\mu m$ binned data for analysis, but Seurat supports the simultaneous loading of multiple binnings, and will store them in a single object as different assays.

In this vignette, we provide an overview of some of the spatial workflows that Seurat supports for analyzing Visium HD data, in particular:

- Unsupervised clustering
- Identification of spatial tissue domains
- Subsetting spatial regions
- Integration with scRNA-seq data
- Comparing the spatial localization of different cell types

We strongly encourage users to explore how different parameter settings affect their results, to analyze data iteratively (and in collaboration with biological experts), and to orthogonally validate unexpected or surprising biological findings.

In this vignette, we focus our analysis on a Visium HD dataset from the mouse brain, but also run the clustering workflow on a Visium HD dataset from the mouse small intestine. Links to access and download these data from the 10x repository are available in their respective sections.

------------------------------------------------------------------------

First, we load Seurat and the other packages necessary for this vignette. Core functionality in support of Visium HD data was initially introduced in Seurat v5.1.0.

```r
# packages required for Visium HD
install.packages("hdf5r")
install.packages("arrow")
```

```r
library(Seurat)
library(ggplot2)
library(patchwork)
library(dplyr)
```

### Load Visium HD data

The Visium HD mouse brain dataset is available for download [here](https://www.10xgenomics.com/datasets/visium-hd-cytassist-gene-expression-libraries-of-mouse-brain-he).

Seurat can load and store multiple binnings/resolutions in different assays–the `bin.size` parameter specifies which resolutions to load, with $8\mu m$ and $16\mu m$ bins loaded by default. For analysis, users can switch between resolutions by [changing the default assay](https://satijalab.org/seurat/articles/multimodal_vignette).

```r
localdir <- "/brahms/shared/vignette-data/visium_hd_mouse_brain"
object <- Load10X_Spatial(data.dir = localdir, bin.size = c(8, 16))
```

```r
# Setting the default assay changes analysis target between 8um and 16um binning
Assays(object)
```

    ## [1] "Spatial.008um" "Spatial.016um"

```r
DefaultAssay(object) <- "Spatial.008um"
```

```r
vln.plot <- VlnPlot(object, features = 'nCount_Spatial.008um', pt.size = 0) +
              theme(axis.text = element_text(size = 4)) + NoLegend()

count.plot <- SpatialFeaturePlot(object, features = 'nCount_Spatial.008um') +
                theme(legend.position = "right")

# Note that many spots have very few counts, in-part due to low cellular density in certain tissue regions
vln.plot | count.plot
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/qc-1.png)

### Normalize datasets

In this vignette, we use standard log-normalization for spatial data. We note that the best normalization methods for spatial data are still being developed and evaluated, and encourage users to read manuscripts from the [Phipson/Davis](https://doi.org/10.1186/s13059-024-03241-7) and [Fan](https://doi.org/10.1186/s13059-024-03303-w) labs to learn more about potential caveats for spatial normalization.

```r
# Normalize both 8um and 16um bins
DefaultAssay(object) <- "Spatial.008um"
object <- NormalizeData(object)

DefaultAssay(object) <- "Spatial.016um"
object <- NormalizeData(object)
```

### Visualize gene expression

In this section, we visualize the expression of selected genes in the Visium HD dataset. This allows us to observe spatial patterns of gene expression and correlate them with histological features. We encourage users to explore the different parameters available for adjustment–including `pt.size.factor`, `shape`, and `stroke`, among others–through [function documentation](https://satijalab.org/seurat/reference/spatialplot).

```r
# Switch spatial resolution to 16um from 8um
DefaultAssay(object) <- "Spatial.016um"
p1 <- SpatialFeaturePlot(object, features = "Rorb") + ggtitle("Rorb expression (16um)")

# Switch back to 8um
DefaultAssay(object) <- "Spatial.008um"
p2 <- SpatialFeaturePlot(object, features = "Hpca") + ggtitle("Hpca expression (8um)")

p1 | p2
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/feature-plots-1.png)

### Unsupervised clustering

While the standard scRNA-seq clustering workflow can also be applied to spatial datasets, we have observed that when working with Visium HD datasets, the [Seurat v5 sketch clustering workflow](sketch_analysis) exhibits improved performance, especially for identifying rare and spatially restricted groups.

As described in [Hao et al, 2023](https://doi.org/10.1038/s41587-023-01767-y) and [Hie et al, 2019](https://doi.org/10.1016/j.cels.2019.05.003), sketch-based analyses aim to ‘subsample’ large datasets in a way that preserves rare populations. Here, we sketch the Visium HD dataset, perform clustering on the subsampled cells, and then project the cluster labels back to the full dataset.

Details of the sketching procedure and workflow are described in [Hao et al, 2023](https://doi.org/10.1038/s41587-023-01767-y) and the [Seurat v5 sketch-based analysis vignette](https://satijalab.org/seurat/articles/sketch_analysis). Since the full Visium HD dataset fits in memory, we do not use any of the on-disk capabilities of Seurat v5 in this vignette.

```r
# Note that data is already normalized
DefaultAssay(object) <- "Spatial.008um"
object <- FindVariableFeatures(object)
object <- ScaleData(object)

# We select 50,000 cells and create a new 'sketch' assay
object <- SketchData(object = object,
                     ncells = 50000,
                     method = "LeverageScore",
                     sketched.assay = "sketch")
```

```r
# Switch analysis to sketched cells
DefaultAssay(object) <- "sketch"

# Perform the clustering workflow
object <- FindVariableFeatures(object)
object <- ScaleData(object)
object <- RunPCA(object, assay = "sketch", reduction.name = "pca.sketch")
object <- FindNeighbors(object, assay = "sketch", reduction = "pca.sketch", dims = 1:50)
object <- FindClusters(object, cluster.name = "seurat_cluster.sketched", resolution = 3)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 50000
    ## Number of edges: 2114351
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.7855
    ## Number of communities: 61
    ## Elapsed time: 19 seconds

```r
object <- RunUMAP(object, reduction = "pca.sketch", reduction.name = "umap.sketch", return.model = T, dims = 1:50)
```

Now we can project the cluster labels and dimensional reductions (PCA and UMAP), which we learned from the 50,000 sketched cells, to the entire dataset using the `ProjectData` function.

In the resulting object, for all cells:

- Cluster labels are stored in `object$seurat_cluster.projected`
- Projected PCA embeddings are stored in `object[["pca.008um"]]`
- Projected UMAP embeddings are stored in `object[["umap.sketch"]]`

```r
object <- ProjectData(
  object = object,
  assay = "Spatial.008um",
  full.reduction = "full.pca.sketch",
  sketched.assay = "sketch",
  sketched.reduction = "pca.sketch",
  umap.model = "umap.sketch",
  dims = 1:50,
  refdata = list(seurat_cluster.projected = "seurat_cluster.sketched")
)
```

We can visualize the clustering results for the sketched cells, as well as the projected clustering results for the full dataset:

```r
DefaultAssay(object) <- "sketch"
Idents(object) <- "seurat_cluster.sketched"
p1 <- DimPlot(object, reduction = "umap.sketch", label=F) + ggtitle("Sketched clustering (50,000 cells)") + theme(legend.position = "bottom")

# switch to full dataset
DefaultAssay(object) <- "Spatial.008um"
Idents(object) <- "seurat_cluster.projected"
p2 <- DimPlot(object, reduction = "full.umap.sketch", label=F) + ggtitle("Projected clustering (full dataset)") + theme(legend.position = "bottom")

p1 | p2
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/project-plots-1.png)

Of course, we can now also visualize the unsupervised clusters based on their spatial location. Note that running `SpatialDimPlot(object, interactive = TRUE)`, also enables interactive visualization and exploration.

```r
SpatialDimPlot(object, label = T, repel = T, label.size = 4)
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/dim-plot-1.png)

When there are many different clusters (some of which are spatially restricted and others are mixed), plotting the spatial location of all clusters can be challenging to interpret. We find it helpful to plot the spatial location of different clusters individually. For example, we highlight the spatial localization of a few clusters below, which happen to correspond to different cortical layers:

```r
Idents(object) <- "seurat_cluster.projected"
cells <- CellsByIdentities(object, idents=c(0,4,30,34,35))
p <- SpatialDimPlot(object, cells.highlight = cells[setdiff(names(cells), "NA")],
                    cols.highlight = c("#FFFF00","grey50"), facet.highlight = T, combine=T) + NoLegend()
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/cluster-plot-1.png)

We can also find and visualize the top gene expression markers for each cluster:

```r
# Create downsampled object to make visualization either
DefaultAssay(object) <- "Spatial.008um"
Idents(object) <- "seurat_cluster.projected"
object_subset <- subset(object, cells = Cells(object[['Spatial.008um']]), downsample=1000)

# Order clusters by similarity
DefaultAssay(object_subset) <- "Spatial.008um"
Idents(object_subset) <- "seurat_cluster.projected"
object_subset <- BuildClusterTree(object_subset, assay = "Spatial.008um", reduction = "full.pca.sketch", reorder = T)

markers <- FindAllMarkers(object_subset, assay = 'Spatial.008um', only.pos = TRUE)
markers %>%
  group_by(cluster) %>%
  dplyr::filter(avg_log2FC > 1) %>%
  slice_head(n = 5) %>%
  ungroup() -> top5

object_subset <- ScaleData(object_subset, assay = "Spatial.008um", features = top5$gene)
p <- DoHeatmap(object_subset, assay = "Spatial.008um", features = top5$gene, size = 2.5) + theme(axis.text = element_text(size = 5.5)) + NoLegend()
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/heatmap-1.png)

### Identifying spatially-defined tissue domains

While the previous analyses consider each bin independently, spatial data enables cells to be defined not just by their neighborhood, but also by their broader spatial context.

In [Singhal et al.](https://www.nature.com/articles/s41588-024-01664-3), the authors introduce BANKSY, Building Aggregates with a Neighborhood Kernel and Spatial Yardstick (BANKSY). BANKSY performs multiple tasks, but we find it particularly valuable for identifying and segmenting tissue domains. When performing clustering, BANKSY augments a spot’s expression pattern with both the mean and the gradient of gene expression levels in a spot’s broader neighborhood.

We thank the authors for enabling BANKSY to be compatible with Seurat via the [SeuratWrappers](https://github.com/satijalab/seurat-wrappers) framework, which requires separate installation of the BANKSY package:

Install this package before starting the analysis.

```r
remotes::install_github("prabhakarlab/Banksy@devel")
```

```r
library(SeuratWrappers)
library(Banksy)
```

Before running BANKSY, there are two important model parameters that users should consider:

- `k_geom` : Local neighborhood size. Larger values will yield larger domains
- `lambda` : Influence of the neighborhood. Larger values yield more spatially coherent domains

The `RunBanksy` function creates a new `BANKSY` assay, which can be used for dimensional reduction and clustering:

```r
object <- RunBanksy(object, lambda = 0.8, verbose=TRUE,
                    assay = 'Spatial.008um', slot = 'data', features = 'variable',
                    k_geom = 50)
```

```r
DefaultAssay(object) <- "BANKSY"
object <- RunPCA(object, assay = 'BANKSY', reduction.name = "pca.banksy", features = rownames(object), npcs = 30)
object <- FindNeighbors(object, reduction = "pca.banksy", dims = 1:30)
object <- FindClusters(object, cluster.name = "banksy_cluster", resolution = 0.5)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 393543
    ## Number of edges: 9954907
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.9473
    ## Number of communities: 31
    ## Elapsed time: 128 seconds

```r
Idents(object) <- "banksy_cluster"
p <- SpatialDimPlot(object, images = "slice1.008um", group.by = "banksy_cluster", label = T, repel = T, label.size = 4)
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/banksy-plot-1.png)

As with unsupervised clustering, we can highlight the spatial location of each tissue domain individually:

```r
banksy_cells <- CellsByIdentities(object)
p <- SpatialDimPlot(object, cells.highlight = banksy_cells[setdiff(names(banksy_cells), "NA")], cols.highlight = c("#FFFF00","grey50"),facet.highlight = T, combine=T) + NoLegend()
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/banksy-cluster-plot-1.png)

### Subset out anatomical regions

Users may wish to segment or subset out a restricted region for further downstream analysis. For example, here we create a coordinate-defined segmentation mask marking cortical and hippocampal regions from the entire dataset using the `CreateSegmentation` function, and then identify cells that fall into this region with the `Overlay` function.

The list of coordinates is available for download [here](https://www.dropbox.com/scl/fi/qbs3j1alq33f0qz892ub3/cortex-hippocampus_coordinates.csv?rlkey=lsxglb15jhjdrircy9lb6n0rd&amp;dl=0), and users can identify these boundaries when exploring their own datasets using the `interactive=TRUE` argument to `SpatialDimPlot`.

```r
cortex.coordinates <- as.data.frame(read.csv('/brahms/lis/visium_hd/final_mouse/cortex-hippocampus_coordinates.csv'))
cortex <- CreateSegmentation(cortex.coordinates)

object[["cortex"]] <- Overlay(object[["slice1.008um"]], cortex)
cortex <- subset(object, cells=Cells(object[['cortex']]))
```

### Integration with scRNA-seq data (deconvolution)

Seurat v5 also includes support for [Robust Cell Type Decomposition](https://www.nature.com/articles/s41587-021-00830-w), a computational approach to deconvolve spot-level data from spatial datasets, when provided with an scRNA-seq reference. RCTD has been shown to accurately annotate spatial data from a variety of technologies, including SLIDE-seq, Visium, and the 10x Xenium in-situ spatial platform. We observe good performance with Visium HD as well.

To run RCTD, we first install the `spacexr` package from GitHub which implements RCTD. When running RCTD, we follow the instructions from the [RCTD vignette](https://raw.githack.com/dmcable/spacexr/master/vignettes/spatial-transcriptomics.html).

Install this package before starting the analysis.

```r
devtools::install_github("dmcable/spacexr", build_vignettes = FALSE)
```

```r
library(spacexr)
```

RCTD takes an scRNA-seq dataset as a reference, and a spatial dataset as a query. For a reference, we use a mouse scRNA-seq dataset from the Allen Brain Atlas, available for download [here](https://www.dropbox.com/scl/fi/r1mixf4eof2cot891n215/allen_scRNAseq_ref.Rds?rlkey=ynr6s6wu1efqsjsu3h40vitt7&amp;dl=0). The reference scRNA-seq dataset has been reduced to 200,000 cells (and rare cell types \<25 cells have been removed).

We use the cortex Visium HD object as the spatial query. For computational efficiency, we sketch the spatial query dataset, apply RCTD to deconvolute the ‘sketched’ cortical cells and annotate them, and then project these annotations to the full cortical dataset.

```r
#sketch the cortical subset of the Visium HD dataset
DefaultAssay(cortex) <- "Spatial.008um"
cortex <- FindVariableFeatures(cortex)
cortex <- SketchData(
  object = cortex,
  ncells = 50000,
  method = "LeverageScore",
  sketched.assay = "sketch"
)

DefaultAssay(cortex) <- "sketch"
cortex <- ScaleData(cortex)
cortex <- RunPCA(cortex, assay="sketch", reduction.name = "pca.cortex.sketch", verbose = T)
cortex <- FindNeighbors(cortex, reduction = "pca.cortex.sketch", dims = 1:50)
cortex <- RunUMAP(cortex, reduction = "pca.cortex.sketch", reduction.name = "umap.cortex.sketch", return.model = T, dims = 1:50, verbose = T)
```

```r
# load in the reference scRNA-seq dataset
ref <- readRDS("/brahms/satijar/allen_scRNAseq_ref.Rds")
```

```r
Idents(ref) <- "subclass_label"
counts <- ref[["RNA"]]$counts
cluster <- as.factor(ref$subclass_label)
nUMI <- ref$nCount_RNA
levels(cluster) <- gsub("/", "-", levels(cluster))
cluster <- droplevels(cluster)

# create the RCTD reference object
reference <- Reference(counts, cluster, nUMI)

counts_hd <- cortex[["sketch"]]$counts
cortex_cells_hd <- colnames(cortex[["sketch"]])
coords <- GetTissueCoordinates(cortex)[cortex_cells_hd,1:2]

# create the RCTD query object
query <- SpatialRNA(coords, counts_hd, colSums(counts_hd))
```

```r
# run RCTD
RCTD <- create.RCTD(query, reference, max_cores = 28)
RCTD <- run.RCTD(RCTD, doublet_mode = "doublet")
# add results back to Seurat object
cortex <- AddMetaData(cortex, metadata = RCTD@results$results_df)
```

```r
# project RCTD labels from sketched cortical cells to all cortical cells
cortex$first_type <- as.character(cortex$first_type)
cortex$first_type[is.na(cortex$first_type)] <- 'Unknown'
cortex <- ProjectData(
  object = cortex,
  assay = "Spatial.008um",
  full.reduction = "pca.cortex",
  sketched.assay = "sketch",
  sketched.reduction = "pca.cortex.sketch",
  umap.model = "umap.cortex.sketch",
  dims = 1:50,
  refdata = list(full_first_type = "first_type")
)
```

```r
DefaultAssay(object) <- "Spatial.008um"

# we only ran RCTD on the cortical cells
# set labels to all other cells as "Unknown"
object[[]][, "full_first_type"] <- "Unknown"
object$full_first_type[Cells(cortex)] <- cortex$full_first_type[Cells(cortex)]
Idents(object) <- 'full_first_type'

# now we can spatially map the location of any scRNA-seq cell type
# start with Layered (starts with L), excitatory neurons in the cortex
cells <- CellsByIdentities(object)
excitatory_names <- sort(grep("^L.* CTX",names(cells),value = TRUE))
p <- SpatialDimPlot(object, cells.highlight = cells[excitatory_names], cols.highlight = c("#FFFF00","grey50"), facet.highlight = T, combine=T, ncol=4)
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/rctd-results-1.png)

We can now look for associations between the scRNA-seq labels of individual bins, and their tissue domain identity (as assigned by BANKSY). By asking which domains the excitatory neuron cells fall in, we can rename the BANKSY clusters as neuronal layers:

```r
plot_cell_types <- function(data, label) {
  p <- ggplot(data, aes(x = get(label), y = n, fill = full_first_type)) +
    geom_bar(stat = "identity", position = "stack") +
    geom_text(aes(label = ifelse(n >= min_count_to_show_label, full_first_type, "")), position = position_stack(vjust = 0.5), size = 2) +
    xlab(label) +
    ylab("# of Spots") +
    ggtitle(paste0("Distribution of Cell Types across ", label)) +
    theme_minimal()
}

cell_type_banksy_counts <- object[[]] %>%
  dplyr::filter(full_first_type %in% excitatory_names) %>%
  dplyr::count(full_first_type, banksy_cluster)

min_count_to_show_label <- 20

p <- plot_cell_types(cell_type_banksy_counts, "banksy_cluster")
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/celltype-plot-1.png)

Based on this plot, we can now assign cells (even if they are not excitatory neurons) to individual neuronal layers.

```r
Idents(object) <- 'banksy_cluster'
object$layer_id <- 'Unknown'
object$layer_id[WhichCells(object,idents = c(5))] <- "Layer 2/3"
object$layer_id[WhichCells(object,idents = c(11))] <- "Layer 4"
object$layer_id[WhichCells(object,idents = c(6))] <- "Layer 5"
object$layer_id[WhichCells(object,idents = c(2))] <- "Layer 6"
```

Finally, we can visualize the spatial distribution of other cell types, and ask which cortical layers they fall in. For example, in contrast to excitatory neurons, inhibitory (GABAergic) interneurons in the cortex are not spatially restricted to individual layers - but they do show biases.

In our [previous analysis of STARmap data](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6687398/), and [consistent with previous work](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6456269/), we found that SST and PV interneuron classes tend to be restricted to layers 4-6, while VIP and Lamp5 interneurons tend to be located in layers 2/3. These results were based on an in-situ imaging technology which captures single-cell profiles - and here we ask whether we can find the same result in Visium HD spot-based data.

```r
# set ID to RCTD label
Idents(object) <- 'full_first_type'

# Visualize distribution of 4 interneuron subtypes
inhibitory_names <- c("Sst","Pvalb","Vip","Lamp5")
cell_ids <- CellsByIdentities(object, idents = inhibitory_names)
p <- SpatialDimPlot(object, cells.highlight = cell_ids, cols.highlight = c("#FFFF00","grey50"), facet.highlight = T, combine=T, ncol=4)
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/layer-dim-plot-1.png)

```r
# create barplot to show proportions of cell types of interest
layer_table <- table(object$full_first_type, object$layer_id)[inhibitory_names,1:4]

neuron_props <- reshape2::melt(prop.table(layer_table), margin = 1)
ggplot(neuron_props, aes(x = Var1, y = value, fill = Var2)) +
  geom_bar(stat = "identity", position = "fill") +
  labs(x = "Cell type", y = "Proportion", fill = "Layer") +
  theme_classic()
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/prop-plot-1.png)

We recapitulate the same findings, previously identified in in-situ imaging data, in the Visium HD dataset. This highlights that the 8um binning of Visium HD, even though it does not represent true single cell resolution, is capable of accurately localizing scRNA-seq-defined cell types, although we strongly encourage users to orthogonally validate unexpected or surprising biological findings.

### Unsupervised clustering: mouse intestine

We briefly demonstrate our sketch-clustering workflow on a second Visium HD dataset, from the Mouse Small Intestine (FFPE), available for download [here](https://www.10xgenomics.com/datasets/visium-hd-cytassist-gene-expression-libraries-of-mouse-intestine). We identify clusters, visualize their spatial locations, and report their top gene expression markers:

```r
localdir <- "/brahms/lis/visium_hd/Visium_HD_Public_Data/HD_public_data/Visium_HD_Mouse_Small_Intestine/outs"
object <- Load10X_Spatial(data.dir = localdir, bin.size = 8)
```

```r
DefaultAssay(object) <- "Spatial.008um"
object <- NormalizeData(object)
object <- FindVariableFeatures(object)
object <- ScaleData(object)
```

```r
object <- SketchData(
  object = object,
  ncells = 50000,
  method = "LeverageScore",
  sketched.assay = "sketch"
)
```

```r
DefaultAssay(object) <- "sketch"
object <- FindVariableFeatures(object)
object <- ScaleData(object)
object <- RunPCA(object, assay="sketch", reduction.name = "pca.sketch")
object <- FindNeighbors(object, assay="sketch", reduction = "pca.sketch", dims = 1:50)
object <- FindClusters(object, cluster.name="seurat_cluster.sketched", resolution = 3)
```

    ## Modularity Optimizer version 1.3.0 by Ludo Waltman and Nees Jan van Eck
    ##
    ## Number of nodes: 50000
    ## Number of edges: 2109833
    ##
    ## Running Louvain algorithm...
    ## Maximum modularity in 10 random starts: 0.7660
    ## Number of communities: 42
    ## Elapsed time: 17 seconds

```r
object <- RunUMAP(object, reduction = "pca.sketch", reduction.name = "umap.sketch", return.model = T, dims = 1:50)
```

```r
object <- ProjectData(
  object = object,
  assay = "Spatial.008um",
  full.reduction = "full.pca.sketch",
  sketched.assay = "sketch",
  sketched.reduction = "pca.sketch",
  umap.model = "umap.sketch",
  dims = 1:50,
  refdata = list(seurat_cluster.projected = "seurat_cluster.sketched")
)
```

```r
Idents(object) <- "seurat_cluster.projected"
DefaultAssay(object) <- "Spatial.008um"

p1 <- DimPlot(object, reduction = "umap.sketch", label=F) + theme(legend.position = "bottom")
p2 <- SpatialDimPlot(object, label=F) + theme(legend.position = "bottom")
p1 | p2
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/intestine-project-2-1.png)

We visualize the location of each cluster individually:

```r
Idents(object) <- "seurat_cluster.projected"
cells <- CellsByIdentities(object, idents=c(1,5,18,26))
p <- SpatialDimPlot(object, cells.highlight = cells[setdiff(names(cells), "NA")], cols.highlight = c("#FFFF00","grey50"), facet.highlight = T, combine=T) + NoLegend()
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/cluster-plot-intestine-1.png)

```r
DefaultAssay(object) <- "Spatial.008um"
Idents(object) <- "seurat_cluster.projected"
object_subset <- subset(object, cells = Cells(object[['Spatial.008um']]), downsample=1000)

DefaultAssay(object_subset) <- "Spatial.008um"
Idents(object_subset) <- "seurat_cluster.projected"
object_subset <- BuildClusterTree(object_subset, assay = "Spatial.008um", reduction = "full.pca.sketch", reorder = T)

markers <- FindAllMarkers(object_subset, assay = "Spatial.008um", only.pos = TRUE)
markers %>%
  group_by(cluster) %>%
  dplyr::filter(avg_log2FC > 1) %>%
  slice_head(n = 5) %>%
  ungroup() -> top5

object_subset <- ScaleData(object_subset, assay = "Spatial.008um", features=top5$gene)
p <- DoHeatmap(object_subset, assay = "Spatial.008um", features = top5$gene, size = 2.5) + theme(axis.text = element_text(size = 5.5)) + NoLegend()
p
```

![](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette_files/figure-html/heatmap-compare-1.png)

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
    ##  date     2026-12-02
    ##  pandoc   3.7.0.2 @ /usr/bin/ (via rmarkdown)
    ##  quarto   NA
    ##
    ## ─ Packages ───────────────────────────────────────────────────────────────────
    ##  package        * version date (UTC) lib source
    ##  Banksy         * 1.9.6   2026-11-30 [1] Github (prabhakarlab/Banksy@70175fb)
    ##  dplyr          * 1.2.1   2026-04-03 [1] CRAN (R 4.6.2)
    ##  ggplot2        * 4.0.4   2026-11-14 [1] CRAN (R 4.6.2)
    ##  patchwork      * 1.3.2   2025-08-25 [1] CRAN (R 4.6.2)
    ##  Seurat         * 6.0.1   2026-11-30 [1] Github (satijalab/seurat@540e547)
    ##  SeuratObject   * 5.4.0   2026-04-11 [1] RSPM (R 4.6.0)
    ##  SeuratWrappers * 0.4.0   2026-11-30 [1] Github (satijalab/seurat-wrappers@8728711)
    ##  sp             * 2.2-4   2026-10-11 [1] CRAN (R 4.6.2)
    ##  spacexr        * 2.2.1   2026-11-30 [1] Github (dmcable/spacexr@ccc4344)
    ##
    ##  [1] /usr/local/lib/R/site-library
    ##  [2] /usr/local/lib/R/library
    ##  [3] /usr/local/lib/R/custom-lib
    ##  * ── Packages attached to the search path.
    ##
    ## ──────────────────────────────────────────────────────────────────────────────
