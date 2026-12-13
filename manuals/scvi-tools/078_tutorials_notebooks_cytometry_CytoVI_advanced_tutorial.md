# Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_advanced_tutorial.html

# Advanced Tutorial: Multi-Panel Integration and Downstream Analysis with CytoVI

In this tutorial, we demonstrate advanced functionality of **CytoVI**, a deep generative model for protein expression measurements from technologies such as flow cytometry, mass cytometry, or CITE-seq. Building on the quick start tutorial, we now explore how CytoVI can be used to integrate multiple cytometry panels, impute missing markers, transfer annotations between datasets, and uncover biological differences through differential expression and abundance analysis.

If you are new to CytoVI or unfamiliar with data loading, preprocessing, or training the model, we recommend starting with the [quick start tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/cytometry/CytoVI_batch_correction_tutorial.html) where these fundamental steps are introduced in detail. In this tutorial, we will work with preprocessed and partially annotated data to focus on the advanced use cases of the model.

Specifically, we analyze conventional flow cytometry data of tumor-infiltrating T cells obtained from patients with B-cell non-Hodgkin lymphoma (BNHL). These samples were profiled using two distinct antibody panels, which share a subset of common markers. Using CytoVI, we will integrate both panels into a shared representation space, infer missing marker expression, and perform downstream biological analysis to gain insights into T cell heterogeneity across patients.

Plan for this tutorial:

1.  Load and inspect preprocessed data

2.  Train a CytoVI model that integrates both antibody panels

3.  Visualize the joint latent space and evaluate panel integration

4.  Impute non-overlapping protein markers and assess imputation quality

5.  Automatically annotate immune cell types via label transfer

6.  Quantify differential protein expression across clusters

7.  Detect disease-associated T cell states using label-free differential abundance analysis

<!-- -->

    # Install from GitHub for now
    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

    import os
    import random
    import tempfile

    import matplotlib.pyplot as plt  # type: ignore
    import numpy as np  # type: ignore
    import pandas as pd  # type: ignore
    import scanpy as sc  # type: ignore
    import scvi
    import seaborn as sns  # type: ignore
    import torch  # type: ignore
    from rich import print  # type: ignore
    from scipy.stats import mannwhitneyu
    from scvi.external import cytovi  # type: ignore
    from sklearn.cluster import KMeans  # type: ignore

    os.environ["SCIPY_ARRAY_API"] = "1"

    sc.set_figure_params(figsize=(4, 4))

    scvi.settings.seed = 0
    random.seed(42)
    np.random.seed(42)
    torch.manual_seed(42)
    print("Last run with scvi-tools version:", scvi.__version__)

```
Last run with scvi-tools version: 1.5.2
```

## Loading the data

In this tutorial, we will work with a curated, lightweight subset of flow cytometry data from the BNHL study by Roider et al. 2024 (Nature Cell Biology, https://doi.org/10.1038/s41556-024-01358-2). The dataset includes flow cytometry measurements of T cells from 33 donors across two distinct antibody panels, each profiling 12 protein markers along with morphological features such as forward and side scatter (FSC and SSC). Samples were acquired across four independent experimental batches. For ease of use, the data have been preprocessed to correct for fluorescent spillover, restricted to live single-cell events, and transformed using a hyperbolic arcsin transformation, scaled and subsampled to ~5000 cells per panel. We will access the dataset as preprocessed .h5ad files. For demonstration purposes data from one of the panels comes with cell type annotations.

    temp_dir_obj = tempfile.TemporaryDirectory()

    adata_p1_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel1.h5ad")
    adata_p1 = sc.read(
        adata_p1_path,
        backup_url="https://exampledata.scverse.org/scvi-tools/Roider_et_al_BNHL_panel1.h5ad",
    )

    adata_p2_path = os.path.join(temp_dir_obj.name, "Roider_et_al_BNHL_panel2.h5ad")
    adata_p2 = sc.read(
        adata_p2_path,
        backup_url="https://exampledata.scverse.org/scvi-tools/Roider_et_al_BNHL_panel2.h5ad",
    )

    adata_p1

    AnnData object with n_obs × n_vars = 4983 × 14
        obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type'
        layers: '_nan_mask', 'raw', 'scaled', 'transformed', None (.X)

As the data has been preprocessed already, we can directly merge the two panels into one anndata object using `cytovi.merge_batches()`. This will automatically register a `nan_layer` that will handle the modeling of missing markers under the hood.

    adata = cytovi.merge_batches([adata_p1, adata_p2], batch_key="panel_batch")
    adata

    AnnData object with n_obs × n_vars = 9966 × 18
        obs: 'sample_id', 'PatientID', 'batch', 'panel', 'Entity', 'cell_type', 'panel_batch'
        var: '_batch_0', '_batch_1'
        layers: '_nan_mask', 'raw', 'scaled', 'transformed', None (.X)

Inspection of the histograms for each marker demonstrates that some proteins, such as CD4, CD3, CD45RA, CD69, were detected in both antibody panels, while four markers were unique to batch one (e.g. CD25, CXCR5) and four additional markers were unique to batch two (e.g. CD244 and TIM-3).

    cytovi.plot_histogram(adata, layer_key="scaled", groupby="panel")

[![../../../\_images/cd6bc81a5d5811885cb3185712613d370493415f4ac3d0acdaa6e036e0544367.png](https://docs.scvi-tools.org/en/stable/_images/cd6bc81a5d5811885cb3185712613d370493415f4ac3d0acdaa6e036e0544367.png)](https://docs.scvi-tools.org/en/stable/_images/cd6bc81a5d5811885cb3185712613d370493415f4ac3d0acdaa6e036e0544367.png)

Additionally, we see that CD69 demonstrates a batch effect in one of the four batches.

    cytovi.plot_biaxial(adata, marker_x="CD69", marker_y="CD4", layer_key="scaled", color="batch")

[![../../../\_images/da3610752e688488ea01a5a9a693bc68b4cbe51925122c2a22668411193a480e.png](https://docs.scvi-tools.org/en/stable/_images/da3610752e688488ea01a5a9a693bc68b4cbe51925122c2a22668411193a480e.png)](https://docs.scvi-tools.org/en/stable/_images/da3610752e688488ea01a5a9a693bc68b4cbe51925122c2a22668411193a480e.png)

## Training a CytoVI model

In the next step, we will train a CytoVI model to control for technical variation between the batches. As our dataset consists of multiple patients of different B cell lymphoma diagnoses, we will additionally specify a `sample_key`, which will be used for downstream application such as performing differential expression across patients or for the identification of disease-associated T cell states. If using CytoVI’s `cytovi.merge_batches` function to combine both panels, CytoVI will automatically register a `nan_layer` and handle imputation of missing proteins. In this case only the shared backbone markers are encoded into the latent representation, while the decoder network reconstructs the full protein panel.

    cytovi.CYTOVI.setup_anndata(adata, layer="scaled", batch_key="batch", sample_key="PatientID")
    model = cytovi.CYTOVI(adata)
    model.train(n_epochs_kl_warmup=50)

    Monitored metric elbo_validation did not improve in the last 30 records. Best score: -14.847. Signaling Trainer to stop.

    model

```
CytoVI Model with the following params:
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1,
protein_likelihood: normal, latent_distribution: normal,
MoG prior: True, n_labels 1, n_proteins: 18,
Impute missing markers: True,
Backbone markers: CD3, CD4, CD45RA, CD69, CD8, FSC-A, FoxP3, Ki67, PD1, SSC-A
Training status: Trained
```

    plt.plot(model.history["elbo_train"], label="Train")
    plt.plot(model.history["elbo_validation"], label="Validation")
    plt.xlabel("Epochs")
    plt.ylabel("ELBO")
    plt.legend()
    plt.title("Training vs Validation ELBO")
    plt.show()

[![../../../\_images/061a836328f6e2aeeaa0ad5d5ac713bcf1c31c398e72e37a21ff102b0c807f81.png](https://docs.scvi-tools.org/en/stable/_images/061a836328f6e2aeeaa0ad5d5ac713bcf1c31c398e72e37a21ff102b0c807f81.png)](https://docs.scvi-tools.org/en/stable/_images/061a836328f6e2aeeaa0ad5d5ac713bcf1c31c398e72e37a21ff102b0c807f81.png)

## Visualize the joint latent space

Next, we get the latent representation of our cells while controlling for batch and panel variation and visualize the joint latent space using UMAP.

    adata.obsm["X_CytoVI"] = model.get_latent_representation()
    sc.pp.neighbors(adata, use_rep="X_CytoVI", transformer="pynndescent")
    sc.tl.umap(adata, min_dist=0.4)
    sc.pl.umap(adata, color=["batch", "panel", "Entity"])

[![../../../\_images/17df2022dfebc935da85af89dec8e8c5edd5b40bdd6371d3ee2fcf7dc8feb722.png](https://docs.scvi-tools.org/en/stable/_images/17df2022dfebc935da85af89dec8e8c5edd5b40bdd6371d3ee2fcf7dc8feb722.png)](https://docs.scvi-tools.org/en/stable/_images/17df2022dfebc935da85af89dec8e8c5edd5b40bdd6371d3ee2fcf7dc8feb722.png)

We can see that this latent representation effectively controlled for batch and panel variation and yielded a cell representation that still maintains the variability between the different disease entities.

## Impute non-overlapping protein markers

Next, we obtain the batch corrected protein expression from the CytoVI model that automatically imputes non-overlapping protein markers. Here, we will sample ten times from the posterior distribution and generate the imputed protein expression ten times in order to assess the imputation uncertainty. We take the mean over these ten samples as our estimate for the imputed protein expression.

    imp_expr = model.get_normalized_expression(n_samples=10, return_mean=False)
    adata.layers["imputed"] = imp_expr.mean(axis=0).copy()

Inspection of the marker histograms now shows the complete imputed protein expression for all proteins present in the combined set of the two antibody panels. Additionally, we can now query markers that were unique for each of the panels, and display for example the expression of the costimulatory protein CD244 versus the IL-2 high affinity chain CD25.

    cytovi.plot_histogram(adata, layer_key="imputed", groupby="panel")

[![../../../\_images/b96da1376f670dee2bbf12bfbd1f5a0e98d83eff2c02ce756108e9c5d75f3f8b.png](https://docs.scvi-tools.org/en/stable/_images/b96da1376f670dee2bbf12bfbd1f5a0e98d83eff2c02ce756108e9c5d75f3f8b.png)](https://docs.scvi-tools.org/en/stable/_images/b96da1376f670dee2bbf12bfbd1f5a0e98d83eff2c02ce756108e9c5d75f3f8b.png)

    cytovi.plot_biaxial(adata, marker_x="CD25", marker_y="CD244", layer_key="imputed", color="panel")

[![../../../\_images/9cead7131a878ed4e1e8275feeb0cac8e183aac94fb2bd074dd6a26d4b3cfd73.png](https://docs.scvi-tools.org/en/stable/_images/9cead7131a878ed4e1e8275feeb0cac8e183aac94fb2bd074dd6a26d4b3cfd73.png)](https://docs.scvi-tools.org/en/stable/_images/9cead7131a878ed4e1e8275feeb0cac8e183aac94fb2bd074dd6a26d4b3cfd73.png)

Next, we compute the coefficient of variation across the ten imputed expression estimates as a measure of uncertainty of the posterior samples and visualize the uncertainty across the cell and feature axes to judge imputation performance.

    adata.layers["imputed_cv"] = 100 * imp_expr.std(axis=0).copy() / imp_expr.mean(axis=0).copy()

    adata.var["var_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=0).copy()
    adata.obs["obs_imp_uncertainty"] = adata.layers["imputed_cv"].mean(axis=1).copy()

    uncertainty = adata.var["var_imp_uncertainty"].sort_values()

    plt.figure(figsize=(6, 5))
    plt.barh(uncertainty.index, uncertainty.values, color="steelblue")
    plt.xlabel("Imputation Uncertainty")
    plt.ylabel("Protein")
    plt.title("Imputation Uncertainty per Protein")
    plt.tight_layout()
    plt.show()

[![../../../\_images/246c8784ddead0bd4282d2e077baffdda7bd97ddd264af223c23a69943ccbdcd.png](https://docs.scvi-tools.org/en/stable/_images/246c8784ddead0bd4282d2e077baffdda7bd97ddd264af223c23a69943ccbdcd.png)](https://docs.scvi-tools.org/en/stable/_images/246c8784ddead0bd4282d2e077baffdda7bd97ddd264af223c23a69943ccbdcd.png)

This analysis demonstrated that the model was less certain when imputing Ki67 expression (even though it was measured in both of the panels) compared to CD25 or CD244 that were only measured in one of the panels.

    sc.pl.umap(adata, color=["obs_imp_uncertainty", "batch"])

[![../../../\_images/882f74e33b04a730129faf38a2cb12c6ed0dfe6d5170fee57b31dc55ff56a809.png](https://docs.scvi-tools.org/en/stable/_images/882f74e33b04a730129faf38a2cb12c6ed0dfe6d5170fee57b31dc55ff56a809.png)](https://docs.scvi-tools.org/en/stable/_images/882f74e33b04a730129faf38a2cb12c6ed0dfe6d5170fee57b31dc55ff56a809.png)

Visualizing the aggregated imputation uncertainty per cell provides an estimate of how reliably missing markers can be imputed. In this example, the uncertainty plot reveals that the model is especially uncertain for cells in regions of CytoVI’s latent space where batch representation is imbalanced. This underscores the importance of imputing markers only when integrating biologically comparable studies. We can also query and visualize the imputation uncertainty of individual markers to judge how much we can trust the imputation results in downstream analyses.

    sc.pl.umap(adata, color="Ki67", layer="imputed", title="Imputed Ki67 Expression")
    sc.pl.umap(adata, color="Ki67", layer="imputed_cv", title="Uncertainty of Ki67 Imputation")

[![../../../\_images/0d3a7e7ddc02cb5a8669d2bb2540a13729c441a5be36d7d7ec5fd2d2aec25b8a.png](https://docs.scvi-tools.org/en/stable/_images/0d3a7e7ddc02cb5a8669d2bb2540a13729c441a5be36d7d7ec5fd2d2aec25b8a.png)](https://docs.scvi-tools.org/en/stable/_images/0d3a7e7ddc02cb5a8669d2bb2540a13729c441a5be36d7d7ec5fd2d2aec25b8a.png) [![../../../\_images/74424166416c3c52f08fd5950df15fbbee8af9cba7b7311d5135908cdabf1031.png](https://docs.scvi-tools.org/en/stable/_images/74424166416c3c52f08fd5950df15fbbee8af9cba7b7311d5135908cdabf1031.png)](https://docs.scvi-tools.org/en/stable/_images/74424166416c3c52f08fd5950df15fbbee8af9cba7b7311d5135908cdabf1031.png)

## Label transfer

In our example, cells from one antibody panel were already annotated, whereas data from the second panel lacked annotations. We will demonstrate how the integrated CytoVI latent space can be used to transfer labels—such as cell type annotations—from the annotated panel to the unannotated dataset.

    for panel in adata.obs["panel"].drop_duplicates():
        adata_panel = adata[adata.obs["panel"] == panel].copy()
        sc.pl.umap(adata_panel, color="cell_type", title=panel)

[![../../../\_images/f60fa5be52eea6070f8d4c58d4085af1137414f5beda5ea4022ccee3532cab89.png](https://docs.scvi-tools.org/en/stable/_images/f60fa5be52eea6070f8d4c58d4085af1137414f5beda5ea4022ccee3532cab89.png)](https://docs.scvi-tools.org/en/stable/_images/f60fa5be52eea6070f8d4c58d4085af1137414f5beda5ea4022ccee3532cab89.png) [![../../../\_images/b1fe00650dfe6982a2a79ebad0b122ae615d7357f657c056698830954803c233.png](https://docs.scvi-tools.org/en/stable/_images/b1fe00650dfe6982a2a79ebad0b122ae615d7357f657c056698830954803c233.png)](https://docs.scvi-tools.org/en/stable/_images/b1fe00650dfe6982a2a79ebad0b122ae615d7357f657c056698830954803c233.png)

    adata_ref = adata[adata.obs["panel"] == "panel1"].copy()
    adata.obs["cell_type_predicted"] = model.impute_categories_from_reference(
        adata_reference=adata_ref, cat_key="cell_type"
    )

    sc.pl.umap(adata, color="cell_type_predicted")

[![../../../\_images/e7eb3192c317d9a6ae747a14afabd01c8d3c509f972b4f89110e947d47a2d095.png](https://docs.scvi-tools.org/en/stable/_images/e7eb3192c317d9a6ae747a14afabd01c8d3c509f972b4f89110e947d47a2d095.png)](https://docs.scvi-tools.org/en/stable/_images/e7eb3192c317d9a6ae747a14afabd01c8d3c509f972b4f89110e947d47a2d095.png)

Since both antibody panels were applied to the same patients we expect a similar proportion of cell types across both panels and can use this as a quick sanity check.

    adata.obs.groupby(["panel", "cell_type_predicted"]).size().unstack().plot(kind="bar", stacked=True)
    plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
    plt.tight_layout()
    plt.show()

[![../../../\_images/5a1c811be4ce01c17f83541c42135c49b5575165adfefcb7c4f756cb1743b217.png](https://docs.scvi-tools.org/en/stable/_images/5a1c811be4ce01c17f83541c42135c49b5575165adfefcb7c4f756cb1743b217.png)](https://docs.scvi-tools.org/en/stable/_images/5a1c811be4ce01c17f83541c42135c49b5575165adfefcb7c4f756cb1743b217.png)

We can then visualize the expression profile of the transferred cell type labels across the combined marker space of both antibody panels.

    sc.pl.matrixplot(
        adata,
        var_names=adata.var_names,
        groupby="cell_type_predicted",
        layer="imputed",
        dendrogram=True,
        standard_scale="var",
        cmap="mako",
    )

    WARNING: dendrogram data not found (using key=dendrogram_cell_type_predicted). Running `sc.tl.dendrogram` with default parameters. For fine tuning it is recommended to run `sc.tl.dendrogram` independently.

[![../../../\_images/cc8a28132d2666329ace846a611354c7d45a9797cefde4eefac797743ff89346.png](https://docs.scvi-tools.org/en/stable/_images/cc8a28132d2666329ace846a611354c7d45a9797cefde4eefac797743ff89346.png)](https://docs.scvi-tools.org/en/stable/_images/cc8a28132d2666329ace846a611354c7d45a9797cefde4eefac797743ff89346.png)

## Differential expression

We can now directly query the generative model to find differentially expressed proteins for each of the transferred cell type labels in relation to all other cells.

    de_res = model.differential_expression(groupby="cell_type_predicted", delta=0.1)

    de_res

|        | proba_de | proba_not_de | bayes_factor | scale1   | scale2   | pseudocounts | delta | lfc_mean  | lfc_median | lfc_std  | lfc_min   | lfc_max  | is_de_fdr_0.05 | comparison          | group1      | group2 |
|--------|----------|--------------|--------------|----------|----------|--------------|-------|-----------|------------|----------|-----------|----------|----------------|---------------------|-------------|--------|
| CD45RA | 0.9680   | 0.0320       | 3.409496     | 0.432826 | 0.214360 | 1.000000e-10 | 0.1   | 1.031747  | 1.151338   | 0.686252 | -2.131844 | 3.103087 | True           | Naive CD4 T vs Rest | Naive CD4 T | Rest   |
| PD1    | 0.9614   | 0.0386       | 3.215138     | 0.164766 | 0.381195 | 1.000000e-10 | 0.1   | -1.108073 | -1.228942  | 0.661683 | -2.559545 | 1.410506 | True           | Naive CD4 T vs Rest | Naive CD4 T | Rest   |
| ICOS   | 0.9166   | 0.0834       | 2.397023     | 0.218179 | 0.341185 | 1.000000e-10 | 0.1   | -0.581680 | -0.551265  | 0.516531 | -2.056459 | 1.307964 | False          | Naive CD4 T vs Rest | Naive CD4 T | Rest   |
| CD31   | 0.9118   | 0.0882       | 2.335814     | 0.311523 | 0.379547 | 1.000000e-10 | 0.1   | -0.193597 | -0.197081  | 0.628501 | -1.905416 | 1.643017 | False          | Naive CD4 T vs Rest | Naive CD4 T | Rest   |
| SSC-A  | 0.8986   | 0.1014       | 2.181765     | 0.291544 | 0.356278 | 1.000000e-10 | 0.1   | -0.318093 | -0.302996  | 0.678934 | -2.600702 | 2.118633 | False          | Naive CD4 T vs Rest | Naive CD4 T | Rest   |
| ...    | ...      | ...          | ...          | ...      | ...      | ...          | ...   | ...       | ...        | ...      | ...       | ...      | ...            | ...                 | ...         | ...    |
| Ki67   | 0.8240   | 0.1760       | 1.543686     | 0.209772 | 0.214653 | 1.000000e-10 | 0.1   | 0.066355  | 0.149610   | 0.658441 | -2.755749 | 2.064095 | False          | Ttox EM3 vs Rest    | Ttox EM3    | Rest   |
| CXCR5  | 0.7852   | 0.2148       | 1.296231     | 0.359468 | 0.374911 | 1.000000e-10 | 0.1   | -0.044057 | -0.026505  | 0.377092 | -1.487172 | 1.199845 | False          | Ttox EM3 vs Rest    | Ttox EM3    | Rest   |
| IKZF3  | 0.7740   | 0.2260       | 1.231037     | 0.660615 | 0.566001 | 1.000000e-10 | 0.1   | 0.232829  | 0.220394   | 0.222351 | -0.553118 | 0.986583 | False          | Ttox EM3 vs Rest    | Ttox EM3    | Rest   |
| FSC-A  | 0.7666   | 0.2334       | 1.189211     | 0.600093 | 0.521854 | 1.000000e-10 | 0.1   | 0.214444  | 0.202636   | 0.274449 | -0.871958 | 2.228774 | False          | Ttox EM3 vs Rest    | Ttox EM3    | Rest   |
| CD45RA | 0.7162   | 0.2838       | 0.925690     | 0.188822 | 0.233048 | 1.000000e-10 | 0.1   | -0.186203 | -0.021177  | 0.584079 | -2.605568 | 1.325919 | False          | Ttox EM3 vs Rest    | Ttox EM3    | Rest   |

234 rows × 16 columns

These results demonstrate that CD45RA is enriched in Naive T helper cells versus all other cells, while PD-1 is decreased, which is in line with our understanding of these marker proteins.

## Label-free differential abundance

Next, we will use CytoVI’s label-free differential abundance analysis to automatically detect positions in latent space that are associated with a covariate of interest. In this case we will apply the `model.differential_abundance` method to identify T cell states that are associated with the different lymphoma entities (one versus all). This will for each cell and each lymphoma entity yield a differential abundance (DA) score that estimates how strongly the cell is associated with the respective lymphoma entity compared to all other entities. We can then visualize the DA scores on the latent space to identify regions characteristic for disease.

    da_res = model.differential_abundance(groupby="Entity")

    da_res

|         | DA_FL     | DA_rLN    | DA_MZL    | DA_DLBCL  | DA_MCL    |
|---------|-----------|-----------|-----------|-----------|-----------|
| 1651601 | 1.338465  | -1.447631 | -0.699009 | -1.729535 | 0.582397  |
| 1649328 | -0.485273 | -3.735470 | 1.897398  | 1.070633  | 0.639200  |
| 1644813 | 1.509208  | -1.146893 | -0.608344 | -1.558727 | 0.282688  |
| 1615416 | -1.634680 | -1.294695 | 2.250641  | 3.123569  | 0.301388  |
| 1648028 | 1.487829  | -1.259307 | -0.051980 | -0.936824 | 0.177601  |
| ...     | ...       | ...       | ...       | ...       | ...       |
| 4904214 | -0.240393 | -2.226555 | 1.657145  | 2.119680  | -0.791359 |
| 4908853 | -0.450728 | 3.978598  | -1.600796 | -0.942078 | 1.026853  |
| 4909407 | -0.748531 | 4.110512  | -1.953798 | -0.040897 | 0.736142  |
| 4906382 | 1.953501  | -2.985817 | -0.495756 | -0.119638 | -0.792246 |
| 4903815 | -0.231321 | -2.654568 | 1.310684  | 1.679352  | -0.069118 |

9966 rows × 5 columns

    adata.obs = pd.concat(
        [adata.obs, pd.DataFrame(da_res.values, columns=da_res.columns, index=adata.obs.index)], axis=1
    )
    sc.pl.umap(adata, color=da_res.columns, cmap="icefire", ncols=3, vmin=-3, vmax=3)

[![../../../\_images/c9637fd6996a9a607f01b42c8e4bfc44d229ebe4219db677ab483c585410efd2.png](https://docs.scvi-tools.org/en/stable/_images/c9637fd6996a9a607f01b42c8e4bfc44d229ebe4219db677ab483c585410efd2.png)](https://docs.scvi-tools.org/en/stable/_images/c9637fd6996a9a607f01b42c8e4bfc44d229ebe4219db677ab483c585410efd2.png)

In a next step we want to use these DA scores to determine differentially abundant clusters that are associated with disease. For this we will concatenate the DA scores for each tumor entity to the CytoVI latent space and perform Kmeans clustering.

    da_latent = np.hstack((da_res, adata.obsm["X_CytoVI"]))

    kmeans = KMeans(n_clusters=13, random_state=0).fit(da_latent)
    adata.obs["da_cluster"] = kmeans.labels_.astype("str")

    sc.pl.umap(adata, color="da_cluster", title="Differential Abundance Clusters")

[![../../../\_images/57eb7d393ccd75ae32ab47b7455523a4bc267ebc9ff1bf33d4d3d9c2fcd9bc3f.png](https://docs.scvi-tools.org/en/stable/_images/57eb7d393ccd75ae32ab47b7455523a4bc267ebc9ff1bf33d4d3d9c2fcd9bc3f.png)](https://docs.scvi-tools.org/en/stable/_images/57eb7d393ccd75ae32ab47b7455523a4bc267ebc9ff1bf33d4d3d9c2fcd9bc3f.png)

Next, we will compute the relative frequency of the DA clusters per patient and test for differential abundance compared to the control group using a Mann-Whitney U test. We will do this for the cluster that showed highest DA scores for follicular lymphoma (FL) patients. Note: in this case it is cluster 0 but it can change depending on the runtime environment of the notebook.

    freq_table = adata.obs.groupby(["PatientID", "da_cluster"]).size().unstack(fill_value=0)
    freq_table_normalized = freq_table.div(freq_table.sum(axis=1), axis=0) * 100
    res = pd.merge(
        freq_table_normalized.reset_index("PatientID"),
        adata.obs[["PatientID", "Entity"]].drop_duplicates(),
        on="PatientID",
    )

    cluster_oi = "0"
    control = "rLN"
    group_order = ["rLN", "DLBCL", "MCL", "FL", "MZL"]
    control_vals = res.loc[res["Entity"] == control, cluster_oi]

    plt.figure(figsize=(6, 4))
    # dodge=False: with pandas 3, seaborn 0.13 dodges a categorical hue even when it equals x,
    # which draws each violin at 1/5 of its width.
    sns.violinplot(
        res, x="Entity", y=cluster_oi, hue="Entity", inner="box", order=group_order, dodge=False
    )
    plt.ylim(0, None)
    plt.ylabel(f"Frequency of cluster {cluster_oi} (%)")

    y_max = res[cluster_oi].max()
    for i, entity in enumerate(group_order):
        if entity != control:
            p = mannwhitneyu(control_vals, res.loc[res["Entity"] == entity, cluster_oi]).pvalue
            if p < 0.05:
                plt.text(i, y_max + 2, f"p={p:.3e}", ha="center", fontsize=8)

    plt.tight_layout()
    plt.show()

[![../../../\_images/8210b5d76300b31249c0140f3f234f7bf498730f1361bdcd2dfea97e992bec2d.png](https://docs.scvi-tools.org/en/stable/_images/8210b5d76300b31249c0140f3f234f7bf498730f1361bdcd2dfea97e992bec2d.png)](https://docs.scvi-tools.org/en/stable/_images/8210b5d76300b31249c0140f3f234f7bf498730f1361bdcd2dfea97e992bec2d.png)

This analysis demonstrates that we indeed retrieved T cell states that were differentially abundant for the lymphoma entity. In a last step we compute the confusion matrix with the predicted cell type labels in order to assign these cells to a canonical T cell lineage.

    conf_mtx = sc.metrics.confusion_matrix(adata.obs["cell_type_predicted"], adata.obs["da_cluster"])
    conf_clust_oi = conf_mtx[cluster_oi].sort_values()

    plt.figure(figsize=(6, 4))
    plt.barh(conf_clust_oi.index, conf_clust_oi.values)
    plt.xlabel("Cluster Cverlap")
    plt.ylabel("Predicted Cell Type Label")
    plt.title(f"Cell Type Correspondence of Cluster {cluster_oi}")
    plt.tight_layout()
    plt.show()

[![../../../\_images/da02ca450cfb101d91a5b42d44247e4c041d34b509767b74b29cbddf45517293.png](https://docs.scvi-tools.org/en/stable/_images/da02ca450cfb101d91a5b42d44247e4c041d34b509767b74b29cbddf45517293.png)](https://docs.scvi-tools.org/en/stable/_images/da02ca450cfb101d91a5b42d44247e4c041d34b509767b74b29cbddf45517293.png)

This analysis demonstrates that the differentially abundant T cell cluster we identified using our label-free DA analysis appear to be mainly comprised of T follicular helper cells - a subpopulation of T helper cells that stimulate B cell responses and has been associated with Follicular Lymphoma in the original study by Roider et al.
