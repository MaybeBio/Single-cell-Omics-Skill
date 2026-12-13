# CITE-seq analysis in R

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/totalvi_in_R.html

# CITE-seq analysis in R

In this brief tutorial, we go over how to use scvi-tools functionality in R for analyzing CITE-seq data. We will closely follow the Bioconductor PBMC [tutorial](https://bioconductor.org/books/release/OSCA/human-pbmc-with-surface-proteins-10x-genomics.html), using totalVI when appropriate.

This tutorial requires Reticulate. Please check out our installation [guide](https://www.scvi-tools.org/en/latest/installation.html#scvi-tools-installation-for-R) for instructions on installing Reticulate and scvi-tools.

    library(BiocFileCache)
    library(DropletUtils)
    library(scater)
    library(scran)
    library(reticulate)
    library(sceasy)
    library(anndata)

    use_condaenv("base", required = TRUE)

## Loading and processing data with Bioconductor

    bfc <- BiocFileCache(ask=FALSE)
    exprs.data <- bfcrpath(bfc, file.path(
        "http://cf.10xgenomics.com/samples/cell-vdj/3.1.0",
        "vdj_v1_hs_pbmc3",
        "vdj_v1_hs_pbmc3_filtered_feature_bc_matrix.tar.gz"))
    untar(exprs.data, exdir=tempdir())

    sce.pbmc <- read10xCounts(file.path(tempdir(), "filtered_feature_bc_matrix"))
    sce.pbmc <- splitAltExps(sce.pbmc, rowData(sce.pbmc)$Type)

## Pre-processing and quality control

Note

For general pre-processing for various datatypes used by scvi-tools models, see the [preprocessing tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/preprocessing.html#cite-seq).

    unfiltered <- sce.pbmc

    is.mito <- grep("^MT-", rowData(sce.pbmc)$Symbol)
    stats <- perCellQCMetrics(sce.pbmc, subsets=list(Mito=is.mito))

    high.mito <- isOutlier(stats$subsets_Mito_percent, type="higher")
    low.adt <- stats$`altexps_Antibody Capture_detected` < nrow(altExp(sce.pbmc))/2

    discard <- high.mito | low.adt
    sce.pbmc <- sce.pbmc[,!discard]

    summary(high.mito)

       Mode   FALSE    TRUE
    logical    6660     571

    colData(unfiltered) <- cbind(colData(unfiltered), stats)
    unfiltered$discard <- discard

    gridExtra::grid.arrange(
        plotColData(unfiltered, y="sum", colour_by="discard") +
            scale_y_log10() + ggtitle("Total count"),
        plotColData(unfiltered, y="detected", colour_by="discard") +
            scale_y_log10() + ggtitle("Detected features"),
        plotColData(unfiltered, y="subsets_Mito_percent",
            colour_by="discard") + ggtitle("Mito percent"),
        plotColData(unfiltered, y="altexps_Antibody Capture_detected",
            colour_by="discard") + ggtitle("ADT detected"),
        ncol=2
    )

[![../../../\_images/564ae9a668002ac4fa80fbaecd4f5e0ed2f6527e16302429c1a373b802cea5ef.png](https://docs.scvi-tools.org/en/stable/_images/564ae9a668002ac4fa80fbaecd4f5e0ed2f6527e16302429c1a373b802cea5ef.png)](https://docs.scvi-tools.org/en/stable/_images/564ae9a668002ac4fa80fbaecd4f5e0ed2f6527e16302429c1a373b802cea5ef.png)

    plotColData(unfiltered, x="sum", y="subsets_Mito_percent",
        colour_by="discard") + scale_x_log10()

[![../../../\_images/76a5f8b6bfba38f04f57680a2497d2facddb81fcf7d67309bc03abc3d764b9ea.png](https://docs.scvi-tools.org/en/stable/_images/76a5f8b6bfba38f04f57680a2497d2facddb81fcf7d67309bc03abc3d764b9ea.png)](https://docs.scvi-tools.org/en/stable/_images/76a5f8b6bfba38f04f57680a2497d2facddb81fcf7d67309bc03abc3d764b9ea.png)

## Normalization

While we normalize the data here using standard Bioconductor practices, we will use the counts later for totalVI.

    set.seed(1000)
    clusters <- quickCluster(sce.pbmc)
    sce.pbmc <- computeSumFactors(sce.pbmc, cluster=clusters)
    altExp(sce.pbmc) <- computeMedianFactors(altExp(sce.pbmc))
    sce.pbmc <- logNormCounts(sce.pbmc, use_altexps=TRUE)

## Data conversion (SCE -\> AnnData)

We use sceasy for conversion, and load the necessary Python packages for later.

    sc <- import("scanpy", convert = FALSE)
    scvi <- import("scvi", convert = FALSE)
    sys <- import ("sys", convert = FALSE)

We make two AnnData objects, one per modality, and then store the protein counts in the canonical location for scvi-tools.

    adata <- convertFormat(sce.pbmc, from="sce", to="anndata", main_layer="counts", drop_single_values=FALSE)
    adata_protein <- convertFormat(altExp(sce.pbmc), from="sce", to="anndata", main_layer="counts", drop_single_values=FALSE)
    adata$obsm["protein"] <- adata_protein$to_df()

    adata

    AnnData object with n_obs × n_vars = 6660 × 33538
        obs: 'Sample', 'Barcode', 'sizeFactor'
        var: 'ID', 'Symbol', 'Type'
        obsm: 'protein'

## Run totalVI for dimensionality reduction

totalVI will output a low-dimensional representation of cells that captures information from both the RNA and protein. Here we show how to use totalVI for only dimensionality reduction, though totalVI can perform other tasks that are shown in the Python-based tutorials. The intention here is to provide some examples of how to use totalVI from R.

    scvi$model$TOTALVI$setup_anndata(adata, protein_expression_obsm_key="protein")

    None

    vae <- scvi$model$TOTALVI(adata)
    vae$train()

    None

    reducedDims(sce.pbmc) <- list(TOTALVI=py_to_r(vae$get_latent_representation()))
    sce.pbmc <- runUMAP(sce.pbmc, dimred="TOTALVI")
    sce.pbmc <- runTSNE(sce.pbmc, dimred="TOTALVI")

## Clustering

    g <- buildSNNGraph(sce.pbmc, k=10, use.dimred = 'TOTALVI')
    clust <- igraph::cluster_walktrap(g)$membership
    colLabels(sce.pbmc) <- factor(clust)

    plotUMAP(sce.pbmc, colour_by="label")

[![../../../\_images/e60d90561453ad060f67911d646886c0a1e95224100013beb01bc02b6a729b73.png](https://docs.scvi-tools.org/en/stable/_images/e60d90561453ad060f67911d646886c0a1e95224100013beb01bc02b6a729b73.png)](https://docs.scvi-tools.org/en/stable/_images/e60d90561453ad060f67911d646886c0a1e95224100013beb01bc02b6a729b73.png)

    plotTSNE(sce.pbmc, colour_by="label")

[![../../../\_images/ba6708ee2585cb23d177017a1935b4d4d7656d77a76cfe3fef2a4e1b3ddb3ad7.png](https://docs.scvi-tools.org/en/stable/_images/ba6708ee2585cb23d177017a1935b4d4d7656d77a76cfe3fef2a4e1b3ddb3ad7.png)](https://docs.scvi-tools.org/en/stable/_images/ba6708ee2585cb23d177017a1935b4d4d7656d77a76cfe3fef2a4e1b3ddb3ad7.png)

    sI <- sessionInfo()
    sI$loadedOnly <- NULL
    print(sI, locale=FALSE)

    R version 4.3.3 (2024-02-29)
    Platform: x86_64-pc-linux-gnu (64-bit)
    Running under: Ubuntu 24.04.3 LTS

    Matrix products: default
    BLAS:   /usr/lib/x86_64-linux-gnu/blas/libblas.so.3.12.0
    LAPACK: /opt/anaconda3/lib/libmkl_rt.so.2;  LAPACK version 3.10.1

    attached base packages:
    [1] stats4    stats     graphics  grDevices utils     datasets  methods
    [8] base

    other attached packages:
     [1] anndata_0.8.0               sceasy_0.0.7
     [3] reticulate_1.44.0           scran_1.30.2
     [5] scater_1.30.1               ggplot2_4.0.0
     [7] scuttle_1.12.0              DropletUtils_1.22.0
     [9] SingleCellExperiment_1.24.0 SummarizedExperiment_1.32.0
    [11] Biobase_2.62.0              GenomicRanges_1.54.1
    [13] GenomeInfoDb_1.38.8         IRanges_2.36.0
    [15] S4Vectors_0.40.2            BiocGenerics_0.48.1
    [17] MatrixGenerics_1.14.0       matrixStats_1.5.0
    [19] BiocFileCache_2.10.2        dbplyr_2.5.1
