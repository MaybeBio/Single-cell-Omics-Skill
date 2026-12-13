# Introduction to scvi-tools with Annbatch and Rapids-singlecell

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/api_overview_annbatch.html

# Introduction to scvi-tools with Annbatch and Rapids-singlecell

In this introductory tutorial, we go through the different steps of an scvi-tools workflow while using Annbatch, and not Anndata as our dataloader.

[annbatch](https://github.com/scverse/annbatch) is a custom dataloader backend for streaming AnnData-like datasets at very large scale \[[Gold *et al.*, 2026](https://docs.scvi-tools.org/en/stable/references.html#id22 "I. Gold, F. Fischer, L. Arnoldt, F. A. Wolf, and F. J. Theis. annbatch unlocks terabyte-scale training of biological data in anndata. arXiv, 2026. doi:10.48550/arxiv.2604.01949.")\]. It builds a zarr-backed `DatasetCollection` from one or more AnnData files and exposes an `annbatch.Loader` that can feed scvi-tools models without materializing the full dataset in memory. In scvi-tools, model classes expose this path through `setup_annbatch`, which returns an `AnnbatchDataModule` and a registry that can be passed directly to model constructors. In order to use Annbatch with scvi-tools, one should install it with annbatch\[zarrs\]\>=0.2.0.

In addition we will show the usage of [rapids-singlecell](https://rapids-singlecell.readthedocs.io/en/latest/) in Umaps calcualtion. rapids-singlecell provides GPU-accelerated single-cell analysis with an AnnData-first API. It is largely compatible with Scanpy. Computations use CuPy and NVIDIA RAPIDS for performance on large datasets. In order to use rapids-singlecell with scvi-tools, one should install it with “scvi-tools\[rapids\]”.

Both of those additions improve the runtime of this tutorial comparing to the original [api_tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/quick_start/api_overview.html)

While we focus on scVI in this tutorial, the API is consistent across all models.

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    [notice] A new release of pip is available: 24.3.1 -> 26.1.2
    [notice] To update, run: pip install --upgrade pip

    import gc
    import os
    import tempfile

    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch

    torch.cuda.empty_cache()
    gc.collect()

    40

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.4.3

Note

You can modify `save_dir` below to change where the data files for this tutorial are saved.

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

## Loading and preparing data

Let us first load a subsampled version of the heart cell atlas dataset described in Litviňuková et al. (2020). scvi-tools has many “built-in” datasets as well as support for loading arbitrary `.csv`, `.loom`, and `.h5ad` (AnnData) files. Please see our tutorial on data loading for more examples.

- Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., … & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472.

Important

All scvi-tools models require AnnData objects as input.

    adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
    adata

    INFO     Downloading file at /tmp/tmpta8m06ms/hca_subsampled_20k.h5ad

    AnnData object with n_obs × n_vars = 18641 × 26662
        obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
        var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
        uns: 'cell_type_colors'

Now we preprocess the data to remove, for example, genes that are very lowly expressed and other outliers. For these tasks we prefer the [Scanpy preprocessing module](https://scanpy.readthedocs.io/en/stable/api.html#module-scanpy.pp).

    sc.pp.filter_genes(adata, min_counts=3)

In scRNA-seq analysis, it’s popular to normalize the data. These values are not used by scvi-tools, but given their popularity in other tasks as well as for visualization, we store them in the anndata object separately (via the `.raw` attribute).

Important

Unless otherwise specified, scvi-tools models require the raw counts (not log library size normalized). scvi-tools models will run for non-negative real-valued data, but we strongly suggest checking that these possibly non-count values are intended to represent pseudocounts (e.g. SoupX-corrected counts), and not some other normalized data, in which the variance/covariance structure of the data has changed dramatically.

    adata.layers["counts"] = adata.X.copy()  # preserve counts
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    adata.raw = adata  # freeze the state in `.raw`

Finally, we perform feature selection, to reduce the number of features (genes in this case) used as input to the scvi-tools model. For best practices of how/when to perform feature selection, please refer to the model-specific tutorial. For scVI, we recommend anywhere from 1,000 to 10,000 HVGs, but it will be context-dependent.

    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=1200,
        subset=True,
        layer="counts",
        flavor="seurat_v3",
        batch_key="cell_source",
    )

Now it’s time to run `setup_annbatch()`, which has the very same api as `setup_anndata()` alerts scvi-tools to the locations of various matrices inside the anndata. It’s important to run this function with the correct arguments so scvi-tools is notified that your dataset has batches, annotations, etc. For example, if batches are registered with scvi-tools, the subsequent model will correct for batch effects. See the full documentation for details.

In this dataset, there is a “cell_source” categorical covariate, and within each “cell_source”, multiple “donors”, “gender” and “age_group”. There are also two continuous covariates we’d like to correct for: “percent_mito” and “percent_ribo”. These covariates can be registered using the `categorical_covariate_keys` argument. If you only have one categorical covariate, you can also use the `batch_key` argument instead.

    adata.write_h5ad("hca_subsampled_20k_filtered.h5ad")

    dm = scvi.model.SCVI.setup_annbatch(
        paths=["hca_subsampled_20k_filtered.h5ad"],
        layer="counts",
        labels_key="cell_type",
        categorical_covariate_keys=["cell_source", "donor"],
        continuous_covariate_keys=["percent_mito", "percent_ribo"],
    )

Warning

If the adata is modified after running `setup_anndata`, please run `setup_anndata` again, before creating an instance of a model.

## Creating and training a model

While we highlight the scVI model here, the API is consistent across all scvi-tools models and is inspired by that of [scikit-learn](https://scikit-learn.org/stable/). For a full list of options, see the scvi [documentation](https://scvi-tools.org).

    model = scvi.model.SCVI(registry=dm.registry)

We can see an overview of the model by printing it.

    model

```
SCVI model with the following parameters:
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb,
latent_distribution: normal.
Training status: Not Trained
Model's adata is minified?: False
```

Important

All scvi-tools models run faster when using a GPU. By default, scvi-tools will use a GPU if one is found to be available. Please see the installation page for more information about installing scvi-tools when a GPU is available.

    model.train(
        datamodule=dm,
    )

### Saving and loading

Saving consists of saving the model neural network weights, as well as parameters used to initialize the model.

    model_dir = os.path.join(save_dir.name, "scvi_model")
    model.save(model_dir, overwrite=True, datamodule=dm)

    model = scvi.model.SCVI.load(model_dir, adata=False)

    INFO     File /tmp/tmpta8m06ms/scvi_model/model.pt already downloaded

## Obtaining model outputs

    inference_dl = dm.inference_dataloader()

It’s often useful to store the outputs of scvi-tools back into the original anndata, as it permits interoperability with Scanpy.

    SCVI_LATENT_KEY = "X_scVI"

    latent = model.get_latent_representation(dataloader=inference_dl)
    adata.obsm[SCVI_LATENT_KEY] = latent
    latent.shape

    (18641, 10)

The `model.get...()` functions default to using the AnnData that was used to initialize the model. It’s possible to also query a subset of the anndata, or even use a completely independent anndata object as long as the anndata is organized in an equivalent fashion.

    denoised = model.get_normalized_expression(dataloader=inference_dl, library_size=1e4)
    denoised

    array([[1.7378012e+01, 2.1277404e+00, 3.7584120e-01, ..., 2.2473043e+01,
            1.1829707e+01, 3.4105945e+02],
           [1.1532291e+00, 2.5655704e-02, 5.5411987e-02, ..., 3.4635267e-01,
            1.2471192e-01, 1.5808533e+01],
           [3.5739213e-01, 3.5051350e-02, 5.5259991e-01, ..., 5.9288219e-02,
            1.7998247e-01, 8.2002058e+00],
           ...,
           [2.0366261e+01, 6.5069280e+00, 9.3790984e-01, ..., 1.5595999e+01,
            9.1564960e+00, 3.1649680e+02],
           [4.6064642e-01, 9.0747580e-02, 9.8809943e-02, ..., 3.4504575e-01,
            1.5397163e-01, 7.1330361e+00],
           [2.0771199e-01, 1.6277014e-01, 7.3777691e-02, ..., 1.2801941e-01,
            7.1286902e-02, 4.0619140e+00]], shape=(18641, 1200), dtype=float32)

Let’s store the normalized values back in the anndata.

    SCVI_NORMALIZED_KEY = "scvi_normalized"
    adata.layers[SCVI_NORMALIZED_KEY] = denoised

## Interoperability with Scanpy

Scanpy is a powerful python library for visualization and downstream analysis of scRNA-seq data. We show here how to feed the objects produced by scvi-tools into a scanpy workflow.

### Visualization without batch correction

Warning

We use UMAP to *qualitatively* assess our low-dimension embeddings of cells. We do not advise using UMAP or any similar approach quantitatively. We do recommend using the embeddings produced by scVI as a plug-in replacement of what you would get from PCA, as we show below.

First, we demonstrate the presence of nuisance variation with respect to nuclei/whole cell, age group, and donor by plotting the UMAP results of the top 30 PCA components for the raw count data. We use Rapids-singlecell here.

    import rapids_singlecell as rsc
    import scanpy as sc

    # run PCA then generate UMAP plots
    rsc.tl.pca(adata)
    rsc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
    rsc.tl.umap(adata, min_dist=0.3)

    sc.pl.umap(
        adata,
        color=["cell_type"],
        frameon=False,
    )
    sc.pl.umap(
        adata,
        color=["donor", "cell_source"],
        ncols=2,
        frameon=False,
    )

[![../../../\_images/423b7f6810a355159b60ed209c1cd9bfb2fc8224ea681dc7634f2cfa9db14673.png](https://docs.scvi-tools.org/en/stable/_images/423b7f6810a355159b60ed209c1cd9bfb2fc8224ea681dc7634f2cfa9db14673.png)](https://docs.scvi-tools.org/en/stable/_images/423b7f6810a355159b60ed209c1cd9bfb2fc8224ea681dc7634f2cfa9db14673.png) [![../../../\_images/d616e26d064cf5742f5826e9a5c5c127520be284cc633644c9e1e07e31d62894.png](https://docs.scvi-tools.org/en/stable/_images/d616e26d064cf5742f5826e9a5c5c127520be284cc633644c9e1e07e31d62894.png)](https://docs.scvi-tools.org/en/stable/_images/d616e26d064cf5742f5826e9a5c5c127520be284cc633644c9e1e07e31d62894.png)

We see that while the cell types are generally well separated, nuisance variation plays a large part in the variation of the data.

### Visualization with batch correction (scVI)

Now, let us try using the scVI latent space to generate the same UMAP plots to see if scVI successfully accounts for batch effects in the data.

    # use scVI latent space for UMAP generation
    rsc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
    rsc.tl.umap(adata, min_dist=0.3)

    sc.pl.umap(
        adata,
        color=["cell_type"],
        frameon=False,
    )
    sc.pl.umap(
        adata,
        color=["donor", "cell_source"],
        ncols=2,
        frameon=False,
    )

[![../../../\_images/0da5399c2d8ae96ac7c521c90c786c9e16da3e316bccc9f90698ceb539934694.png](https://docs.scvi-tools.org/en/stable/_images/0da5399c2d8ae96ac7c521c90c786c9e16da3e316bccc9f90698ceb539934694.png)](https://docs.scvi-tools.org/en/stable/_images/0da5399c2d8ae96ac7c521c90c786c9e16da3e316bccc9f90698ceb539934694.png) [![../../../\_images/8bcfa9a913d85f07571048d7ecbeb4d5b9f41cd6ca8086cda004052a4e41fa5e.png](https://docs.scvi-tools.org/en/stable/_images/8bcfa9a913d85f07571048d7ecbeb4d5b9f41cd6ca8086cda004052a4e41fa5e.png)](https://docs.scvi-tools.org/en/stable/_images/8bcfa9a913d85f07571048d7ecbeb4d5b9f41cd6ca8086cda004052a4e41fa5e.png)

We can see that scVI was able to correct for nuisance variation due to nuclei/whole cell, age group, and donor, while maintaining separation of cell types.

### Clustering on the scVI latent space

The user will note that we imported curated labels from the original publication. Our interface with scanpy makes it easy to cluster the data with scanpy from scVI’s latent space and then reinject them into scVI (e.g., for differential expression).

    # neighbors were already computed using scVI
    SCVI_CLUSTERS_KEY = "leiden_scVI"
    rsc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)

    sc.pl.umap(
        adata,
        color=[SCVI_CLUSTERS_KEY],
        frameon=False,
    )

[![../../../\_images/9ba8111f2222261f1ffcb0f6454c0154260cc59b5a0a1a40de23936f9ce68c80.png](https://docs.scvi-tools.org/en/stable/_images/9ba8111f2222261f1ffcb0f6454c0154260cc59b5a0a1a40de23936f9ce68c80.png)](https://docs.scvi-tools.org/en/stable/_images/9ba8111f2222261f1ffcb0f6454c0154260cc59b5a0a1a40de23936f9ce68c80.png)

## Differential expression

We can also use many scvi-tools models for differential expression. For further details on the methods underlying these functions as well as additional options, please see the [API docs](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.differential_expression).

    adata.obs.cell_type.head()

    AACTCCCCACGAGAGT-1-HCAHeart7844001                      Myeloid
    ATAACGCAGAGCTGGT-1-HCAHeart7829979    Ventricular_Cardiomyocyte
    GTCAAGTCATGCCACG-1-HCAHeart7702879                   Fibroblast
    GGTGATTCAAATGAGT-1-HCAHeart8102858                  Endothelial
    AGAGAATTCTTAGCAG-1-HCAHeart8102863                  Endothelial
    Name: cell_type, dtype: category
    Categories (11, object): ['Adipocytes', 'Atrial_Cardiomyocyte', 'Endothelial', 'Fibroblast', ..., 'Neuronal', 'Pericytes', 'Smooth_muscle_cells', 'Ventricular_Cardiomyocyte']

    adata

    AnnData object with n_obs × n_vars = 18641 × 1200
        obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used', 'leiden_scVI'
        var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
        uns: 'cell_type_colors', 'log1p', 'hvg', 'pca', 'neighbors', 'umap', 'donor_colors', 'cell_source_colors', 'leiden_scVI', 'leiden_scVI_colors'
        obsm: 'X_scVI', 'X_pca', 'X_umap'
        varm: 'PCs'
        layers: 'counts', 'scvi_normalized'
        obsp: 'distances', 'connectivities'

For example, a 1-vs-1 DE test is as simple as:

    de_df = model.differential_expression(
        groupby="cell_type",
        group1="Endothelial",
        group2="Fibroblast",
        dataloader=dm.inference_dataloader(),
    )
    de_df.head()

|        | proba_m1 | proba_m2 | bayes_factor | scale1   | scale2   | raw_mean1 | raw_mean2 | non_zeros_proportion1 | non_zeros_proportion2 | raw_normalized_mean1 | raw_normalized_mean2 | comparison                | group1      | group2     |
|--------|----------|----------|--------------|----------|----------|-----------|-----------|-----------------------|-----------------------|----------------------|----------------------|---------------------------|-------------|------------|
| PECAM1 | 0.9990   | 0.0010   | 6.906745     | 0.005389 | 0.000329 | 2.065953  | 0.075634  | 0.653930              | 0.054374              | 60.611971            | 3.404117             | Endothelial vs Fibroblast | Endothelial | Fibroblast |
| EGFL7  | 0.9986   | 0.0014   | 6.569875     | 0.008212 | 0.000376 | 2.376734  | 0.036795  | 0.741543              | 0.025756              | 89.507459            | 1.169474             | Endothelial vs Fibroblast | Endothelial | Fibroblast |
| VWF    | 0.9986   | 0.0014   | 6.569875     | 0.015251 | 0.000537 | 5.072524  | 0.054374  | 0.808226              | 0.032298              | 169.693559           | 2.207696             | Endothelial vs Fibroblast | Endothelial | Fibroblast |
| SOX17  | 0.9974   | 0.0026   | 5.949637     | 0.001599 | 0.000061 | 0.784376  | 0.006541  | 0.307617              | 0.004497              | 17.128150            | 0.185868             | Endothelial vs Fibroblast | Endothelial | Fibroblast |
| STC1   | 0.9972   | 0.0028   | 5.875328     | 0.002328 | 0.000076 | 0.785349  | 0.004088  | 0.198832              | 0.003271              | 17.157583            | 0.194772             | Endothelial vs Fibroblast | Endothelial | Fibroblast |

We can also do a 1-vs-all DE test, which compares each cell type with the rest of the dataset:

    de_df = model.differential_expression(
        groupby="cell_type", mode="change", dataloader=dm.inference_dataloader()
    )
    de_df.head()

|           | proba_de | proba_not_de | bayes_factor | scale1   | scale2   | pseudocounts | delta | lfc_mean | lfc_median | lfc_std  | ... | raw_mean1 | raw_mean2 | non_zeros_proportion1 | non_zeros_proportion2 | raw_normalized_mean1 | raw_normalized_mean2 | is_de_fdr_0.05 | comparison         | group1     | group2 |
|-----------|----------|--------------|--------------|----------|----------|--------------|-------|----------|------------|----------|-----|-----------|-----------|-----------------------|-----------------------|----------------------|----------------------|----------------|--------------------|------------|--------|
| HK2       | 0.9986   | 0.0014       | 6.569875     | 0.001874 | 0.000116 | 0.000005     | 0.25  | 4.638242 | 4.423180   | 1.821204 | ... | 1.117241  | 0.023789  | 0.455172              | 0.019842              | 19.389530            | 0.763768             | True           | Adipocytes vs Rest | Adipocytes | Rest   |
| MLXIPL    | 0.9986   | 0.0014       | 6.569875     | 0.004701 | 0.000100 | 0.000005     | 0.25  | 6.342428 | 5.925156   | 2.348085 | ... | 2.986207  | 0.013084  | 0.772414              | 0.011732              | 51.871319            | 0.461252             | True           | Adipocytes vs Rest | Adipocytes | Rest   |
| FASN      | 0.9984   | 0.0016       | 6.436144     | 0.009068 | 0.000118 | 0.000005     | 0.25  | 6.570916 | 6.713694   | 1.967809 | ... | 7.062069  | 0.025087  | 0.841379              | 0.022167              | 129.074369           | 1.084626             | True           | Adipocytes vs Rest | Adipocytes | Rest   |
| DGAT2     | 0.9984   | 0.0016       | 6.436144     | 0.004091 | 0.000057 | 0.000005     | 0.25  | 6.298748 | 6.401631   | 1.836274 | ... | 2.682759  | 0.005028  | 0.593103              | 0.004866              | 43.613543            | 0.194096             | True           | Adipocytes vs Rest | Adipocytes | Rest   |
| LINC01194 | 0.9984   | 0.0016       | 6.436144     | 0.001113 | 0.000057 | 0.000005     | 0.25  | 5.079752 | 4.628262   | 2.109121 | ... | 0.262069  | 0.002379  | 0.103448              | 0.002379              | 4.863381             | 0.107672             | True           | Adipocytes vs Rest | Adipocytes | Rest   |

5 rows × 22 columns

We now extract top markers for each cluster using the DE results.

    markers = {}
    cats = adata.obs.cell_type.cat.categories
    for c in cats:
        cid = f"{c} vs Rest"
        cell_type_df = de_df.loc[de_df.comparison == cid]

        cell_type_df = cell_type_df[cell_type_df.lfc_mean > 0]

        cell_type_df = cell_type_df[cell_type_df["bayes_factor"] > 3]
        cell_type_df = cell_type_df[cell_type_df["non_zeros_proportion1"] > 0.1]

        markers[c] = cell_type_df.index.tolist()[:3]

    sc.tl.dendrogram(adata, groupby="cell_type", use_rep="X_scVI")

    sc.pl.dotplot(
        adata,
        markers,
        groupby="cell_type",
        dendrogram=True,
        color_map="Blues",
        swap_axes=True,
        use_raw=True,
        standard_scale="var",
    )

[![../../../\_images/715957ee487bdb4392fb0b6bc1ab4b33eda318770f71223e2a7d4461bf3bb160.png](https://docs.scvi-tools.org/en/stable/_images/715957ee487bdb4392fb0b6bc1ab4b33eda318770f71223e2a7d4461bf3bb160.png)](https://docs.scvi-tools.org/en/stable/_images/715957ee487bdb4392fb0b6bc1ab4b33eda318770f71223e2a7d4461bf3bb160.png)

We can also visualize the scVI normalized gene expression values with the `layer` option.

    sc.pl.heatmap(
        adata,
        markers,
        groupby="cell_type",
        layer="scvi_normalized",
        standard_scale="var",
        dendrogram=True,
        figsize=(8, 12),
    )

[![../../../\_images/c2b82c5d0bf4c3dadfe395b61fd4f9c2834fe2444c05cec24b19d4729f2a0821.png](https://docs.scvi-tools.org/en/stable/_images/c2b82c5d0bf4c3dadfe395b61fd4f9c2834fe2444c05cec24b19d4729f2a0821.png)](https://docs.scvi-tools.org/en/stable/_images/c2b82c5d0bf4c3dadfe395b61fd4f9c2834fe2444c05cec24b19d4729f2a0821.png)

## Logging information

Verbosity varies in the following way:

- `logger.setLevel(logging.WARNING)` will show a progress bar.

- `logger.setLevel(logging.INFO)` will show global logs including the number of jobs done.

- `logger.setLevel(logging.DEBUG)` will show detailed logs for each training (e.g the parameters tested).

This function’s behaviour can be customized, please refer to its documentation for information about the different parameters available.

In general, you can use `scvi.settings.verbosity` to set the verbosity of the scvi package. Note that `verbosity` corresponds to the logging levels of the standard python `logging` module. By default, that verbosity level is set to `INFO` (=20). As a reminder the logging levels are:

| Level      | Numeric value |
|------------|---------------|
| `CRITICAL` | 50            |
| `ERROR`    | 40            |
| `WARNING`  | 30            |
| `INFO`     | 20            |
| `DEBUG`    | 10            |
| `NOTSET`   | 0             |
