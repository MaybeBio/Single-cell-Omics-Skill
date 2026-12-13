# Use pretrained models of scVI-hub for CELLxGENE

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/hub/cellxgene_census_model.html

# Use pretrained models of scVI-hub for CELLxGENE

This notebook was contributed by Can Ergen and Martin Kim.

Original article: `Scvi-hub: an actionable repository for model-driven single cell analysis`

https://www.biorxiv.org/content/10.1101/2024.03.01.582887

The anndata object we’re using here is a subset of the full CELLxGENE census data. Use: s3://cellxgene-contrib-public/models/scvi/2024-02-12/mus_musculus/adata_minified.h5ad

**Steps performed**:

1.  Loading the minified data from AWS

2.  Setting up minified model with minified data

3.  Visualize the latent space

4.  Perform differential expression and visualize with interactive volcano plot and heatmap using Plotly

This notebook was designed to be run in Google Colab.

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    !pip install --quiet cellxgene-census
    !pip install --quiet pybiomart
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip
    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip
    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

    import os
    import tempfile

    import botocore
    import cellxgene_census
    import numpy as np
    import plotnine as p9
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch
    from scvi.hub import HubModel

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.2

Note

You can modify `save_dir` below to change where the data files for this tutorial are saved.

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

We download a toy example here (all cells from the spinal cord). To download the full census use backup_url: https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/homo_sapiens/adata_minified.h5ad. Expect that the download of the full census takes ~30 minutes with a high bandwidth internet connection.

We share models for mouse at https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/mus_musculus (same folder structure).

    adata_path = os.path.join(save_dir.name, "adata-spinal-cord-minified.h5ad")

    adata = sc.read(
        adata_path,
        backup_url="https://cellxgene-contrib-public.s3.amazonaws.com/models/scvi/2024-02-12/homo_sapiens/adata-spinal-cord-minified.h5ad",
    )

    model = HubModel.pull_from_s3(
        s3_bucket="cellxgene-contrib-public",
        s3_path="models/scvi/2024-02-12/homo_sapiens/modelhub",
        pull_anndata=False,
        config=botocore.config.Config(signature_version=botocore.UNSIGNED),
    )

    adata, model

    HubModel with:
    local_dir: /tmp/tmpe6r7qpx2
    model loaded? No
    adata loaded? No
    large_training_adata loaded? No
    metadata:
    HubMetadata(scvi_version='1.0.4', anndata_version='0.8.0', model_cls_name='SCVI', training_data_url=None, model_parent_module='scvi.model')
    model_card:

```
-------------------------------------------------------------------------------------------------------------------

license: cc-by-4.0

library_name: scvi-tools

tags:

 • biology
 • genomics
 • single-cell
 • model_cls_name:SCVI
 • scvi_version:1.0.4
 • anndata_version:0.8.0

-------------------------------------------------------------------------------------------------------------------

                                                    Description

SCVI model trained on the homo_sapiens data of the CELLxGENE Discover Census.

                                                 Model properties

Many model properties are in the model tags. Some more are listed below.

model_init_params:

 {

     "n_hidden": 128,

     "n_latent": 50,

     "n_layers": 2,

     "dropout_rate": 0.1,

     "dispersion": "gene",

     "gene_likelihood": "nb",

     "latent_distribution": "normal",

     "encode_covariates": false

 }

model_setup_anndata_args:

 {

     "layer": null,

     "batch_key": "batch",

     "labels_key": null,

     "size_factor_key": null,

     "categorical_covariate_keys": null,

     "continuous_covariate_keys": null

 }

model_summary_stats:

|     Summary Stat Key     |   Value  |

|--------------------------|----------|

|         n_batch          |   6006   |

|         n_cells          | 34544157 |

| n_extra_categorical_covs |    0     |

| n_extra_continuous_covs  |    0     |

|         n_labels         |    1     |

|          n_vars          |  8000    |

model_data_registry:

|   Registry Key    |         scvi-tools Location          |

|-------------------|--------------------------------------|

|         X         |               adata.X                |

|       batch       |       adata.obs['_scvi_batch']       |

|      labels       |      adata.obs['_scvi_labels']       |

model_parent_module: scvi.model

data_is_minified: To be added...

                                                   Training data

This is an optional link to where the training data is stored if it is too large

to host on the huggingface Model hub.

Training data url: N/A

                                                   Training code

This is an optional link to the code used to train the model.

Training code url: N/A

                                                    References

To be added...
```

    (AnnData object with n_obs × n_vars = 117463 × 8000
         obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
         var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
         uns: '_scvi_adata_minify_type', '_scvi_manager_uuid', '_scvi_uuid'
         obsm: '_scvi_latent_qzm', '_scvi_latent_qzv'
         layers: None (.X),
     )

## Setup minified model

Census was trained on all primary cells. We don’t encode covariates so inference and generating latent codes works without retraining on these batches. We have to subset to all training batches. The setup will be optimized in a future version of scvi-tools.

    del adata.uns["_scvi_adata_minify_type"]
    model.load_model(adata=adata[adata.obs["is_primary_data"]].copy())
    census_model = model.model

    INFO     Loading model...
    INFO     File /tmp/tmpe6r7qpx2/model.pt already downloaded

    census_model_all = scvi.model.SCVI.load_query_data(adata, census_model)

For spinal cord less than a half of cells is labeled as primary cells, while the other cells are duplicated from this dataset. census_model_all contains all cells while census_model only contains primary cells.

    adata.obs["is_primary_data"].value_counts()

    is_primary_data
    False    67707
    True     49756
    Name: count, dtype: int64

    census_model.adata, census_model_all.adata

    (AnnData object with n_obs × n_vars = 49756 × 8000
         obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
         var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
         uns: '_scvi_manager_uuid', '_scvi_uuid'
         obsm: '_scvi_latent_qzm', '_scvi_latent_qzv'
         layers: None (.X),
     AnnData object with n_obs × n_vars = 117463 × 8000
         obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch', '_scvi_batch', '_scvi_labels', '_scvi_observed_lib_size'
         var: 'soma_joinid', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs'
         uns: '_scvi_manager_uuid', '_scvi_uuid'
         obsm: '_scvi_latent_qzm', '_scvi_latent_qzv'
         layers: None (.X))

By default scvi-tools loads models as not minified. We set up the model here with minified data, so we minify the model using the respective obsm fields.

    census_model.minify_adata(
        use_latent_qzm_key="_scvi_latent_qzm", use_latent_qzv_key="_scvi_latent_qzv"
    )

    INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
    INFO     Generating sequential column names
    INFO     Generating sequential column names

### Get the latent space and compute UMAP

    sc.pp.neighbors(census_model.adata, n_neighbors=20, use_rep="_scvi_latent_qzm")
    sc.tl.umap(census_model.adata)
    sc.pl.umap(census_model.adata, color=["tissue", "cell_type", "assay", "disease"], ncols=1)

[![../../../\_images/497b59a352509d5771793893b5d06f255cac964596da209e71acedf3bf7a9d62.png](https://docs.scvi-tools.org/en/stable/_images/497b59a352509d5771793893b5d06f255cac964596da209e71acedf3bf7a9d62.png)](https://docs.scvi-tools.org/en/stable/_images/497b59a352509d5771793893b5d06f255cac964596da209e71acedf3bf7a9d62.png)

## Performing Differential Expression in scVI

While we only have access to the minified data, we can still perform downstream analysis using the generative part of the model.

Differential expression (DE) analysis is used to quantify the differences in gene expression across subpopulations of genes. If we have two sets of cells \\A\\ and \\B\\, a DE test is typically used to predict two things for each gene:

1.  Whether the gene’s expression levels are significantly different in the A and B sets of cells.

2.  An effect size that quantifies the strength of the differential expression.

Once trained, scVI can natively perform both of these tasks. Additionally, its differential expression module can account for batch effects and filter DE genes expected to be of little relevance.

### Selecting cell subpopulations to compare

    # let's take a look at abundances of different cell types
    print(
        census_model.adata.obs["cell_type"].value_counts(),
        "\n\n\n\n",
        census_model.adata.obs["tissue"].value_counts(),
    )

    cell_type
    oligodendrocyte                                        20708
    neuron                                                  7831
    astrocyte                                               4449
    oligodendrocyte precursor cell                          3191
    microglial cell                                         1864
    GABAergic neuron                                        1790
    central nervous system macrophage                       1777
    erythroid lineage cell                                  1684
    capillary endothelial cell                               915
    mural cell                                               879
    neutrophil                                               708
    erythroid progenitor cell                                606
    glutamatergic neuron                                     576
    leukocyte                                                542
    endothelial cell of artery                               330
    endothelial cell                                         247
    mesenchymal stem cell                                    238
    cerebellar granule cell                                  236
    macrophage                                               159
    ependymal cell                                           147
    professional antigen presenting cell                     140
    vascular associated smooth muscle cell                   125
    cord blood hematopoietic stem cell                        87
    pericyte                                                  78
    differentiation-committed oligodendrocyte precursor       75
    fibroblast                                                69
    monocyte                                                  54
    dendritic cell                                            52
    B cell                                                    35
    T cell                                                    33
    chondrocyte                                               32
    epithelial cell                                           29
    renal intercalated cell                                   16
    primordial germ cell                                      11
    stromal cell                                              11
    plasma cell                                                8
    Bergmann glial cell                                        7
    alternatively activated macrophage                         4
    cell of skeletal muscle                                    3
    kidney loop of Henle epithelial cell                       3
    embryonic stem cell                                        2
    choroid plexus epithelial cell                             1
    endocrine cell                                             1
    enterocyte                                                 1
    smooth muscle cell                                         1
    stratified epithelial cell                                 1
    Name: count, dtype: int64

     tissue
    spinal cord                          30106
    cervical spinal cord white matter    19650
    Name: count, dtype: int64

scVI provides several options to identify the two populations of interest.

    cell_type = "oligodendrocyte"
    tissue1 = "spinal cord"
    cell_idx1 = np.logical_and(
        census_model.adata.obs["cell_type"] == cell_type,
        census_model.adata.obs["tissue"] == tissue1,
    )
    print(sum(cell_idx1), "cells from tissue", tissue1)

    tissue2 = "cervical spinal cord white matter"
    cell_idx2 = np.logical_and(
        census_model.adata.obs["cell_type"] == cell_type,
        census_model.adata.obs["tissue"] == tissue2,
    )
    print(sum(cell_idx2), "cells of type", tissue2)

    # or equivalently, provide a string of the form "my_celltype_column == 'desired_celltype'"
    # cell_idx1 = "cell_type == 'Ciliated_non_amphid_neuron'"
    # cell_idx2 = "cell_type == 'Intestine'"

    11547 cells from tissue spinal cord
    9161 cells of type cervical spinal cord white matter

### Running DE analyses

A simple DE analysis can then be performed using the following command

    de_change = census_model.differential_expression(
        idx1=cell_idx1, idx2=cell_idx2, all_stats=False, mode="change"
    )

This method returns a pandas DataFrame, where each row corresponds to a gene. The most important columns of this dataframe are the following. **proba_de**, which captures the posterior probability of \\M\_{2, g}\\ that the gene is differentially expressed. Values close to one indicate that the gene is DE; **lfc_mean** and **lfc_median**, respectively denoting the mean and the median of the posterior distribution of \\\beta_g\\. Positive values of the LFC signify that the gene is upregulated in `idx1`; **is_de_fdr_0.05** is `True` when the gene is tagged DE after FDR correction at target level \\\alpha=0.05\\. The target level can be adjusted by specifying `fdr_target` in the `differential_expression` method.

### Volcano plot with p-values

    de_change["log10_pscore"] = np.log10(de_change["proba_not_de"] + 1e-6)
    de_change = de_change.join(census_model.adata.var, how="inner")
    de_change = de_change.loc[np.max(de_change[["scale1", "scale2"]], axis=1) > 1e-4]
    de_change["feature_id"] = de_change.index
    de_change.index = de_change["feature_name"]
    de_change.head(20)

|               | proba_de | proba_not_de | bayes_factor | scale1   | scale2       | pseudocounts | delta | lfc_mean  | lfc_median | lfc_std  | lfc_min    | lfc_max   | is_de_fdr_0.05 | log10_pscore | soma_joinid | feature_name  | feature_length | nnz      | n_measured_obs | feature_id      |
|---------------|----------|--------------|--------------|----------|--------------|--------------|-------|-----------|------------|----------|------------|-----------|----------------|--------------|-------------|---------------|----------------|----------|----------------|-----------------|
| feature_name  |          |              |              |          |              |              |       |           |            |          |            |           |                |              |             |               |                |          |                |                 |
| SOX2          | 1.0      | 0.0          | 18.420681    | 0.000003 | 1.134236e-04 | 5.445409e-08 | 0.25  | -5.054113 | -5.044994  | 0.501231 | -6.912018  | -2.794753 | True           | -6.0         | 25043       | SOX2          | 2512           | 3032247  | 58220612       | ENSG00000181449 |
| SOX2-OT       | 1.0      | 0.0          | 18.420681    | 0.004391 | 7.189553e-07 | 5.445409e-08 | 0.25  | 12.812697 | 12.828041  | 0.838063 | 10.210743  | 17.359011 | True           | -6.0         | 25044       | SOX2-OT       | 31637          | 14163978 | 36686207       | ENSG00000242808 |
| STX16         | 1.0      | 0.0          | 18.420681    | 0.000154 | 6.498519e-05 | 5.445409e-08 | 0.25  | 1.271753  | 1.255208   | 0.319273 | 0.314343   | 2.619697  | True           | -6.0         | 25635       | STX16         | 5099           | 13989471 | 60324836       | ENSG00000124222 |
| IQCJ-SCHIP1   | 1.0      | 0.0          | 18.420681    | 0.000002 | 6.494825e-04 | 5.445409e-08 | 0.25  | -8.606106 | -8.551805  | 1.081577 | -12.080607 | -5.501100 | True           | -6.0         | 10096       | IQCJ-SCHIP1   | 4409           | 6883369  | 37782093       | ENSG00000283154 |
| RWDD3         | 1.0      | 0.0          | 18.420681    | 0.000103 | 9.013797e-06 | 5.445409e-08 | 0.25  | 3.540983  | 3.553060   | 0.340478 | 2.272523   | 4.796844  | True           | -6.0         | 23058       | RWDD3         | 1927           | 6622342  | 58885186       | ENSG00000122481 |
| CTD-2015H6.3  | 1.0      | 0.0          | 18.420681    | 0.000570 | 5.856180e-05 | 5.445409e-08 | 0.25  | 3.202781  | 3.339127   | 0.795464 | 0.356794   | 5.562108  | True           | -6.0         | 38232       | CTD-2015H6.3  | 8625           | 8748109  | 55983454       | ENSG00000249042 |
| PANTR1        | 1.0      | 0.0          | 18.420681    | 0.000211 | 5.572800e-06 | 5.445409e-08 | 0.25  | 5.309223  | 5.301532   | 0.914251 | 2.710850   | 8.378422  | True           | -6.0         | 11839       | PANTR1        | 9231           | 11000299 | 39610997       | ENSG00000233639 |
| MAGI2-AS3     | 1.0      | 0.0          | 18.420681    | 0.000446 | 2.465615e-07 | 5.445409e-08 | 0.25  | 11.031590 | 11.036758  | 0.800948 | 8.675499   | 13.764693 | True           | -6.0         | 12585       | MAGI2-AS3     | 17783          | 10950979 | 36720979       | ENSG00000234456 |
| ZNRD1ASP      | 1.0      | 0.0          | 18.420681    | 0.000163 | 1.123639e-05 | 5.445409e-08 | 0.25  | 3.913466  | 3.838220   | 0.477113 | 2.640691   | 6.034760  | True           | -6.0         | 35910       | ZNRD1ASP      | 17538          | 3957603  | 24120015       | ENSG00000204623 |
| MIR100HG      | 1.0      | 0.0          | 18.420681    | 0.002160 | 2.152191e-05 | 5.445409e-08 | 0.25  | 6.728906  | 6.718662   | 0.531222 | 5.165778   | 10.242229 | True           | -6.0         | 13116       | MIR100HG      | 28649          | 17120360 | 38431486       | ENSG00000255248 |
| MT-RNR1       | 1.0      | 0.0          | 18.420681    | 0.000183 | 1.170589e-07 | 5.445409e-08 | 0.25  | 10.424405 | 10.303230  | 1.961259 | 4.432964   | 17.893314 | True           | -6.0         | 35598       | MT-RNR1       | 954            | 8611979  | 17561517       | ENSG00000211459 |
| MT-RNR2       | 1.0      | 0.0          | 18.420681    | 0.001082 | 3.473199e-07 | 5.445409e-08 | 0.25  | 11.489910 | 11.363192  | 1.953688 | 5.766541   | 18.767132 | True           | -6.0         | 35599       | MT-RNR2       | 1559           | 11372186 | 17561517       | ENSG00000210082 |
| RPS10         | 1.0      | 0.0          | 18.420681    | 0.000156 | 5.741546e-06 | 5.445409e-08 | 0.25  | 4.857013  | 4.909657   | 1.246638 | 0.379655   | 8.764934  | True           | -6.0         | 22445       | RPS10         | 2302           | 26915086 | 58641444       | ENSG00000124614 |
| MRPL45P2      | 1.0      | 0.0          | 18.420681    | 0.000124 | 1.815674e-07 | 5.445409e-08 | 0.25  | 9.534666  | 9.526366   | 0.682352 | 7.392690   | 12.104347 | True           | -6.0         | 35407       | MRPL45P2      | 2098           | 4682153  | 22222526       | ENSG00000228782 |
| AC079610.1    | 1.0      | 0.0          | 18.420681    | 0.000143 | 1.560369e-06 | 5.445409e-08 | 0.25  | 6.612478  | 6.556153   | 0.785745 | 4.207170   | 10.119837 | True           | -6.0         | 45190       | AC079610.1    | 433            | 4469301  | 32099560       | ENSG00000273118 |
| FAHD2CP       | 1.0      | 0.0          | 18.420681    | 0.000206 | 9.075794e-08 | 5.445409e-08 | 0.25  | 11.314196 | 11.306919  | 0.909053 | 6.222446   | 15.008244 | True           | -6.0         | 6448        | FAHD2CP       | 2140           | 3157128  | 24686866       | ENSG00000231584 |
| RP11-13A2.5   | 1.0      | 0.0          | 18.420681    | 0.000215 | 4.373114e-07 | 5.445409e-08 | 0.25  | 9.062001  | 8.993703   | 0.754113 | 6.681648   | 13.768814 | True           | -6.0         | 55800       | RP11-13A2.5   | 3379           | 3128509  | 11181954       | ENSG00000285837 |
| RP11-326E22.2 | 1.0      | 0.0          | 18.420681    | 0.000203 | 5.617816e-07 | 5.445409e-08 | 0.25  | 8.618577  | 8.660233   | 1.056432 | 3.476234   | 11.411213 | True           | -6.0         | 55102       | RP11-326E22.2 | 2597           | 3155057  | 12629433       | ENSG00000285579 |
| RPL17         | 1.0      | 0.0          | 18.420681    | 0.000176 | 5.756230e-06 | 5.445409e-08 | 0.25  | 4.941885  | 4.996217   | 1.098037 | 1.246120   | 8.155087  | True           | -6.0         | 21496       | RPL17         | 2451           | 28351933 | 59434543       | ENSG00000265681 |
| RPL32P3       | 1.0      | 0.0          | 18.420681    | 0.000170 | 1.114423e-07 | 5.445409e-08 | 0.25  | 10.731960 | 10.719827  | 0.731820 | 8.365398   | 13.159431 | True           | -6.0         | 21965       | RPL32P3       | 4504           | 6764181  | 24635964       | ENSG00000251474 |

    gene_annotations = sc.queries.biomart_annotations(
        org="hsapiens",
        attrs=["ensembl_gene_id", "gene_biotype"],
    )

    gene_annotations.index = gene_annotations["ensembl_gene_id"]
    gene_annotation_dict = gene_annotations["gene_biotype"].to_dict()
    de_change["Biotype"] = [
        gene_annotation_dict.pop(i, "Unannotated") for i in de_change["feature_id"]
    ]
    de_change["Biotype"].value_counts()

    Biotype
    protein_coding                        816
    lncRNA                                 69
    transcribed_unprocessed_pseudogene      7
    Unannotated                             4
    Mt_rRNA                                 2
    transcribed_unitary_pseudogene          1
    Name: count, dtype: int64

    (
        p9.ggplot(de_change, p9.aes("lfc_mean", "-log10_pscore", color="Biotype"))
        + p9.geom_point(
            de_change.query("Biotype == 'protein_coding'"), alpha=0.5
        )  # Plot other genes with transparence
        + p9.xlim(-10, 10)  # Set x limits
        + p9.ylim(0, 7)  # Set y limits
        + p9.geom_point(de_change.query("Biotype != 'protein_coding'"))
        + p9.labs(x="LFC mean", y="Significance score (higher is more significant)")
    )

[![../../../\_images/905a065a5ef6a80767acae5aa731ce693e52ff989560289fe95a15ae2cc582e8.png](https://docs.scvi-tools.org/en/stable/_images/905a065a5ef6a80767acae5aa731ce693e52ff989560289fe95a15ae2cc582e8.png)](https://docs.scvi-tools.org/en/stable/_images/905a065a5ef6a80767acae5aa731ce693e52ff989560289fe95a15ae2cc582e8.png)

    upregulated_genes = de_change.loc[
        de_change["lfc_median"] > 0, ["feature_id", "feature_name"]
    ].head(4)

Display generated counts from scVI model

    # store the denoised expression of each gene in .obs so it can be plotted by name
    normalized_expression = census_model.get_normalized_expression(
        gene_list=list(upregulated_genes["feature_id"]), n_samples=10
    )
    for feature_id, feature_name in zip(
        upregulated_genes["feature_id"], upregulated_genes["feature_name"], strict=True
    ):
        census_model.adata.obs[feature_name] = normalized_expression[feature_id].to_numpy()
    sc.pl.umap(
        census_model.adata,
        color=list(upregulated_genes["feature_name"]),
        cmap="viridis",
    )

[![../../../\_images/faa21902fb7002bf3fa896bf9bda86909060da6ea086c284afcddbf4deb85b01.png](https://docs.scvi-tools.org/en/stable/_images/faa21902fb7002bf3fa896bf9bda86909060da6ea086c284afcddbf4deb85b01.png)](https://docs.scvi-tools.org/en/stable/_images/faa21902fb7002bf3fa896bf9bda86909060da6ea086c284afcddbf4deb85b01.png)

## Performing differential expression and yield expression from census

Now we perform DE between each cell type vs all other cells and make a dotplot of the result.

### Performing differential expression

    # here we do a 1-vs-all DE test, which compares each cell type with all others
    # this returns the concatenation of all 1 vs all results, contained in a DataFrame
    change_per_cluster_de = census_model.differential_expression(
        adata=census_model.adata[census_model.adata.obs["assay"] == "10x 3' v3"],
        groupby="cell_type",
        all_stats=False,
        mode="change",
    )

    INFO     Received view of anndata, making copy.
    INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup

    cell_types = (
        adata.obs["cell_type"]
        .value_counts()
        # .loc[lambda x: (x >= 500) & (x.index != "nan")]
        .loc[lambda x: x.index != "nan"]
        .to_frame("n_cells")
    )
    cell_types.loc[:, "associated_test"] = cell_types.index.astype(str) + " vs Rest"

    change_per_cluster_de = change_per_cluster_de.join(census_model.adata.var, how="inner")
    change_per_cluster_de = change_per_cluster_de[
        change_per_cluster_de[["scale1", "scale2"]].max(axis=1) > 1e-4
    ]
    change_per_cluster_de.head(20)

|                 | proba_de | proba_not_de | bayes_factor | scale1   | scale2   | pseudocounts | delta | lfc_mean  | lfc_median | lfc_std  | ... | lfc_max   | is_de_fdr_0.05 | comparison                  | group1              | group2 | soma_joinid | feature_name | feature_length | nnz      | n_measured_obs |
|-----------------|----------|--------------|--------------|----------|----------|--------------|-------|-----------|------------|----------|-----|-----------|----------------|-----------------------------|---------------------|--------|-------------|--------------|----------------|----------|----------------|
| feature_id      |          |              |              |          |          |              |       |           |            |          |     |           |                |                             |                     |        |             |              |                |          |                |
| ENSG00000287544 | 0.9852   | 0.0148       | 4.198217     | 0.000315 | 0.000013 | 3.282595e-07 | 0.25  | 9.740479  | 8.178198   | 4.598839 | ... | 19.442122 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 48757       | RP11-624A4.2 | 6317           | 589676   | 21095338       |
| ENSG00000204929 | 0.9852   | 0.0148       | 4.198217     | 0.000935 | 0.000113 | 3.282595e-07 | 0.25  | 4.648843  | 4.424880   | 2.397946 | ... | 12.236295 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 33810       | AC074391.1   | 12344          | 7205936  | 41750524       |
| ENSG00000151322 | 0.9828   | 0.0172       | 4.045496     | 0.015345 | 0.004521 | 3.282595e-07 | 0.25  | 2.463856  | 1.636012   | 1.891304 | ... | 9.653850  | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 16408       | NPAS3        | 10811          | 20379621 | 61713514       |
| ENSG00000080493 | 0.9806   | 0.0194       | 3.922891     | 0.003834 | 0.000304 | 3.282595e-07 | 0.25  | 6.000161  | 6.913113   | 2.520949 | ... | 10.612680 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 24192       | SLC4A4       | 9153           | 10506365 | 62846587       |
| ENSG00000236790 | 0.9798   | 0.0202       | 3.881665     | 0.002117 | 0.000139 | 3.282595e-07 | 0.25  | 6.793385  | 7.522885   | 2.634558 | ... | 12.064126 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 11388       | LINC00299    | 22322          | 5588941  | 62289901       |
| ENSG00000233639 | 0.9794   | 0.0206       | 3.861649     | 0.000869 | 0.000143 | 3.282595e-07 | 0.25  | 5.068944  | 3.294889   | 3.703216 | ... | 16.439470 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 11839       | PANTR1       | 9231           | 11000299 | 39610997       |
| ENSG00000288560 | 0.9782   | 0.0218       | 3.803804     | 0.000164 | 0.000023 | 3.282595e-07 | 0.25  | 5.715212  | 4.345820   | 4.008573 | ... | 17.111473 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 60533       | RP1-236J16.2 | 1303           | 730034   | 12430934       |
| ENSG00000261404 | 0.9780   | 0.0220       | 3.794467     | 0.000546 | 0.000156 | 3.282595e-07 | 0.25  | 2.346555  | 1.783536   | 1.547680 | ... | 7.007707  | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 33187       | PSMD7-DT     | 7473           | 5476988  | 57001363       |
| ENSG00000145476 | 0.9740   | 0.0260       | 3.623314     | 0.000222 | 0.000098 | 3.282595e-07 | 0.25  | 1.245815  | 1.274139   | 0.476729 | ... | 2.845039  | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 4770        | CYP4V2       | 9767           | 9194672  | 62664775       |
| ENSG00000287292 | 0.9734   | 0.0266       | 3.599884     | 0.001757 | 0.000182 | 3.282595e-07 | 0.25  | 7.840474  | 6.205446   | 4.914511 | ... | 17.608322 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 48727       | RP11-563M4.2 | 4010           | 7893116  | 21167246       |
| ENSG00000091138 | 0.9732   | 0.0268       | 3.592187     | 0.000005 | 0.000298 | 3.282595e-07 | 0.25  | -3.946547 | -2.372245  | 2.787504 | ... | 0.931005  | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 24047       | SLC26A3      | 3382           | 4731736  | 57602392       |
| ENSG00000273118 | 0.9726   | 0.0274       | 3.569430     | 0.000378 | 0.000087 | 3.282595e-07 | 0.25  | 4.628804  | 2.205696   | 3.775254 | ... | 13.565865 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 45190       | AC079610.1   | 433            | 4469301  | 32099560       |
| ENSG00000234377 | 0.9702   | 0.0298       | 3.482994     | 0.006508 | 0.000448 | 3.282595e-07 | 0.25  | 7.354212  | 7.974850   | 2.533520 | ... | 11.993725 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 21043       | OBI1-AS1     | 8790           | 2160307  | 52308922       |
| ENSG00000083067 | 0.9686   | 0.0314       | 3.429044     | 0.016181 | 0.001911 | 3.282595e-07 | 0.25  | 5.884157  | 7.158449   | 3.059792 | ... | 10.897409 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 27473       | TRPM3        | 20015          | 13113971 | 62015147       |
| ENSG00000287158 | 0.9650   | 0.0350       | 3.316780     | 0.000195 | 0.000015 | 3.282595e-07 | 0.25  | 10.102695 | 8.792875   | 4.953799 | ... | 19.080189 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 48527       | RP11-412N9.1 | 3783           | 213855   | 19188243       |
| ENSG00000164089 | 0.9650   | 0.0350       | 3.316780     | 0.001621 | 0.000120 | 3.282595e-07 | 0.25  | 7.452522  | 8.164082   | 2.506123 | ... | 12.503581 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 6310        | ETNPPL       | 2942           | 1046308  | 59653806       |
| ENSG00000116117 | 0.9622   | 0.0378       | 3.236913     | 0.004131 | 0.001084 | 3.282595e-07 | 0.25  | 2.373821  | 2.217510   | 1.362738 | ... | 8.438901  | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 17858       | PARD3B       | 10700          | 10103123 | 62872678       |
| ENSG00000231304 | 0.9612   | 0.0388       | 3.209762     | 0.000431 | 0.000079 | 3.282595e-07 | 0.25  | 4.977765  | 2.858344   | 3.580102 | ... | 13.253565 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 23658       | SGO1-AS1     | 6571           | 3336199  | 39961949       |
| ENSG00000198963 | 0.9586   | 0.0414       | 3.142193     | 0.001042 | 0.000127 | 3.282595e-07 | 0.25  | 4.419441  | 4.746458   | 1.932213 | ... | 10.243074 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 21331       | RORB         | 9621           | 7627352  | 62735387       |
| ENSG00000115380 | 0.9582   | 0.0418       | 3.132160     | 0.001480 | 0.000128 | 3.282595e-07 | 0.25  | 6.995007  | 7.593626   | 2.619064 | ... | 11.504443 | True           | Bergmann glial cell vs Rest | Bergmann glial cell | Rest   | 5822        | EFEMP1       | 3962           | 4325250  | 60128115       |

20 rows × 21 columns

    # This cell extracts list of top 5 upregulated genes for every cell-type
    marker_genes = (
        change_per_cluster_de.reset_index()
        .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
        .groupby("comparison")
        .apply(
            lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
        )  # Select top 5 DE genes per comparison
        .reset_index(drop=True)[["feature_name", "soma_joinid"]]
        .drop_duplicates()
    )

### Download raw counts for these genes from CELLxGENE census

We can download the raw expression only for cells and genes of interest from CELLxGENE census. This drastically improves runtime. It is important to use the same census version used for training the model

    census = cellxgene_census.open_soma(census_version="2023-12-15")

    # This cell extracts list of top 5 upregulated genes for every cell-type
    marker_genes = (
        change_per_cluster_de.reset_index()
        .loc[lambda x: x.comparison.isin(cell_types.associated_test.values)]
        .groupby("comparison")
        .apply(
            lambda x: x.sort_values("lfc_mean", ascending=False).iloc[:5]
        )  # Select top 5 DE genes per comparison
        .reset_index(drop=True)[["feature_name", "soma_joinid"]]
        .drop_duplicates()
    )

    adata = cellxgene_census.get_anndata(
        census=census,
        organism="Homo sapiens",
        var_coords=marker_genes["soma_joinid"].to_list(),
        obs_coords=census_model.adata.obs.loc[
            census_model.adata.obs["assay"] == "10x 3' v3", "soma_joinid"
        ].to_list(),
        column_names={
            "obs": [
                "soma_joinid",
                "dataset_id",
                "assay",
                "cell_type",
                "disease",
                "donor_id",
                "sex",
                "suspension_type",
                "tissue",
                "raw_sum",
                "nnz",
                "raw_mean_nnz",
                "raw_variance_nnz",
                "n_measured_vars",
            ]
        },
    )

#### Confirm results of downloading cells and dotplot

Check that census download yields the same cells

    adata.var.index = adata.var["feature_id"]

    np.all(
        adata.obs["dataset_id"].values
        == census_model.adata.obs.loc[census_model.adata.obs["assay"] == "10x 3' v3", "dataset_id"]
    )

    np.True_

    adata_log = adata[adata.obs.cell_type.isin(cell_types.index.values)].copy()
    sc.pp.normalize_total(adata_log)
    sc.pp.log1p(adata_log)
    sc.pl.dotplot(
        adata_log,
        marker_genes["feature_name"].to_list(),
        groupby="cell_type",
        gene_symbols="feature_name",
        standard_scale="var",
    )

[![../../../\_images/2142c6f9c0325f84f5767efe4822b0f352995cdbd2132d2549b0a4a9df3e63f4.png](https://docs.scvi-tools.org/en/stable/_images/2142c6f9c0325f84f5767efe4822b0f352995cdbd2132d2549b0a4a9df3e63f4.png)](https://docs.scvi-tools.org/en/stable/_images/2142c6f9c0325f84f5767efe4822b0f352995cdbd2132d2549b0a4a9df3e63f4.png)
