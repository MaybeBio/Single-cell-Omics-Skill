# ATAC-seq analysis in R

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/peakvi_in_R.html

# ATAC-seq analysis in R

In this tutorial, we go over how to use scvi-tools functionality in R for analyzing ATAC-seq data. We will closely follow the PBMC tutorial from [Signac](https://satijalab.org/signac/articles/pbmc_vignette.html), using scvi-tools when appropriate. In particular, we will

1.  Use PeakVI for dimensionality reduction and differential accessiblity for the ATAC-seq data

2.  Use scVI to integrate the unpaired ATAC-seq dataset with a match scRNA-seq dataset of PBMCs

This tutorial requires Reticulate. Please check out our installation [guide](https://www.scvi-tools.org/en/latest/installation.html#scvi-tools-installation-for-R) for instructions on installing Reticulate and scvi-tools.

## Loading and processing data with Signac

    system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_filtered_peak_bc_matrix.h5")
    system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_singlecell.csv")
    system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_fragments.tsv.gz")
    system("wget https://cf.10xgenomics.com/samples/cell-atac/1.0.1/atac_v1_pbmc_10k/atac_v1_pbmc_10k_fragments.tsv.gz.tbi")

    library(Signac)
    library(Seurat)
    library(GenomeInfoDb)
    library(EnsDb.Hsapiens.v75)
    library(ggplot2)
    library(patchwork)
    library(reticulate)
    library(sceasy)
    library(hdf5r)
    library(biovizBase)
    set.seed(1234)

    use_condaenv("base", required = TRUE)

## Pre-processing

We follow the original tutorial to create the Seurat object with ATAC data.

Note

For general pre-processing for various datatypes used by scvi-tools models, see the [preprocessing tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/preprocessing.html#scatac-seq).

    counts <- Read10X_h5(filename = "atac_v1_pbmc_10k_filtered_peak_bc_matrix.h5")
    metadata <- read.csv(
      file = "atac_v1_pbmc_10k_singlecell.csv",
      header = TRUE,
      row.names = 1
    )

    chrom_assay <- CreateChromatinAssay(
      counts = counts,
      sep = c(":", "-"),
      genome = 'hg19',
      fragments = 'atac_v1_pbmc_10k_fragments.tsv.gz',
      min.cells = 10,
      min.features = 200
    )

    pbmc <- CreateSeuratObject(
      counts = chrom_assay,
      assay = "peaks",
      meta.data = metadata
    )

    pbmc = UpdateSeuratObject(object = pbmc)
    pbmc

    pbmc[['peaks']]

    ChromatinAssay data with 87561 features for 8728 cells
    Variable features: 0
    Genome: hg19
    Annotation present: FALSE
    Motifs present: FALSE
    Fragment files: 1

We add gene annotation information to facilitate downstream functionality.

    # extract gene annotations from EnsDb
    annotations <- GetGRangesFromEnsDb(ensdb = EnsDb.Hsapiens.v75)

    # change to UCSC style since the data was mapped to hg19
    seqlevelsStyle(annotations) <- 'UCSC'
    genome(annotations) <- "hg19"

    # add the gene information to the object
    Annotation(pbmc) <- annotations

## Computing QC metrics

We compute the same QC metrics as the [original tutorial](https://satijalab.org/signac/articles/pbmc_vignette.html#computing-qc-metrics-1). We leave it to the reader to follow the excellent Signac tutorial for understanding what these quantities represent.

    # compute nucleosome signal score per cell
    pbmc <- NucleosomeSignal(object = pbmc)

    # compute TSS enrichment score per cell
    pbmc <- TSSEnrichment(object = pbmc, fast = FALSE)

    # add blacklist ratio and fraction of reads in peaks
    pbmc$pct_reads_in_peaks <- pbmc$peak_region_fragments / pbmc$passed_filters * 100
    pbmc$blacklist_ratio <- pbmc$blacklist_region_fragments / pbmc$peak_region_fragments

    pbmc

    An object of class Seurat
    87561 features across 7060 samples within 1 assay
    Active assay: peaks (87561 features, 0 variable features)
     2 layers present: counts, data

    VlnPlot(
      object = pbmc,
      features = c('pct_reads_in_peaks', 'peak_region_fragments',
                   'TSS.enrichment', 'blacklist_ratio', 'nucleosome_signal'),
      ncol = 5
    )

    pbmc <- subset(
      x = pbmc,
      subset = peak_region_fragments > 3000 &
        peak_region_fragments < 20000 &
        pct_reads_in_peaks > 15 &
        blacklist_ratio < 0.05 &
        nucleosome_signal < 4 &
        TSS.enrichment > 2
    )
    pbmc

    An object of class Seurat
    87561 features across 7060 samples within 1 assay
    Active assay: peaks (87561 features, 0 variable features)
     2 layers present: counts, data

## Dimensionality reduction (PeakVI)

### Creating an AnnData object

We follow the standard workflow for converting between Seurat and AnnData.

    sc <- import("scanpy", convert = FALSE)
    scvi <- import("scvi", convert = FALSE)

    adata <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", assay="peaks", drop_single_values=FALSE)
    print(adata) # Note generally in Python, dataset conventions are obs x var

    AnnData object with n_obs × n_vars = 7060 × 87561
        obs: 'orig.ident', 'nCount_peaks', 'nFeature_peaks', 'total', 'duplicate', 'chimeric', 'unmapped', 'lowmapq', 'mitochondrial', 'passed_filters', 'cell_id', 'is__cell_barcode', 'TSS_fragments', 'DNase_sensitive_region_fragments', 'enhancer_region_fragments', 'promoter_region_fragments', 'on_target_fragments', 'blacklist_region_fragments', 'peak_region_fragments', 'nucleosome_signal', 'nucleosome_percentile', 'TSS.enrichment', 'TSS.percentile', 'pct_reads_in_peaks', 'blacklist_ratio'
        var: 'count', 'percentile'

### Run the standard PeakVI workflow

    scvi$model$PEAKVI$setup_anndata(adata)

    None

    pvi <- scvi$model$PEAKVI(adata)
    pvi$train()

    None

    # get the latent represenation
    latent = pvi$get_latent_representation()

    # put it back in our original Seurat object
    latent <- as.matrix(latent)
    rownames(latent) = colnames(pbmc)
    ndims <- ncol(latent)
    pbmc[["peakvi"]] <- CreateDimReducObject(embeddings = latent, key = "peakvi_", assay = "peaks")

    # Find clusters, then run UMAP, and visualize
    pbmc <- FindNeighbors(pbmc, reduction = "peakvi", dims=1:ndims)
    pbmc <- FindClusters(pbmc, resolution = 1)

    pbmc <- RunUMAP(pbmc, reduction = "peakvi", dims=1:ndims)

    DimPlot(object = pbmc, label = TRUE) + NoLegend()

[![../../../\_images/711f2917e9c183c9093c31f1b3b9199f98505a9574f8a85477594f3eafd8e936.png](https://docs.scvi-tools.org/en/stable/_images/711f2917e9c183c9093c31f1b3b9199f98505a9574f8a85477594f3eafd8e936.png)](https://docs.scvi-tools.org/en/stable/_images/711f2917e9c183c9093c31f1b3b9199f98505a9574f8a85477594f3eafd8e936.png)

## Create a gene activity matrix

Important

The gene activity is used as an approximation of a gene expression matrix such that unpaired ATAC data can be integrated with RNA data. We recommend using this approach only for this unpaired case. Better results can be acheived if there is partially paired data, in which case MultiVI can be used.

    gene.activities <- GeneActivity(pbmc)

    # add the gene activity matrix to the Seurat object as a new assay and normalize it
    pbmc[['RNA']] <- CreateAssayObject(counts = gene.activities)
    pbmc <- NormalizeData(
      object = pbmc,
      assay = 'RNA',
      normalization.method = 'LogNormalize',
      scale.factor = median(pbmc$nCount_RNA)
    )

    DefaultAssay(pbmc) <- 'RNA'

    FeaturePlot(
      object = pbmc,
      features = c('MS4A1', 'CD3D', 'LEF1', 'NKG7', 'TREM1', 'LYZ'),
      max.cutoff = 'q95',
      ncol = 3
    )

[![../../../\_images/4cf65f364127a1834d2586958b83e77b040150dd6af202ae6b92950ed52b9971.png](https://docs.scvi-tools.org/en/stable/_images/4cf65f364127a1834d2586958b83e77b040150dd6af202ae6b92950ed52b9971.png)](https://docs.scvi-tools.org/en/stable/_images/4cf65f364127a1834d2586958b83e77b040150dd6af202ae6b92950ed52b9971.png)

## Integrating with scRNA-seq data (scANVI)

We can integrate the gene activity matrix with annotated scRNA-seq data using scANVI.

First we download the Seurat-processed PBMC 10k dataset (as in their tutorial).

    pbmc_rna <- readRDS(url("https://www.dropbox.com/s/3f3p5nxrn5b3y4y/pbmc_10k_v3.rds?dl=1"))

    pbmc_rna<-UpdateSeuratObject(pbmc_rna)

And we convert it to AnnData using sceasy again. Subsequently, we follow the standard scANVI workflow: pretraining with scVI then running scANVI.

    adata_rna <- convertFormat(pbmc_rna, from="seurat", to="anndata", main_layer="counts", assay="RNA", drop_single_values=FALSE)
    adata_atac_act <- convertFormat(pbmc, from="seurat", to="anndata", main_layer="counts", assay="RNA", drop_single_values=FALSE)

    # provide adata_atac_act unknown cell type labels
    adata_atac_act$obs$insert(adata_atac_act$obs$shape[1], "celltype", "Unknown")

    None

    adata_both <- adata_rna$concatenate(adata_atac_act)

We concatenated the RNA expression with the activity matrix using AnnData. Now we can see the last column is called “batch” and denotes which dataset each cell originated from.

    head(py_to_r(adata_both$obs))

|                          | orig.ident | nCount_RNA | nFeature_RNA | observed    | simulated | percent.mito | RNA_snn_res.0.4 | celltype        | nCount_peaks | nFeature_peaks | ⋯   | peak_region_fragments | nucleosome_signal | nucleosome_percentile | TSS.enrichment | TSS.percentile | pct_reads_in_peaks | blacklist_ratio | peaks_snn_res.1 | seurat_clusters | batch   |
|--------------------------|------------|------------|--------------|-------------|-----------|--------------|-----------------|-----------------|--------------|----------------|-----|-----------------------|-------------------|-----------------------|----------------|----------------|--------------------|-----------------|-----------------|-----------------|---------|
|                          | \<fct\>    | \<dbl\>    | \<int\>      | \<dbl\>     | \<dbl\>   | \<dbl\>      | \<fct\>         | \<chr\>         | \<dbl\>      | \<dbl\>        | ⋯   | \<dbl\>               | \<dbl\>           | \<dbl\>               | \<dbl\>        | \<dbl\>        | \<dbl\>            | \<dbl\>         | \<fct\>         | \<fct\>         | \<fct\> |
| rna_AAACCCAAGCGCCCAT-1-0 | 10x_RNA    | 2204       | 1087         | 0.035812672 | 0.4382022 | 0.02359347   | 1               | CD4 Memory      | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |
| rna_AAACCCACAGAGTTGG-1-0 | 10x_RNA    | 5884       | 1836         | 0.019227034 | 0.1017964 | 0.10757988   | 0               | CD14+ Monocytes | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |
| rna_AAACCCACAGGTATGG-1-0 | 10x_RNA    | 5530       | 2216         | 0.005447865 | 0.1392801 | 0.07848101   | 5               | NK cell         | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |
| rna_AAACCCACATAGTCAC-1-0 | 10x_RNA    | 5106       | 1615         | 0.014276003 | 0.4949495 | 0.10830396   | 3               | pre-B cell      | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |
| rna_AAACCCACATCCAATG-1-0 | 10x_RNA    | 4572       | 1800         | 0.053857351 | 0.1392801 | 0.08989501   | 5               | NK cell         | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |
| rna_AAACCCAGTGGCTACC-1-0 | 10x_RNA    | 6702       | 1965         | 0.056603774 | 0.3554328 | 0.06326470   | 1               | CD4 Memory      | NaN          | NaN            | ⋯   | NaN                   | NaN               | NaN                   | NaN            | NaN            | NaN                | NaN             | NA              | NA              | 0       |

A data.frame: 6 × 35

    sc$pp$highly_variable_genes(
        adata_both,
        flavor="seurat_v3",
        n_top_genes=r_to_py(3000),
        batch_key="batch",
        subset=TRUE
    )
    scvi$model$SCVI$setup_anndata(adata_both, labels_key="celltype", batch_key="batch")

    None

    None

    model <- scvi$model$SCVI(adata_both, gene_likelihood="nb", dispersion="gene-batch")
    model$train()

    None

    lvae <- scvi$model$SCANVI$from_scvi_model(model, "Unknown", adata=adata_both)
    lvae$train(max_epochs = as.integer(100), n_samples_per_label = as.integer(100))

    None

Here we only use the prediction functionality of scANVI, but we also could have viewed an integrated representation of the ATAC and RNA using UMAP.

    adata_both$obs$insert(adata_both$obs$shape[1], "predicted.labels", lvae$predict())
    df <- py_to_r(adata_both$obs)
    df <- subset(df, batch == 1)[, c("predicted.labels")]
    pbmc <- AddMetaData(object = pbmc, metadata = df, col.name="predicted.labels")

    None

Important

These labels should only serve as a starting point. Further inspection should always be performed. We leave this to the user, but will continue with these labels as a demonstration.

    plot1 <- DimPlot(
      object = pbmc_rna,
      group.by = 'celltype',
      label = TRUE,
      repel = TRUE) + NoLegend() + ggtitle('scRNA-seq')

    plot2 <- DimPlot(
      object = pbmc,
      group.by = 'predicted.labels',
      label = TRUE,
      repel = TRUE) + ggtitle('scATAC-seq')

    plot1 + plot2

[![../../../\_images/2b86d81afff1ac8edad9fbcf26f57812b295252d1c79a7ee61b219447048023d.png](https://docs.scvi-tools.org/en/stable/_images/2b86d81afff1ac8edad9fbcf26f57812b295252d1c79a7ee61b219447048023d.png)](https://docs.scvi-tools.org/en/stable/_images/2b86d81afff1ac8edad9fbcf26f57812b295252d1c79a7ee61b219447048023d.png)

## Finding differentially accessible peaks between clusters

As PeakVI learns uncertainty around the observed data, it can be leveraged for differential accessibility analysis. First, let’s store the seurat cluster information back inside the AnnData.

    adata$obs$insert(adata$obs$shape[1], "predicted_ct", pbmc[["predicted.labels"]][,1])

    None

Using our trained PEAKVI model, we call the `differential_accessibility()` (DA) method We pass `predicted_ct` to the groupby argument and compare between naive CD4s and CD14 monocytes.

The output of DA is a DataFrame with the bayes factors. Bayes factors \> 3 have high probability of being differentially expressed. You can also set fdr_target, which will return the differentially expressed genes based on the posteior expected FDR.

    DA <- pvi$differential_accessibility(adata, groupby="predicted_ct", group1 = "CD4 Naive", group2 = "CD14+ Monocytes")
    DA <- py_to_r(DA)
    head(DA)

|                          | prob_da | is_da_fdr | bayes_factor | effect_size | emp_effect  | est_prob1    | est_prob2  | emp_prob1   | emp_prob2    |
|--------------------------|---------|-----------|--------------|-------------|-------------|--------------|------------|-------------|--------------|
|                          | \<dbl\> | \<lgl\>   | \<dbl\>      | \<dbl\>     | \<dbl\>     | \<dbl\>      | \<dbl\>    | \<dbl\>     | \<dbl\>      |
| chr11-6423143-6426269    | 1.0000  | TRUE      | 18.420681    | -0.66906351 | -0.36049418 | 0.6941726804 | 0.02510916 | 0.371428571 | 0.0109343936 |
| chr19-52286521-52287165  | 1.0000  | TRUE      | 18.420681    | 0.19674754  | 0.09334312  | 0.0019015354 | 0.19864908 | 0.001587302 | 0.0949304175 |
| chr1-192982179-192982378 | 1.0000  | TRUE      | 18.420681    | 0.03513680  | 0.01540755  | 0.0007102014 | 0.03584700 | 0.000000000 | 0.0154075547 |
| chr1-151912202-151912599 | 0.9998  | TRUE      | 8.516943     | 0.05168253  | 0.02186879  | 0.0010064457 | 0.05268898 | 0.000000000 | 0.0218687873 |
| chr12-64171123-64171501  | 0.9998  | TRUE      | 8.516943     | 0.03884783  | 0.01540755  | 0.0006218171 | 0.03946964 | 0.000000000 | 0.0154075547 |
| chr14-98655163-98656777  | 0.9998  | TRUE      | 8.516943     | -0.53328186 | -0.23710120 | 0.5374415517 | 0.00415970 | 0.238095238 | 0.0009940358 |

A data.frame: 6 × 9

    # sort by proba_da and effect_size
    DA <- DA[order(-DA[, 1], -DA[, 4]), ]
    head(DA)

|                          | prob_da | is_da_fdr | bayes_factor | effect_size | emp_effect  | est_prob1    | est_prob2  | emp_prob1   | emp_prob2  |
|--------------------------|---------|-----------|--------------|-------------|-------------|--------------|------------|-------------|------------|
|                          | \<dbl\> | \<lgl\>   | \<dbl\>      | \<dbl\>     | \<dbl\>     | \<dbl\>      | \<dbl\>    | \<dbl\>     | \<dbl\>    |
| chr19-52286521-52287165  | 1.0000  | TRUE      | 18.420681    | 0.19674754  | 0.09334312  | 0.0019015354 | 0.19864908 | 0.001587302 | 0.09493042 |
| chr1-192982179-192982378 | 1.0000  | TRUE      | 18.420681    | 0.03513680  | 0.01540755  | 0.0007102014 | 0.03584700 | 0.000000000 | 0.01540755 |
| chr11-6423143-6426269    | 1.0000  | TRUE      | 18.420681    | -0.66906351 | -0.36049418 | 0.6941726804 | 0.02510916 | 0.371428571 | 0.01093439 |
| chr6-7263418-7263961     | 0.9998  | TRUE      | 8.516943     | 0.09523730  | 0.04324056  | 0.0015220228 | 0.09675932 | 0.000000000 | 0.04324056 |
| chr1-161524733-161525188 | 0.9998  | TRUE      | 8.516943     | 0.08392841  | 0.03867115  | 0.0034062401 | 0.08733466 | 0.001587302 | 0.04025845 |
| chr1-151912202-151912599 | 0.9998  | TRUE      | 8.516943     | 0.05168253  | 0.02186879  | 0.0010064457 | 0.05268898 | 0.000000000 | 0.02186879 |

A data.frame: 6 × 9

    DefaultAssay(pbmc) <- 'peaks'

    Idents(pbmc) <- pbmc[["predicted.labels"]][,1]

    head(Idents(pbmc))

AAACGAAAGAGCGAAA-1
Dendritic cell

AAACGAAAGAGTTTGA-1
CD14+ Monocytes

AAACGAAAGCGAGCTA-1
NK cell

AAACGAAAGTGCTGAG-1
CD16+ Monocytes

AAACGAAGTCAGGCTC-1
CD4 Memory

AAACGAAGTGCCCGAT-1
CD14+ Monocytes

**Levels**:

1.  'Dendritic cell'
2.  'CD14+ Monocytes'
3.  'NK cell'
4.  'CD16+ Monocytes'
5.  'CD4 Memory'
6.  'CD4 Naive'
7.  'Double negative T cell'
8.  'Platelets'
9.  'CD8 Naive'
10. 'CD8 effector'
11. 'B cell progenitor'
12. 'pDC'
13. 'pre-B cell'

<!-- -->

    plot1 <- VlnPlot(
      object = pbmc,
      features = rownames(DA)[1],
      idents = c("CD4 Naive","CD14+ Monocytes")
    )

    plot2 <- FeaturePlot(
      object = pbmc,
      features = rownames(DA)[1],
    )

    plot1 | plot2

[![../../../\_images/8d6f80428256c5aa258388bee591ac60c7c2db407bc6273fe90c0a7a9aff4386.png](https://docs.scvi-tools.org/en/stable/_images/8d6f80428256c5aa258388bee591ac60c7c2db407bc6273fe90c0a7a9aff4386.png)](https://docs.scvi-tools.org/en/stable/_images/8d6f80428256c5aa258388bee591ac60c7c2db407bc6273fe90c0a7a9aff4386.png)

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
     [1] future_1.67.0             biovizBase_1.50.0
     [3] hdf5r_1.3.12              sceasy_0.0.7
     [5] reticulate_1.44.0         patchwork_1.3.2
     [7] ggplot2_4.0.0             EnsDb.Hsapiens.v75_2.99.0
     [9] ensembldb_2.26.0          AnnotationFilter_1.26.0
    [11] GenomicFeatures_1.54.4    AnnotationDbi_1.64.1
    [13] Biobase_2.62.0            GenomicRanges_1.54.1
    [15] GenomeInfoDb_1.38.8       IRanges_2.36.0
    [17] S4Vectors_0.40.2          BiocGenerics_0.48.1
    [19] Seurat_5.3.1              SeuratObject_5.2.0
    [21] sp_2.2-0                  Signac_1.16.0
