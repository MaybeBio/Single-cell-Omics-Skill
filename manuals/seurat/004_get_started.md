# Getting Started with Seurat

> Source: https://satijalab.org/seurat/articles/get_started.html

Source: [vignettes/get_started.Rmd](https://github.com/satijalab/seurat/blob/HEAD/vignettes/get_started.Rmd) `get_started.Rmd`

These tutorials and analysis walkthroughs introduce common workflows in Seurat.

- *You can refer to the documentation for Seurat functions [here](/seurat/reference/).*
- *For vignettes from Seurat \<= v4, see the [archive](/seurat/articles/archive).*

## Core workflows

For new users, we suggest starting with a guided walkthrough of a dataset of 2,700 peripheral blood mononuclear cells (PBMCs) made publicly available by 10X Genomics. This tutorial implements the major components of a standard unsupervised clustering workflow including QC and data filtration, calculation of high-variance genes, dimensional reduction, graph-based clustering, and the identification of cluster markers.

#### [PBMC 3K guided tutorial](/seurat/articles/pbmc3k_tutorial)

![](https://satijalab.org/seurat/articles/assets/pbmc3k_umap.jpg)

A basic overview of Seurat that includes an introduction to common analytical workflows.

[GO: PBMC 3K guided tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial)

#### [Introduction to multimodal analysis](/seurat/articles/multimodal_vignette)

![](https://satijalab.org/seurat/articles/assets/citeseq_plot.jpg)

An introduction to working with multimodal datasets in Seurat.

[GO: Introduction to multimodal analysis](https://satijalab.org/seurat/articles/multimodal_vignette)

#### [Data visualization](/seurat/articles/visualization_vignette)

![](https://satijalab.org/seurat/articles/assets/visualization_vignette.jpg)

An overview of the visualization capabilities within Seurat.

[GO: Data visualization](https://satijalab.org/seurat/articles/visualization_vignette)

#### [Normalization with SCTransform](/seurat/articles/sctransform_vignette)

![](https://satijalab.org/seurat/articles/assets/sctransform_v2_new.png)

Normalize scRNA-seq data and identify variable features with SCTransform.

[GO: Normalization with SCTransform](https://satijalab.org/seurat/articles/sctransform_vignette)

#### [Essential commands](/seurat/articles/essential_commands)

![](https://satijalab.org/seurat/articles/assets/commands.png)

Reference list of commonly used commands to store, access, explore, and analyze datasets.

[GO: Essential commands](https://satijalab.org/seurat/articles/essential_commands)

## Seurat v6 ![](https://satijalab.org/seurat/articles/assets/new_icon.png)

We highlight the new features and improvements introduced in Seurat v6.

#### [Sample-level analysis with scSLIDE](/seurat/articles/scslide_vignette)

![](https://satijalab.org/seurat/articles/assets/scslide_1.png)

Analyze differences between samples with scSLIDE using in-memory COVID-19 data and a large on-disk Alzheimer's disease dataset.

[GO: Sample-level analysis with scSLIDE](https://satijalab.org/seurat/articles/scslide_vignette)

#### [Analyzing perturbation responses with RNA fingerprinting](/seurat/articles/rna_fingerprinting)

![](https://satijalab.org/seurat/articles/assets/lic_2025.png)

Learn perturbation fingerprints, map query cells, and use a precomputed Genome-Wide Perturb-seq reference.

[GO: Analyzing perturbation responses with RNA fingerprinting](https://satijalab.org/seurat/articles/rna_fingerprinting)

#### [Cell type annotation with Pan-human Azimuth](/seurat/articles/intro_azimuthapi_vignette)

![](https://satijalab.org/seurat/articles/assets/pha_image.png)

Annotate cell types with Pan-human Azimuth and explore predictions, confidence scores, and embeddings.

[GO: Cell type annotation with Pan-human Azimuth](https://satijalab.org/seurat/articles/intro_azimuthapi_vignette)

## Data integration

We provide methods for integrated analysis of single-cell datasets generated across different conditions, technologies, or species.

#### [Introduction to scRNA-seq integration](/seurat/articles/integration_introduction)

![](https://satijalab.org/seurat/articles/assets/pbmc_alignment.jpg)

An introduction to integrating scRNA-seq datasets in order to identify and compare shared cell types across experiments.

[GO: Introduction to scRNA-seq integration](https://satijalab.org/seurat/articles/integration_introduction)

#### [Comparing scRNA-seq integration methods](/seurat/articles/integration)

![](https://satijalab.org/seurat/articles/assets/integration.jpg)

Integrate scRNA-seq datasets using a variety of computational methods.

[GO: Comparing scRNA-seq integration methods](https://satijalab.org/seurat/articles/integration)

#### [Reference mapping and cell type annotation](/seurat/articles/integration_mapping)

![](https://satijalab.org/seurat/articles/assets/anchorsb_2018.png)

Learn how to map a query scRNA-seq dataset onto a reference in order to automate the annotation and visualization of query cells.

[GO: Reference mapping and cell type annotation](https://satijalab.org/seurat/articles/integration_mapping)

## Multimodal analysis

We also implement a suite of statistical methods for analyzing multimodal single-cell data. These include methods to integrate modalities that are simultaneously measured in the same cells, modalities that are measured in different cells, and techniques to analyze pooled CRISPR screens.

#### [Bridge integration with dictionary learning](/seurat/articles/integration_bridge)

![](https://satijalab.org/seurat/articles/assets/bridge_integration.png)

Map scATAC-seq onto an scRNA-seq reference using a multi-omic bridge dataset in Seurat v5.

[GO: Bridge integration with dictionary learning](https://satijalab.org/seurat/articles/integration_bridge)

#### [Weighted nearest neighbor analysis](/seurat/articles/weighted_nearest_neighbor_analysis)

![](https://satijalab.org/seurat/articles/assets/weighted_nearest_neighbor_analysis.jpg)

Analyze multimodal single-cell data with weighted nearest neighbor analysis.

[GO: Weighted nearest neighbor analysis](https://satijalab.org/seurat/articles/weighted_nearest_neighbor_analysis)

#### [Integrating scRNA-seq and scATAC-seq data](/seurat/articles/atacseq_integration_vignette)

![](https://satijalab.org/seurat/articles/assets/atacseq_integration_vignette.jpg)

Annotate, visualize, and interpret an scATAC-seq experiment using scRNA-seq data from the same biological system.

[GO: Integrating scRNA-seq and scATAC-seq data](https://satijalab.org/seurat/articles/atacseq_integration_vignette)

#### [Multimodal reference mapping](/seurat/articles/multimodal_reference_mapping)

![](https://satijalab.org/seurat/articles/assets/multimodal_reference_mapping.jpg)

Analyze query data in the context of multimodal reference atlases.

[GO: Multimodal reference mapping](https://satijalab.org/seurat/articles/multimodal_reference_mapping)

#### [Perturbation analysis with Mixscape](/seurat/articles/mixscape_vignette)

![](https://satijalab.org/seurat/articles/assets/mixscape_vignette.jpg)

Explore new methods to analyze pooled single-cell perturbation screens.

[GO: Perturbation analysis with Mixscape](https://satijalab.org/seurat/articles/mixscape_vignette)

## Large datasets

Seurat supports analysis of datasets with millions of cells without loading the full datasets into memory. Sketch-based workflows analyze a representative subset of cells in memory, while the full dataset remains on disk. The [BPCells R package](https://bnprks.github.io/BPCells/) (Greenleaf Lab) provides efficient storage and analysis of on-disk data.

The vignettes below demonstrate sketch-based clustering and integration, reference mapping, and working with BPCells.

#### [Sketch-based analysis](/seurat/articles/sketch_analysis)

![](https://satijalab.org/seurat/articles/assets/sketch_1p3.png)

Analyze a 1.3 million cell mouse brain dataset using on-disk capabilities powered by BPCells.

[GO: Sketch-based analysis](https://satijalab.org/seurat/articles/sketch_analysis)

#### [Sketch integration of 1 million cells](/seurat/articles/parsebio_sketch_integration)

![](https://satijalab.org/seurat/articles/assets/sketch.png)

Perform sketch integration on a large dataset from Parse Biosciences.

[GO: Sketch integration of 1 million cells](https://satijalab.org/seurat/articles/parsebio_sketch_integration)

#### [Mapping COVID-19 PBMCs to a healthy reference](/seurat/articles/covid_sctmapping)

![](https://satijalab.org/seurat/articles/assets/COVID_SCTMapping.png)

Map PBMC datasets from COVID-19 patients to a healthy PBMC reference.

[GO: Mapping COVID-19 PBMCs to a healthy reference](https://satijalab.org/seurat/articles/covid_sctmapping)

#### [On-disk analysis with BPCells](/seurat/articles/bpcells_interaction_vignette)

![](https://satijalab.org/seurat/articles/assets/bpcells.png)

Load and save large on-disk matrices using BPCells.

[GO: On-disk analysis with BPCells](https://satijalab.org/seurat/articles/bpcells_interaction_vignette)

## Spatial analysis

We provide support for the analysis of data from different spatial technologies, including sequencing-based and imaging-based methods.

#### [Imaging-based spatial analysis](/seurat/articles/spatial_vignette_2)

![](https://satijalab.org/seurat/articles/assets/spatial_vignette_2.jpg)

Learn to explore spatially-resolved data from multiplexed imaging technologies, including MERSCOPE, Xenium, CosMx SMI, and CODEX.

[GO: Imaging-based spatial analysis](https://satijalab.org/seurat/articles/spatial_vignette_2)

#### [Sequencing-based spatial analysis](/seurat/articles/spatial_vignette)

![](https://satijalab.org/seurat/articles/assets/spatial_vignette_ttr.png)

Learn to explore spatially-resolved transcriptomic data with examples from 10x Visium and Slide-seq v2.

[GO: Sequencing-based spatial analysis](https://satijalab.org/seurat/articles/spatial_vignette)

#### [Visium HD analysis (binned data)](/seurat/articles/visiumhd_analysis_vignette)

![](https://satijalab.org/seurat/articles/assets/spatial_vignette_hd.png)

Learn to explore spatially-resolved transcriptomic data in high-definition from 10x Visium HD.

[GO: Visium HD analysis (binned data)](https://satijalab.org/seurat/articles/visiumhd_analysis_vignette)

#### [Visium HD analysis (cell segmentations)](/seurat/articles/visiumhd_analysis_cell_segmentations)

![](https://satijalab.org/seurat/articles/assets/visium_hd_cell_segm.png)

Learn to explore spatially-resolved transcriptomic data at the single-cell level from 10x Visium HD.

[GO: Visium HD analysis (cell segmentations)](https://satijalab.org/seurat/articles/visiumhd_analysis_cell_segmentations)

#### [Loading and visualizing 10x Atera data](/seurat/articles/atera_tutorial)

![](https://satijalab.org/seurat/articles/assets/atera_tissue_clustered.png)

Load and visualize 10x Atera data in Seurat.

[GO: Loading and visualizing 10x Atera data](https://satijalab.org/seurat/articles/atera_tutorial)

## Additional workflows

The vignettes below feature other commonly used functionality in Seurat, addressing questions that we frequently receive from users.

#### [Cell-cycle scoring and regression](/seurat/articles/cell_cycle_vignette)

![](https://satijalab.org/seurat/articles/assets/cell_cycle_vignette.jpg)

Mitigate the effects of cell cycle heterogeneity by computing cell cycle phase scores based on marker genes.

[GO: Cell-cycle scoring and regression](https://satijalab.org/seurat/articles/cell_cycle_vignette)

#### [Differential expression and pseudobulk analysis](/seurat/articles/de_vignette)

![](https://satijalab.org/seurat/articles/assets/de_vignette.png)

Perform differential expression (DE) testing in Seurat using a number of frameworks.

[GO: Differential expression and pseudobulk analysis](https://satijalab.org/seurat/articles/de_vignette)

#### [Demultiplexing with cell hashing](/seurat/articles/hashing_vignette)

![](https://satijalab.org/seurat/articles/assets/hashing_vignette.png)

Learn how to work with data produced with Cell Hashing.

[GO: Demultiplexing with cell hashing](https://satijalab.org/seurat/articles/hashing_vignette)

## SeuratWrappers

In order to facilitate the use of community tools with Seurat, we provide the SeuratWrappers package, which contains code to run other analysis tools on Seurat objects. We encourage package developers interested in interfacing with Seurat to check out our contributor guide [here](https://github.com/satijalab/seurat.wrappers/wiki/Submission-Process).

| Package  | Vignette                                                                                                                                                                                                      | Reference                                                                                                                                     | Source                                                                                                                                                                          |
|:---------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| alevin   | [Import alevin counts into Seurat](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/alevin.html)                                  | [Srivastava et. al., Genome Biology 2019](https://doi.org/10.1186/s13059-019-1670-y)                         | [https://github.com/k3yavi/alevin-Rtools](https://github.com/k3yavi/alevin-Rtools)                                                             |
| ALRA     | [Zero-preserving imputation with ALRA](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/alra.html)                               | [Linderman et al, bioRxiv 2018](https://doi.org/10.1101/397588)                                              | [https://github.com/KlugerLab/ALRA](https://github.com/KlugerLab/ALRA)                                                                         |
| CoGAPS   | [Running CoGAPS on Seurat Objects](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/cogaps.html)                                  | [Stein-O’Brien et al, Cell Systems 2019](https://doi.org/10.1016/j.cels.2019.04.004)                         | [https://www.bioconductor.org/packages/release/bioc/html/CoGAPS.html](https://www.bioconductor.org/packages/release/bioc/html/CoGAPS.html)     |
| Conos    | [Integration of datasets using Conos](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/conos.html)                               | [Barkas et al, Nature Methods 2019](https://doi.org/10.1038/s41592-019-0466-z)                               | [https://github.com/hms-dbmi/conos](https://github.com/hms-dbmi/conos)                                                                         |
| fastMNN  | [Running fastMNN on Seurat Objects](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/fast_mnn.html)                              | [Haghverdi et al, Nature Biotechnology 2018](https://doi.org/10.1038/nbt.4091)                               | [https://bioconductor.org/packages/release/bioc/html/scran.html](https://bioconductor.org/packages/release/bioc/html/scran.html)               |
| glmpca   | [Running GLM-PCA on a Seurat Object](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/glmpca.html)                                | [Townes et al, Genome Biology 2019](https://doi.org/10.1186/s13059-019-1861-6)                               | [https://github.com/willtownes/glmpca](https://github.com/willtownes/glmpca)                                                                   |
| Harmony  | [Integration of datasets using Harmony](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/harmony.html)                           | [Korsunsky et al, Nature Methods 2019](https://doi.org/10.1038/s41592-019-0619-0)                            | [https://github.com/immunogenomics/harmony](https://github.com/immunogenomics/harmony)                                                         |
| LIGER    | [Integrating Seurat objects using LIGER](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/liger.html)                            | [Welch et al, Cell 2019](https://doi.org/10.1016/j.cell.2019.05.006)                                         | [https://github.com/MacoskoLab/liger](https://github.com/MacoskoLab/liger)                                                                     |
| Monocle3 | [Calculating Trajectories with Monocle 3 and Seurat](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/monocle3.html)              | [Cao et al, Nature 2019](https://doi.org/10.1038/s41586-019-0969-x)                                          | [https://cole-trapnell-lab.github.io/monocle3](https://cole-trapnell-lab.github.io/monocle3)                                                   |
| Nebulosa | [Visualization of gene expression with Nebulosa](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/nebulosa.html)                  | [Jose Alquicira-Hernandez and Joseph E. Powell, Under Review](https://github.com/powellgenomicslab/Nebulosa) | [https://github.com/powellgenomicslab/Nebulosa](https://github.com/powellgenomicslab/Nebulosa)                                                 |
| schex    | [Using schex with Seurat](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/schex.html)                                           | [Freytag, R package 2019](https://doi.org/0.1242/dev.173807)                                                 | [https://github.com/SaskiaFreytag/schex](https://github.com/SaskiaFreytag/schex)                                                               |
| scVelo   | [Estimating RNA Velocity using Seurat and scVelo](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/scvelo.html)                   | [Bergen et al, bioRxiv 2019](https://doi.org/10.1101/820936)                                                 | [https://scvelo.readthedocs.io/](https://scvelo.readthedocs.io/)                                                                               |
| Velocity | [Estimating RNA Velocity using Seurat](https://htmlpreview.github.io/?https://github.com/satijalab/seurat.wrappers/blob/master/docs/velocity.html)                           | [La Manno et al, Nature 2018](10.1038/s41586-018-0414-6)                                                                                      | [https://velocyto.org](https://velocyto.org)                                                                                                   |
| CIPR     | [Using CIPR with human PBMC data](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/cipr.html)                                     | [Ekiz et. al., BMC Bioinformatics 2020](https://doi.org/10.1186/s12859-020-3538-2)                           | [https://github.com/atakanekiz/CIPR-Package](https://github.com/atakanekiz/CIPR-Package)                                                       |
| miQC     | [Running miQC on Seurat objects](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/miQC.html)                                      | [Hippen et. al., bioRxiv 2021](https://www.biorxiv.org/content/10.1101/2021.03.03.433798v1)                  | [https://github.com/greenelab/miQC](https://github.com/greenelab/miQC)                                                                         |
| tricycle | [Running estimate_cycle_position from tricycle on Seurat Objects](http://htmlpreview.github.io/?https://github.com/satijalab/seurat-wrappers/blob/master/docs/tricycle.html) | [Zheng et. al., bioRxiv 2021](https://doi.org/10.1101/2021.04.06.438463)                                     | [https://www.bioconductor.org/packages/release/bioc/html/tricycle.html](https://www.bioconductor.org/packages/release/bioc/html/tricycle.html) |
