# Tutorials

> Source: https://docs.scvi-tools.org/en/stable/tutorials/index.html

# Tutorials

The easiest way to get familiar with scvi-tools is to follow along with our tutorials. Many are also designed to work seamlessly in Google Colab, a free cloud computing platform. Tutorials by default work with the latest installable version of scvi-tools. To view older tutorials, change the documentation version using the tab at the bottom of the left sidebar.

Note

For questions about using scvi-tools, or broader questions about modeling data, please use our [forum](https://discourse.scverse.org/). Checkout the [ecosystem](https://scvi-tools.org/ecosystem) for additional models powered by scvi-tools.

------------------------------------------------------------------------

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/harmonization.html)

#### Atlas-level integration of lung data

Perform integration of multiple scRNA-seq datasets both with and without cell type annotation (scVI and scANVI)

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/MrVI_tutorial.html)

#### MrVI Quick Start Tutorial

Analyze multi-sample scRNA-seq data with MrVI

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scanvi_fix.html)

#### Benchmarking the scANVI fix

Compare scANVI to other models following a bug fix in scvi-tools 1.1.0

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/seed_labeling.html)

#### Seed labeling with scANVI

Create seed labels and transfer cell type annotations to an entire dataset

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/tabula_muris.html)

#### Integration and label transfer with Tabula Muris

Perform de novo integration of a labeled reference dataset with an unlabeled query dataset (label transfer)

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scVI_DE_worm.html)

#### Differential expression on C. elegans data

Perform DE analysis on C. elegans data with scVI to quantify differences in gene expression between groups of cells

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/cellassign_tutorial.html)

#### Annotation with CellAssign

Use CellAssign to assign cell types using only knowledge of marker genes

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/contrastiveVI_tutorial.html)

#### Isolating perturbation-induced variations with contrastiveVI

Use contrastiveVI to isolate perturbation-induced variation in Perturb-seq data

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/linear_decoder.html)

#### Linearly decoded VAE

Fit an LDVAE model to scRNA-seq data and interpret how genes are linked to latent variables of cells

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/amortized_lda.html)

#### Topic Modeling with Amortized LDA

Run the amortized Latent Dirichlet Allocation model in scvi-tools to learn topics of an scRNA-seq dataset

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/AutoZI_tutorial.html)

#### Identification of zero-inflated genes

Use the AutoZI model to enable gene-specific treatment of zero-inflation

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/sysVI.html)

#### Integration of scRNA-seq data with substantial batch effects using sysVI

Integrate scRNA-seq datasets with substantial batch effects.

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/DRVI_pipeline.html)

#### Disentangled representation learning with DRVI

Learn an interpretable, disentangled representation of scRNA-seq data with DRVI and link latent dimensions to genes.

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/decipher_tutorial.html)

#### Decipher Quick Start Tutorial

Use Decipher to jointly analyze samples from distinct conditions.

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/velovi.html)

#### Variational inference for RNA velocity with VeloVI

Use VeloVI to estimate RNA velocity.

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/JointEmbeddingSCVI_tutorial.html)

#### Improving embeddings for low-count cells with JointEmbeddingSCVI

Use JointEmbeddingSCVI for improving SCVI for low-count cells through self-supervised augmentation

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/Tahoe100_mrVI.html)

#### MrVI analysis over Tahoe100M cells dataset

Analyze Tahoe100M cells dataset with MrVI in PyTorch

scRNA-seq

[](https://pertpy.readthedocs.io/en/stable/tutorials/notebooks/scgen_perturbation_prediction.html)

#### scGen: Perturbation Response Prediction

Use scGen (pertpy) to predict single-cell perturbation responses on Kang et al. 2018, holding out stimulated CD4 T cells and evaluating predictions against the real held-out cells

scRNA-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/PeakVI.html)

#### PeakVI: Analyzing scATACseq data

Go through the PeakVI workflow to analyze a scATAC-seq dataset

ATAC-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/PoissonVI.html)

#### PoissonVI: Analyzing quantitative scATAC-seq fragment counts

Go through the PoissonVI workflow to analyze scATAC-seq data using quantitative fragment counts

ATAC-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/scbasset.html)

#### ScBasset: Analyzing scATACseq data

Go through the scBasset workflow to analyze a scATAC-seq dataset

ATAC-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/atac/scbasset_batch.html)

#### scBasset: Batch correction of scATACseq data

Use scBasset to integrate data across several samples

ATAC-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scbs/MethylVI_batch.html)

#### Integrating single-cell methylation data from different scBS-seq experiments with methylVI

Correct batch effects in across different scBS-seq experiments with methylVI

scBS-seq

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalVI.html)

#### CITE-seq analysis with totalVI

Go through the totalVI workflow to analyze CITE-seq datasets

Multimodal

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/scarches_scvi_tools.html)

#### Reference mapping with SCVI-Tools

Map cells from a query dataset to the latent space of a reference dataset with the scArches method

Multimodal

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalVI_reference_mapping.html)

#### CITE-seq reference mapping with totalVI

Use totalVI to train a reference model and map CITE-seq query data

Multimodal

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/cite_scrna_integration_w_totalVI.html)

#### Integration of CITE-seq and scRNA-seq data

Use totalVI to integrate CITE-seq and scRNA-seq datasets

Multimodal

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/MultiVI_tutorial.html)

#### Joint analysis of paired and unpaired multiomic data with MultiVI

Go through the MultiVI workflow to perform joint analysis of paired and unpaired multi omic data

Multimodal

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/totalanvi.html)

#### Comparing integration metrics using scib-metrics package

Use TotalANVI to perform semi-supervised analysis of CITE-seq data, leveraging partial cell type annotations for label prediction, protein imputation, and differential abundance

Multimodal

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/DiagVI_spatial_proteomics.html)

#### DiagVI: Integration of scRNA-seq and Spatial Proteomics

Perform integration of spatial proteomics and single-cell transcriptomics data with DiagVI

Multimodal

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/DiagVI_spatial_transcriptomics.html)

#### DiagVI: Integration of scRNA-seq and Spatial Transcriptomics

Perform integration of spatial and single-cell transcriptomics data with DiagVI

Multimodal

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/resolVI_tutorial.html)

#### resolVI: Correcting Noise and Bias in Spatial Transcriptomics

Use resolVI to correct cellular-resolved spatial transcriptomics data.

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/scVIVA_tutorial.html)

#### scVIVA: Representing Cells and Their Spatial Environment

Stratify spatial transcriptomics data into niche-aware cell states with scVIVA

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/DestVI_tutorial.html)

#### DestVI: Multi-Resolution Deconvolution of Spatial Transcriptomics

Perform multi-resolution analysis on spatial transcriptomics data with DestVI

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/gimvi_tutorial.html)

#### gimVI: Imputing Missing Spatial Genes

Use gimVI to impute missing genes in spatial data

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/tangram_scvi_tools.html)

#### Tangram: Mapping Single Cells onto Spatial Data

Use Tangram to map spatial transcriptomics data

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/stereoscope_heart_LV_tutorial.html)

#### Stereoscope: Deconvolving Spatial Heart Data

Go through the Stereoscope workflow to map single-cell data

Spatial transcriptomics

[](https://scviva-tools.readthedocs.io/en/latest/tutorials/cell2location_lymph_node_spatial_tutorial.html)

#### Cell2location: Mapping Cell Types to Spatial Data

Spatially map lymph node cell types using Cell2location

Spatial transcriptomics

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_batch_correction_tutorial.html)

#### Quick start tutorial for CytoVI

Correct batch effects in cytometry data experiments with cytoVI

Cytometry

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_advanced_tutorial.html)

#### Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

Perform multi-panel integration and downstream advanced analysis with CytoVI

Cytometry

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_intro_and_download.html)

#### Using scvi-hub to download pretrained scvi-tools models

Learn how to use Hugging Face and scvi-hub to download pretrained scvi-tools models

Model hub

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/scvi_hub_upload_and_large_files.html)

#### Using scvi-hub to upload pretrained scvi-tools models

Learn how to upload pretrained scvi-tools models to Hugging Face

Model hub

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/cellxgene_census_model.html)

#### Use pretrained models of scVI-hub for CELLxGENE

Perform analysis of a CELLxGENE dataset using a pretrained model from scVI-hub

Model hub

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/query_hlca_knn.html)

#### Querying the Human Lung Cell Atlas

Use scANVI, scArches, and scvi-hub to query the Human Lung Cell Atlas

Model hub

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/Tahoe100.html)

#### Use pretrained models of scVI-hub for Tahoe100M

Query pre-trained SCVI model that was trained over Tahoe100M cells dataset and stored on hub

Model hub

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/quick_start/data_loading.html)

#### Data loading and preparation

Load, preprocess, and register data for use with scvi-tools

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/quick_start/api_overview.html)

#### Introduction to scvi-tools

Go through the typical steps of an scvi-tools workflow

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/preprocessing.html)

#### Preprocessing datasets for analysis with scvi-tools

Learn how to preprocess various types of data for use with scvi-tools models.

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/autotune_scvi.html)

#### Model hyperparameter tuning with scVI

Automatically find optimal set of hyperparameters using autotune.

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/minification.html)

#### Minification

Minify a dataset by replacing count data with the model’s estimated parameters of the latent posterior distribution

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/interpretability.html)

#### Using SHAP values and IntegratedGradients for cell type classification interpretability

Use integrated gradient or SHAP values for model explainability

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/multiGPU.html)

#### Train a scVI model using multiGPU

Example of how to train an SCVI model using multi GPU settings

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/VIVS_niche_gene_selection.html)

#### VIVS: identifying genes that depend on the cellular niche

Identify genes conditionally dependent on niche composition or another response using VIVS’s conditional randomization test.

Common Modelling Use Cases

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/python_in_R.html)

#### Using Python in R with \`reticulate\`

Perform basic Python operations in an R environment

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/api_overview_in_R.html)

#### Introduction to scvi-tools in R

Go through the typical steps of an scvi-tools workflow in R

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/scvi_in_R.html)

#### Integrating datasets with scVI in R

Use basic scvi-tools functionality in R including integration of datasets

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/totalvi_in_R.html)

#### CITE-seq analysis in R

Use scvi-tools functionality in R to analyze CITE-seq data

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/peakvi_in_R.html)

#### ATAC-seq analysis in R

Use scvi-tools functionality in R to analyze scATAC-seq data

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/r/DestVI_in_R.html)

#### Multi-resolution deconvolution of spatial transcriptomics in R

Use scvi-tools functionality in R to analyze spatial transcriptomics datasets

R Tutorials

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/data_tutorial.html)

#### Data handling in scvi-tools

Learn about how data is handled in scvi-tools

Development

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/module_user_guide.html)

#### Constructing a probabilistic module

Implement a novel statistical method for single-cell omics data as a module

Development

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/model_user_guide.html)

#### Constructing a high-level model

Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects

Development

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/tiledb.html)

#### Train a scVI model using Census data

Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data.

Custom Data Loaders

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/lamin.html)

#### Train a scVI model using Lamin

Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata’s.

Custom Data Loaders

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/ann_collection.html)

#### Train a scVI model using Anncollection dataloader wrapper

Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata’s.

Custom Data Loaders

[](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/api_overview_annbatch.html)

#### Introduction to scvi-tools with Annbatch and Rapids-singlecell

Use annbatch for AnnData-native disk-backed training with scvi-tools models.

Custom Data Loaders
