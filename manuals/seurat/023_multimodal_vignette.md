# Using Seurat with multimodal data

> Source: https://satijalab.org/seurat/articles/multimodal_vignette.html

#### Compiled: December 01, 2026

Source: [vignettes/multimodal_vignette.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/multimodal_vignette.Rmd) `multimodal_vignette.Rmd`

## Load in the data

The ability to make simultaneous measurements of multiple data types from the same cell, known as multimodal analysis, represents an exciting frontier for single-cell genomics. We have previously highlighted some methods of interest, including [CITE-seq](http://www.nature.com/nmeth/journal/v14/n9/full/nmeth.4380.html), which enables the simultaneous measurements of transcriptomes and cell-surface proteins from the same cell; and the [10x multiome kit](https://www.10xgenomics.com/products/single-cell-multiome-atac-plus-gene-expression), which allows for the paired measurements of cellular transcriptome and chromatin accessibility (i.e scRNA-seq+scATAC-seq). Other modalities that can be measured alongside cellular transcriptomes include genetic perturbations, cellular methylomes, and hashtag oligos (for example, from [Cell Hashing](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-018-1603-1)). The field has rapidly expanded over the past few years, and we are excited to see the continued development of new technologies for multimodal single-cell analysis.

We have designed Seurat to enable the seamless storage, analysis, and exploration of diverse multimodal single-cell datasets. We note that Seurat also enables more advanced techniques for the analysis of multimodal data, in particular the application of our [Weighted Nearest Neighbors (WNN) approach](https://doi.org/10.1016/j.cell.2021.04.048) that enables simultaneous clustering of cells based on a weighted combination of both modalities, and you can explore this functionality [here](/seurat/articles/weighted_nearest_neighbor_analysis).

Here we present an introductory workflow for creating a multimodal Seurat object and performing an initial analysis. For example, we demonstrate how to cluster a CITE-seq dataset on the basis of the measured cellular transcriptomes, and subsequently discover cell surface proteins that are enriched in each cluster.

------------------------------------------------------------------------

In this vignette, we analyze a dataset of 8,617 cord blood mononuclear cells (CBMCs): transcriptomic measurements are paired with abundance estimates for 11 surface proteins, whose levels are quantified with DNA-barcoded antibodies.

First, we load in two count matrices–one for the RNA measurements, and one for the antibody-derived tags (ADT). You can download the ADT file [here](ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE100nnn/GSE100866/suppl/GSE100866_CBMC_8K_13AB_10X-ADT_umi.csv.gz) and the RNA file [here](ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE100nnn/GSE100866/suppl/GSE100866_CBMC_8K_13AB_10X-RNA_umi.csv.gz).

```r
library(Seurat)
library(ggplot2)
library(patchwork)
```

```r
# Load in the RNA UMI matrix

# Note that this dataset also contains ~5% of mouse cells, which we can use as negative controls for the protein measurements
# For this reason, the gene expression matrix has HUMAN_ or MOUSE_ appended to the beginning of each gene
cbmc.rna <- as.sparse(read.csv(file = '/brahms/shared/vignette-data/GSE100866_CBMC_8K_13AB_10X-RNA_umi.csv.gz', sep = ',', header = TRUE, row.names = 1))

# To make life a bit easier going forward, we're going to discard all but the top 100 most highly expressed mouse genes, and remove the "HUMAN_" from the CITE-seq prefix
cbmc.rna <- CollapseSpeciesExpressionMatrix(cbmc.rna)

# Load in the ADT UMI matrix
cbmc.adt <- as.sparse(read.csv(file = '/brahms/shared/vignette-data/GSE100866_CBMC_8K_13AB_10X-ADT_umi.csv.gz', sep = ',', header = TRUE, row.names = 1))

# Note that since measurements were made in the same cells, the two matrices have identical column names
all.equal(colnames(cbmc.rna),colnames(cbmc.adt))
```

    ## [1] TRUE

## Set up a Seurat object with the RNA and ADT data

We create a Seurat object with the RNA data, and add the ADT data as a second assay:

```r
# creates a Seurat object based on the scRNA-seq data
cbmc <- CreateSeuratObject(counts = cbmc.rna)

# We can see that by default, the cbmc object contains an assay storing RNA measurement
Assays(cbmc)
```

    ## [1] "RNA"

```r
# Create a new assay to store ADT information
adt_assay <- CreateAssay5Object(counts = cbmc.adt)

# Add this assay to the previously created Seurat object
cbmc[["ADT"]] <- adt_assay

# Validate that the object now contains multiple assays
Assays(cbmc)
```

    ## [1] "RNA" "ADT"

```r
# Extract a list of features measured in the ADT assay
rownames(cbmc[["ADT"]])
```

    ##  [1] "CD3"    "CD4"    "CD8"    "CD45RA" "CD56"   "CD16"   "CD10"   "CD11c"
    ##  [9] "CD14"   "CD19"   "CD34"   "CCR5"   "CCR7"

Note that we can easily switch back and forth between the two assays to specify the default for visualization and analysis:

```r
# List the current default assay
DefaultAssay(cbmc)
```

    ## [1] "RNA"

```r
# Switch the default to ADT
DefaultAssay(cbmc) <- 'ADT'
DefaultAssay(cbmc)
```

    ## [1] "ADT"

## Cluster cells on the basis of their scRNA-seq profiles

The steps below represent a quick clustering of the PBMCs based on the scRNA-seq data. For more detail on individual steps or more advanced options, see our PBMC clustering guided tutorial [here](/seurat/articles/pbmc3k_tutorial)

```r
# Note that all operations below are performed on the RNA assay
# Set and verify that the default assay is RNA
DefaultAssay(cbmc) <- "RNA"
DefaultAssay(cbmc)
```

    ## [1] "RNA"

```r
# Perform visualization and clustering steps
cbmc <- NormalizeData(cbmc)
cbmc <- FindVariableFeatures(cbmc)
cbmc <- ScaleData(cbmc)
cbmc <- RunPCA(cbmc, verbose = FALSE)
cbmc <- FindNeighbors(cbmc, dims = 1:30)
cbmc <- FindClusters(cbmc, resolution = 0.8, verbose = FALSE)
cbmc <- RunUMAP(cbmc, dims = 1:30)

DimPlot(cbmc, label = TRUE)
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/cluster1-1.png)

## Visualize multiple modalities side-by-side

Now that we have obtained clusters from scRNA-seq profiles, we can visualize the expression of either protein or RNA molecules in our dataset. Importantly, Seurat provides a couple ways to switch between modalities, and specify which modality you are interested in analyzing or visualizing. This is particularly important as, in some cases, the same feature can be present in multiple modalities–for example, this dataset contains independent measurements of the B cell marker CD19 (both protein and RNA levels).

```r
# Normalize ADT data,
DefaultAssay(cbmc) <- 'ADT'
cbmc <- NormalizeData(cbmc, normalization.method = 'CLR', margin = 2)
DefaultAssay(cbmc) <- 'RNA'

# Note that the following command is an alternative but returns the same result
cbmc <- NormalizeData(cbmc, normalization.method = 'CLR', margin = 2, assay = 'ADT')

# Now, we will visualize CD19 levels for RNA and protein
# By setting the default assay, we can visualize one or the other
DefaultAssay(cbmc) <- 'ADT'
p1 <- FeaturePlot(cbmc, "CD19",cols = c("lightgrey","darkgreen")) + ggtitle("CD19 protein")
DefaultAssay(cbmc) <- 'RNA'
p2 <- FeaturePlot(cbmc, "CD19") + ggtitle("CD19 RNA")

# Place plots side-by-side
p1 | p2
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/adt-plots-1.png)

```r
# Alternately, we can use specific assay keys to specify a specific modality
# Identify the key for the RNA and protein assays
Key(cbmc[["RNA"]])
```

    ## [1] "rna_"

```r
Key(cbmc[["ADT"]])
```

    ## [1] "adt_"

```r
# Now, we can include the key in the feature name, which overrides the default assay
p1 <- FeaturePlot(cbmc, "adt_CD19",cols = c("lightgrey","darkgreen")) + ggtitle("CD19 protein")
p2 <- FeaturePlot(cbmc, "rna_CD19") + ggtitle("CD19 RNA")
p1 | p2
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/adt-plots-2.png)

## Identify cell surface markers for scRNA-seq clusters

We can leverage our paired CITE-seq measurements to help annotate clusters derived from scRNA-seq, and to identify both protein and RNA markers.

```r
# As we know that CD19 is a B cell marker, we can identify cluster 6 as expressing CD19 on the surface
VlnPlot(cbmc, "adt_CD19")
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/markers-1.png)

```r
# We can also identify alternative protein and RNA markers for this cluster through differential expression
adt_markers <- FindMarkers(cbmc,ident.1 = 6, assay = 'ADT')
rna_markers <- FindMarkers(cbmc,ident.1 = 6, assay = 'RNA')

head(adt_markers)
```

    ##                p_val avg_log2FC pct.1 pct.2     p_val_adj
    ## CD19   2.067533e-215  2.5741873     1     1 2.687793e-214
    ## CD45RA 8.108073e-109  0.5300346     1     1 1.054049e-107
    ## CD4    1.123162e-107 -1.6707420     1     1 1.460110e-106
    ## CD14   7.212876e-106 -1.0332070     1     1 9.376739e-105
    ## CD3     1.639633e-87 -1.5823056     1     1  2.131523e-86
    ## CCR5    2.552859e-63  0.3753989     1     1  3.318716e-62

```r
head(rna_markers)
```

    ##       p_val avg_log2FC pct.1 pct.2 p_val_adj
    ## IGHM      0   6.660187 0.977 0.044         0
    ## CD79A     0   6.748356 0.965 0.045         0
    ## TCL1A     0   7.428099 0.904 0.028         0
    ## CD79B     0   5.525568 0.944 0.089         0
    ## IGHD      0   7.811884 0.857 0.015         0
    ## MS4A1     0   7.523215 0.851 0.016         0

## Additional visualizations of multimodal data

```r
# Draw ADT scatter plots (like biaxial plots for FACS). Note that you can even 'gate' cells if desired by using HoverLocator and FeatureLocator
FeatureScatter(cbmc, feature1 = 'adt_CD19', feature2 = 'adt_CD3')
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/viz-cite-two-1.png)

```r
# view relationship between protein and RNA
FeatureScatter(cbmc, feature1 = 'adt_CD3', feature2 = 'rna_CD3E')
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/viz-cite-two-2.png)

```r
FeatureScatter(cbmc, feature1 = 'adt_CD4', feature2 = 'adt_CD8')
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/viz-cite-two-3.png)

```r
# Let's look at the raw (non-normalized) ADT counts. You can see the values are quite high, particularly in comparison to RNA values
# This is due to the significantly higher protein copy number in cells, which significantly reduces 'drop-out' in ADT data
FeatureScatter(cbmc, feature1 = 'adt_CD4', feature2 = 'adt_CD8', slot = 'counts')
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/viz-cite-two-4.png)

## Loading data from 10X multi-modal experiments

Seurat is also able to analyze data from multimodal 10X experiments processed using CellRanger \>=v3; as an example, we recreate the plots above using a dataset of 7,900 peripheral blood mononuclear cells (PBMC), freely available from 10X Genomics [here](https://www.10xgenomics.com/datasets/10-k-pbm-cs-from-a-healthy-donor-v-3-chemistry-3-standard-3-0-0).

```r
pbmc10k.data <- Read10X(data.dir = '/brahms/shared/vignette-data/pbmc10k/filtered_feature_bc_matrix/')
rownames(x = pbmc10k.data[['Antibody Capture']]) <- gsub(
  pattern = '_[control_]*TotalSeqB',
  replacement = '',
  x = rownames(x = pbmc10k.data[['Antibody Capture']])
)

pbmc10k <- CreateSeuratObject(counts = pbmc10k.data[['Gene Expression']], min.cells = 3, min.features = 200)
pbmc10k <- NormalizeData(pbmc10k)
pbmc10k[['ADT']] <- CreateAssay5Object(pbmc10k.data[['Antibody Capture']][, colnames(x = pbmc10k)])
pbmc10k <- NormalizeData(pbmc10k, assay = 'ADT', normalization.method = 'CLR')

plot1 <- FeatureScatter(pbmc10k, feature1 = 'adt_CD19', feature2 = 'adt_CD3', pt.size = 1)
plot2 <- FeatureScatter(pbmc10k, feature1 = 'adt_CD4', feature2 = 'adt_CD8a', pt.size = 1)
plot3 <- FeatureScatter(pbmc10k, feature1 = 'adt_CD3', feature2 = 'CD3E', pt.size = 1)
(plot1 + plot2 + plot3) & NoLegend()
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/pbmc10x-1.png)

```r
plot <- FeatureScatter(cbmc, feature1 = "adt_CD19", feature2 = "adt_CD3") + NoLegend() +
  theme(axis.title = element_text(size = 18), legend.text = element_text(size = 18))
plot
```

![](https://satijalab.org/seurat/articles/multimodal_vignette_files/figure-html/save-image-1.png)

```r
# ggsave(filename = "../output/images/citeseq_plot.jpg", height = 7, width = 12, plot = plot, quality = 50)
```

## Additional functionality for multimodal data in Seurat

Seurat also includes additional functionality for the analysis, visualization, and integration of multimodal datasets.

For more information, please explore the resources below:

- Mapping multi-omic datasets across molecular modalities with bridge integration ([vignette](/seurat/articles/integration_bridge))
- Defining cellular identity from multimodal data using WNN analysis ([vignette](/seurat/articles/weighted_nearest_neighbor_analysis))
- Mapping scRNA-seq data onto CITE-seq references ([vignette](/seurat/articles/multimodal_reference_mapping))
- Analyzing spatial transcriptomics data ([vignettes](/seurat/articles/get_started#spatial-analysis))
- `Signac`: Analysis, interpretation, and exploration of single-cell chromatin datasets ([package](https://stuartlab.org/signac/))
- `Mixscape`: an analytical toolkit for pooled single-cell genetic screens ([vignette](/seurat/articles/mixscape_vignette))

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
    ##  package      * version date (UTC) lib source
    ##  ggplot2      * 4.0.4   2026-11-14 [1] CRAN (R 4.6.2)
    ##  patchwork    * 1.3.2   2025-08-25 [1] CRAN (R 4.6.2)
    ##  Seurat       * 6.0.1   2026-11-30 [1] Github (satijalab/seurat@540e547)
    ##  SeuratObject * 5.4.0   2026-04-11 [1] RSPM (R 4.6.0)
    ##  sp           * 2.2-4   2026-10-11 [1] CRAN (R 4.6.2)
    ##
    ##  [1] /usr/local/lib/R/site-library
    ##  [2] /usr/local/lib/R/library
    ##  [3] /usr/local/lib/R/custom-lib
    ##  * ── Packages attached to the search path.
    ##
    ## ──────────────────────────────────────────────────────────────────────────────
