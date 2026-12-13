# Multi-resolution deconvolution of spatial transcriptomics

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/DestVI_tutorial.html

# Multi-resolution deconvolution of spatial transcriptomics

In this tutorial, we through the steps of applying DestVI for deconvolution of 10x Visium spatial transcriptomics profiles using an accompanying single-cell RNA sequencing data.

**Background:**

Spatial transcriptomics technologies are currently limited, because their resolution is limited to niches (spots) of sizes well beyond that of a single cell. Although several pipelines proposed joint analysis with single-cell RNA-sequencing (scRNA-seq) to alleviate this problem they are limited to a discrete view of cell type proportion inside every spot. This limitation becomes critical in the common case where, even within a cell type, there is a continuum of cell states. We present *Deconvolution of Spatial Transcriptomics profiles using Variational Inference (DestVI)*, a probabilistic method for multi-resolution analysis for spatial transcriptomics that explicitly models continuous variation within cell types.

**Plan for this tutorial:**

1.  Loading the data

2.  Training the single-cell model (scLVM) to learn a basis of gene expression on the scRNA-seq data

3.  Training the spatial model (stLVM) to perform the deconvolution

4.  Visualize the learned cell type proportions

5.  Run our automated pipeline

6.  Dig into the intra cell type information

7.  Run cell-type specific differential expression

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()
    !pip install --quiet git+https://github.com/yoseflab/destvi_utils.git@main

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 25.0.1 -> 26.1.2
    [notice] To update, run: pip install --upgrade pip
    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 25.0.1 -> 26.1.2
    [notice] To update, run: pip install --upgrade pip

    import os
    import tempfile

    import destvi_utils
    import matplotlib.pyplot as plt
    import numpy as np
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch
    from scvi.model import CondSCVI, DestVI

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.0

Note

You can modify `save_dir` below to change where the data files for this tutorial are saved.

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

Let’s download our data from a comparative study of murine lymph nodes, comparing wild-type with a stimulation after injection of a mycobacteria. We have at disposal a 10x Visium dataset as well as a matching scRNA-seq dataset from the same tissue.

    url1 = os.path.join(save_dir.name, "ST-LN-compressed.h5ad")
    st_adata = sc.read(
        url1, backup_url="https://exampledata.scverse.org/scvi-tools/ST-LN-compressed.h5ad"
    )
    st_adata

    url2 = os.path.join(save_dir.name, "scRNA-LN-compressed.h5ad")
    sc_adata = sc.read(
        url2, backup_url="https://exampledata.scverse.org/scvi-tools/scRNA-LN-compressed.h5ad"
    )
    sc_adata

## Data loading & processing

First, let’s load the single-cell data. We profiled immune cells from murine lymph nodes with 10x Chromium, as a control / case study to study the immune response to exposure to a mycobacteria (refer to our paper for more info). We provide the preprocessed data from our reproducibility repository: it contains the raw counts (DestVI always takes raw counts as input).

We clustered the single-cell data by major immune cell types. DestVI can resolve beyond discrete clusters, but need to work with an existing level of clustering. A rule of thumb to keep in mind while clsutering is that DestVI assumes only a single state from each cell type exists in each spot. For example, resting and inflammed monocytes cannot co-exist in one unique spot according to our assumption. Users may cluster their data so that this modeling assumption is as accurate as possible.

    sc.pl.umap(sc_adata, color="broad_cell_types")

[![../../../\_images/449db914fc6e405dc788207541ed355dbef9c9963f4ffd64aa9c815c7ea03010.png](https://docs.scvi-tools.org/en/stable/_images/449db914fc6e405dc788207541ed355dbef9c9963f4ffd64aa9c815c7ea03010.png)](https://docs.scvi-tools.org/en/stable/_images/449db914fc6e405dc788207541ed355dbef9c9963f4ffd64aa9c815c7ea03010.png)

    # let us filter some genes
    G = 2000
    sc.pp.filter_genes(sc_adata, min_counts=10)

    sc_adata.layers["counts"] = sc_adata.X.copy()

    sc.pp.highly_variable_genes(
        sc_adata, n_top_genes=G, subset=True, layer="counts", flavor="seurat_v3"
    )

    sc.pp.normalize_total(sc_adata, target_sum=10e4)
    sc.pp.log1p(sc_adata)
    sc_adata.raw = sc_adata

Now, let’s load the spatial data and choose a common gene subset. Users will note that having a common gene set is a prerequisite of the method.

    st_adata.layers["counts"] = st_adata.X.copy()
    st_adata.obsm["spatial"] = st_adata.obsm["location"]

    sc.pp.normalize_total(st_adata, target_sum=10e4)
    sc.pp.log1p(st_adata)
    st_adata.raw = st_adata

    # filter genes to be the same on the spatial data
    intersect = np.intersect1d(sc_adata.var_names, st_adata.var_names)
    st_adata = st_adata[:, intersect].copy()
    sc_adata = sc_adata[:, intersect].copy()
    G = len(intersect)

    sc.pl.embedding(st_adata, basis="spatial", color="lymph_node", s=80)

[![../../../\_images/52c9a9f1939301d688bdc244b646a6ee3dbe1472432fd6a71c2f8d8f6d2d17d2.png](https://docs.scvi-tools.org/en/stable/_images/52c9a9f1939301d688bdc244b646a6ee3dbe1472432fd6a71c2f8d8f6d2d17d2.png)](https://docs.scvi-tools.org/en/stable/_images/52c9a9f1939301d688bdc244b646a6ee3dbe1472432fd6a71c2f8d8f6d2d17d2.png)

## Fit the scLVM

In order to learn cell state specific gene expression patterns, we will fit the single-cell Latent Variable Model (scLVM) to single-cell RNA sequencing data from the same tissue.

    sc_adata.obs.head()

|                      | n_genes | cell_types        | batch | n_genes_by_counts | total_counts | total_counts_mt | pct_counts_mt | pred_cell_types | doublet_scores | doublet_predictions | ... | louvain_sub_0.1 | louvain_sub_0.2 | louvain_sub_0.3 | louvain_sub | louvain_sub_1 | louvain_sub_2 | louvain_sub_3 | SCANVI_pred_cell_types | SCVI_pred_cell_types | broad_cell_types |
|----------------------|---------|-------------------|-------|-------------------|--------------|-----------------|---------------|-----------------|----------------|---------------------|-----|-----------------|-----------------|-----------------|-------------|---------------|---------------|---------------|------------------------|----------------------|------------------|
| AAACCCAAGCAGAAAG-1-0 | 1505    | Tregs             | 0     | 1505              | 5862.0       | 307.0           | 5.237121      | Tregs           | 0.090909       | 0.0                 | ... | 6               | 6               | 6               | Tregs       | Tregs         | 6,1           | 6,1           | Tregs                  | Tregs                | Tregs            |
| AAACCCAAGGTCACAG-1-0 | 1883    | Mature B cells    | 0     | 1883              | 6673.0       | 346.0           | 5.185074      | Mature B        | 0.116751       | 0.0                 | ... | 0               | 0               | 0               | B cells,0   | B cells,0     | 0             | 0             | Cycling B/T cells      | Mature B             | B cells          |
| AAACCCACATCGTTCC-1-0 | 2080    | CD8 T cells       | 0     | 2080              | 7764.0       | 438.0           | 5.641422      | CD122+ CD8 T    | 0.041626       | 0.0                 | ... | 1               | 1-3,0           | 1               | CD8 T cells | CD8 T cells   | 1-3,0         | 1-3,0         | CD8 T                  | CD8 T                | CD8 T cells      |
| AAACCCAGTCGTCTCT-1-0 | 1647    | Cycling B/T cells | 0     | 1647              | 4619.0       | 265.0           | 5.737173      | Mature B        | 0.098634       | 0.0                 | ... | 5               | 5               | 5               | B cells,7   | B cells,7     | 5             | 5             | Ifit3-high B           | Mature B             | B cells          |
| AAACCCAGTGTAAACA-1-0 | 1857    | Mature B cells    | 0     | 1857              | 5965.0       | 339.0           | 5.683152      | Mature B        | 0.153374       | 0.0                 | ... | 0               | 0               | 0               | B cells,3   | B cells,3     | 0             | 0             | B-macrophage doublets  | Mature B             | B cells          |

5 rows × 31 columns

    CondSCVI.setup_anndata(
        sc_adata,
        layer="counts",
        labels_key="broad_cell_types",
        fine_labels_key="cell_types",
        batch_key="batch",
    )

As a first step, we embed our data using a cell type conditional VAE. We pass the layer containing the raw counts and the labels key. We train this model without reweighting the loss by the cell type abundance. Training will take around 5 minutes in a Colab GPU session.

    sc_model = CondSCVI(sc_adata, weight_obs=False, prior="mog", num_classes_mog=10)
    sc_model.view_anndata_setup()

```
Anndata setup with scvi-tools version 1.5.0.
```

```
```

```
Setup via `CondSCVI.setup_anndata` with arguments:
```

```
{
│   'batch_key': 'batch',
│   'labels_key': 'broad_cell_types',
│   'fine_labels_key': 'cell_types',
│   'layer': 'counts',
│   'unlabeled_category': 'unlabeled',
│   'size_factor_key': None
}
```

```
```

```
     Summary Statistics
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   4   │
│     n_cells      │ 14989 │
│  n_fine_labels   │  16   │
│     n_labels     │  12   │
│      n_vars      │ 1888  │
└──────────────────┴───────┘
```

```
                  Data Registry
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃      scvi-tools Location       ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │     adata.layers['counts']     │
│    batch     │    adata.obs['_scvi_batch']    │
│ fine_labels  │ adata.obs['_scvi_fine_labels'] │
│    labels    │   adata.obs['_scvi_labels']    │
└──────────────┴────────────────────────────────┘
```

```
                         labels State Registry
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃        Source Location        ┃  Categories   ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['broad_cell_types'] │    B cells    │          0          │
│                               │  CD4 T cells  │          1          │
│                               │  CD8 T cells  │          2          │
│                               │  GD T cells   │          3          │
│                               │  Macrophages  │          4          │
│                               │ Migratory DCs │          5          │
│                               │   Monocytes   │          6          │
│                               │   NK cells    │          7          │
│                               │     Tregs     │          8          │
│                               │     cDC1s     │          9          │
│                               │     cDC2s     │         10          │
│                               │     pDCs      │         11          │
└───────────────────────────────┴───────────────┴─────────────────────┘
```

```
                  batch State Registry
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │     0      │          0          │
│                    │     1      │          1          │
│                    │     2      │          2          │
│                    │     3      │          3          │
└────────────────────┴────────────┴─────────────────────┘
```

```
                       fine_labels State Registry
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location     ┃      Categories      ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['cell_types'] │     CD4 T cells      │          0          │
│                         │     CD8 T cells      │          1          │
│                         │ Cxcl9-high monocytes │          2          │
│                         │  Cycling B/T cells   │          3          │
│                         │      GD T cells      │          4          │
│                         │  Ifit3-high B cells  │          5          │
│                         │  Ly6-high monocytes  │          6          │
│                         │     Macrophages      │          7          │
│                         │    Mature B cells    │          8          │
│                         │    Migratory DCs     │          9          │
│                         │       NK cells       │         10          │
│                         │        Tregs         │         11          │
│                         │        cDC1s         │         12          │
│                         │        cDC2s         │         13          │
│                         │         pDCs         │         14          │
│                         │      unlabeled       │         15          │
└─────────────────────────┴──────────────────────┴─────────────────────┘
```

    sc_model.train()

    sc_model.history["elbo_train"].iloc[5:].plot()
    plt.show()

[![../../../\_images/23dfd67d4543336a268efaca902164844cdf6a6ce230e793cfc8dda345698a99.png](https://docs.scvi-tools.org/en/stable/_images/23dfd67d4543336a268efaca902164844cdf6a6ce230e793cfc8dda345698a99.png)](https://docs.scvi-tools.org/en/stable/_images/23dfd67d4543336a268efaca902164844cdf6a6ce230e793cfc8dda345698a99.png)

Note that model converges quickly. Over experimentation with the model drastically reducing the number of epochs leads to decreased performance and performance deteriorates as max_epochs\<200.

## Deconvolution with stLVM

As a second step, we train our deconvolution model: spatial transcriptomics Latent Variable Model (stLVM). We setup the DestVI model using the `counts` layer in `st_adata` that contains the raw counts. We then pass the trained `CondSCVI` model and generate a new model based on `st_adata` and `sc_model` using `DestVI.from_rna_model`.

    # Deconvolution with stLVM
    st_adata = st_adata[st_adata.layers["counts"].sum(1) > 10].copy()
    st_adata.obs["batch"] = "spatial"

    def spatial_nn_gex_smth(stadata, n_neighs):
        sc.pp.neighbors(stadata, n_neighs, use_rep="spatial", key_added="Xspatial")
        stadata.obsp["Xspatial_connectivities"] = stadata.obsp["Xspatial_connectivities"].ceil()
        stadata.obsp["Xspatial_connectivities"].setdiag(1)
        return stadata.obsp["Xspatial_connectivities"].dot(stadata.layers["counts"])

    st_adata.layers["smoothed"] = spatial_nn_gex_smth(st_adata, n_neighs=5)

The decoder network architecture will be generated from `sc_model`. Two neural networks are initiated for cell type proportions and gamma value amortization. Training will take around 5 minutes in a Colab GPU session.

Potential adaptations of `DestVI.from_rna_model` are:

1.  increasing `vamp_prior_p` leads to less gradual changes in gamma values

2.  more discretized values. Increasing `l1_sparsity` will lead to sparser results for cell type proportions.

3.  Although we recommend using similar sequencing technology for both assays, consider changing `beta_weighting_prior` otherwise.

Technical Note: During inference, we adopt a variational mixture of posterior as a prior to enforce gamma values in stLVM match scLVM (see details in original publication). This empirical prior is based on cell type specific subclustering (using k-means to find `vamp_prior_p` clusters) of the posterior distribution in latent space for every cell.

    st_model = DestVI.from_rna_model(
        st_adata,
        sc_model,
        add_celltypes=2,
        n_latent_amortization=None,
        anndata_setup_kwargs={"smoothed_layer": "smoothed"},
    )
    st_model.view_anndata_setup()

```
Anndata setup with scvi-tools version 1.5.0.
```

```
```

```
Setup via `DestVI.setup_anndata` with arguments:
```

```
{'layer': 'counts', 'smoothed_layer': 'smoothed', 'batch_key': 'batch'}
```

```
```

```
     Summary Statistics
┏━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃ Summary Stat Key ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│     n_batch      │   5   │
│     n_cells      │ 1092  │
│      n_vars      │ 1888  │
│   n_x_smoothed   │ 1888  │
└──────────────────┴───────┘
```

```
               Data Registry
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃   scvi-tools Location    ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │  adata.layers['counts']  │
│    batch     │ adata.obs['_scvi_batch'] │
│    ind_x     │  adata.obs['_indices']   │
│  x_smoothed  │ adata.layers['smoothed'] │
└──────────────┴──────────────────────────┘
```

```
                  batch State Registry
┏━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃  Source Location   ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['batch'] │     0      │          0          │
│                    │     1      │          1          │
│                    │     2      │          2          │
│                    │     3      │          3          │
│                    │  spatial   │          4          │
└────────────────────┴────────────┴─────────────────────┘
```

    st_model.train(max_epochs=2500)

Note that model converges quickly. Over experimentation with the model drastically reducing the number of epochs leads to decreased performance and we advocate against max_epochs\<1000.

    st_model.history["elbo_train"].iloc[10:].plot()
    plt.show()

[![../../../\_images/a4b0b88ee856fb39b2c69503b443eb2d698b4cb295cfa5f64ed7b3935b0c14ac.png](https://docs.scvi-tools.org/en/stable/_images/a4b0b88ee856fb39b2c69503b443eb2d698b4cb295cfa5f64ed7b3935b0c14ac.png)](https://docs.scvi-tools.org/en/stable/_images/a4b0b88ee856fb39b2c69503b443eb2d698b4cb295cfa5f64ed7b3935b0c14ac.png)

The output of DestVI has two resolution. At the broader resolution, DestVI returns the cell type proportion in every spot. At the more granular resolution, DestVI can impute cell type specific gene expression in every spot.

## Cell type proportions

We extract the computed cell type proportions and display them in spatial embedding. These values are directly calculated by normalized the spot-level parameters from the stLVM model.

    st_adata.obsm["proportions"] = st_model.get_proportions()

    st_adata.obsm["proportions"].head(5)

|                      | B cells  | CD4 T cells | CD8 T cells | GD T cells | Macrophages | Migratory DCs | Monocytes | NK cells | Tregs    | cDC1s    | cDC2s    | pDCs     |
|----------------------|----------|-------------|-------------|------------|-------------|---------------|-----------|----------|----------|----------|----------|----------|
| AAACCGGGTAGGTACC-1-0 | 0.639856 | 0.003787    | 0.088229    | 0.001536   | 0.045196    | 0.021662      | 0.062155  | 0.000462 | 0.024945 | 0.052090 | 0.040332 | 0.019749 |
| AAACCTCATGAAGTTG-1-0 | 0.608028 | 0.074942    | 0.065930    | 0.023535   | 0.034117    | 0.052409      | 0.048756  | 0.001128 | 0.021773 | 0.039529 | 0.019618 | 0.010233 |
| AAAGACTGGGCGCTTT-1-0 | 0.545844 | 0.030678    | 0.102594    | 0.005014   | 0.051803    | 0.080469      | 0.016657  | 0.001514 | 0.051938 | 0.064651 | 0.035848 | 0.012989 |
| AAAGGGCAGCTTGAAT-1-0 | 0.109001 | 0.057062    | 0.355671    | 0.021098   | 0.064844    | 0.128230      | 0.056556  | 0.009050 | 0.102874 | 0.059654 | 0.030289 | 0.005671 |
| AAAGTCGACCCTCAGT-1-0 | 0.817053 | 0.030317    | 0.008493    | 0.006842   | 0.047119    | 0.019132      | 0.009916  | 0.000786 | 0.013850 | 0.035120 | 0.007788 | 0.003585 |

    ct_list = ["B cells", "CD8 T cells", "Monocytes"]
    for ct in ct_list:
        data = st_adata.obsm["proportions"][ct].values
        st_adata.obs[ct] = np.clip(data, 0, np.quantile(data, 0.99))

    sc.pl.embedding(st_adata, basis="spatial", color=ct_list, cmap="Reds", s=80)

[![../../../\_images/fddbfb294278bde877b76c393c52a9da25ea6c7ecae288c2888526cd10c6f726.png](https://docs.scvi-tools.org/en/stable/_images/fddbfb294278bde877b76c393c52a9da25ea6c7ecae288c2888526cd10c6f726.png)](https://docs.scvi-tools.org/en/stable/_images/fddbfb294278bde877b76c393c52a9da25ea6c7ecae288c2888526cd10c6f726.png)

Because the inference of cell type specific gene expression is prone to error when the cell type is not present in a spot, and because the cell type proportion values estimated by stLVM are not sparse, we provide an automated way of thresholding them. For follow-up analysis we recommend checking these threshold values and adjust them for each cell type.

This part of the software is not directly available in scvi-tools, but instead in the util package `destvi_utils` (installable from GitHub; refer to the top of this tutorial).

    ct_thresholds = destvi_utils.automatic_proportion_threshold(
        st_adata, ct_list=ct_list, kind_threshold="secondary"
    )

[![../../../\_images/c5cad4181e5e0f6ae429fccd9bfc158a231fd6b579615b1a1075fe5ce8a40e7f.png](https://docs.scvi-tools.org/en/stable/_images/c5cad4181e5e0f6ae429fccd9bfc158a231fd6b579615b1a1075fe5ce8a40e7f.png)](https://docs.scvi-tools.org/en/stable/_images/c5cad4181e5e0f6ae429fccd9bfc158a231fd6b579615b1a1075fe5ce8a40e7f.png) [![../../../\_images/a9d2eea6e8fdc4681012a9028be9d096f65644a679847a78595bf02b3781fd1d.png](https://docs.scvi-tools.org/en/stable/_images/a9d2eea6e8fdc4681012a9028be9d096f65644a679847a78595bf02b3781fd1d.png)](https://docs.scvi-tools.org/en/stable/_images/a9d2eea6e8fdc4681012a9028be9d096f65644a679847a78595bf02b3781fd1d.png) [![../../../\_images/76312ec1c799f2e344d755f6258b1aca27ebaa651fc3d25bfe44046eca7d7df1.png](https://docs.scvi-tools.org/en/stable/_images/76312ec1c799f2e344d755f6258b1aca27ebaa651fc3d25bfe44046eca7d7df1.png)](https://docs.scvi-tools.org/en/stable/_images/76312ec1c799f2e344d755f6258b1aca27ebaa651fc3d25bfe44046eca7d7df1.png)

In terms of cell type location, we observe a strong compartimentalization of the cell types in the lymph node (B cells / T cells), as expected. We also observe a differential localization of the monocytes (refer to the paper for further details).

## Intra cell type information

At the heart of DestVI is a multitude of latent variables (5 per cell type per spots). We refer to them as “gamma”, and we may manually examine them for downstream analysis

    # more globally, the values of the gamma are all summarized in this dictionary of data frames
    for ct, g in st_model.get_gamma().items():
        st_adata.obsm[f"{ct}_gamma"] = g

    st_adata.obsm["B cells_gamma"].head(5)

|                      | 0         | 1         | 2        | 3         | 4        |
|----------------------|-----------|-----------|----------|-----------|----------|
| AAACCGGGTAGGTACC-1-0 | -0.466953 | 0.863887  | 0.527101 | -0.598896 | 1.549486 |
| AAACCTCATGAAGTTG-1-0 | -0.088925 | 0.104010  | 0.226346 | -1.029208 | 2.068127 |
| AAAGACTGGGCGCTTT-1-0 | 1.258212  | -0.043020 | 0.500014 | -0.579836 | 0.150717 |
| AAAGGGCAGCTTGAAT-1-0 | -0.081531 | -0.308883 | 0.400200 | -1.142231 | 0.641281 |
| AAAGTCGACCCTCAGT-1-0 | -0.321124 | -0.023594 | 0.330200 | -0.556091 | 1.770934 |

Because those values may be hard to examine manually for end-users, we presented in the manuscript several methods for prioritizing the study of different cell types (based on spatially-weighted PCA and Hotspot). Below we provide the result of our automated pipeline with the spatially-weighted PCA.

More precisely, for de novo detection of spatial patterns, we study the gamma space and use a spatially-informed PCA to find the spatial axis of variation in this gamma space. We use EnrichR to functionally annotate these genes. In particular, we recover enrichment of IFN genes across monocytes as well as B cells

The function `explore_gamma_space` operates as follow, for each cell type individually:

1.  Select all the spots with proportions beyond the magnitude threshold,

2.  Calculate the spot-specific cell-type-specific embeddings gamma,

3.  Calculate the first two principal vectors of those gamma values, weighted by the spatial coordinates,

4.  Project all the embeddings (considered spots, and single-cell profiles) onto this 2D space,

5.  Map each spot (or cell) to a specific color via its 2d coordinate, using the `cmap2d` package

6.  Plot (A) the color of every spot in spatial coordinates (B) the color of every spot in sPC space (C) the color of every single cell in sPC space

7.  Calculate genes enriched in each direction and group into pathways with `EnrichR`

<!-- -->

    destvi_utils.explore_gamma_space(st_model, sc_model, ct_list=ct_list, ct_thresholds=ct_thresholds)

[![../../../\_images/41d4f52f91921652d8e8d82423ea76c2dcccbed8fda7ee29078b95069cd92ab2.png](https://docs.scvi-tools.org/en/stable/_images/41d4f52f91921652d8e8d82423ea76c2dcccbed8fda7ee29078b95069cd92ab2.png)](https://docs.scvi-tools.org/en/stable/_images/41d4f52f91921652d8e8d82423ea76c2dcccbed8fda7ee29078b95069cd92ab2.png)

```
Genes associated with SpatialPC1
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Fth1, Rpsa, Tmsb4x, Cd74, H2-Aa, H2-Ab1, Cd79a, Ptma, Rps2, Fcer2a, Chchd10, H2-Eb1, Vpreb3, Ppia, Actg1, Ftl1,
Iglc2, Pxdc1, Rpl41, Hmgb1, Rplp0, Calm1, Tubb4b, Rplp1, Tuba1a, S100a10, Actb, Crip1, Mef2c, Atp1b1, Cd200, Iglc3,
Fcmr, Tubb5, Lsp1, Stmn1, Cd81, Plk2, Vim, Junb, Spi1, Plekho1, Birc5, Gpx1, Gpr183, Igkc, Calr, H2afv, Ube2c,
H2afx
```

```
---------------------------------------------------------------------------------------
```

```
Antigen-activated B-cell receptor generation of second messengers*, Protein metabolism*, Influenza infection*,
Adaptive immune system*, BDNF signaling pathway*, Immune system*, Disease*, Cytoplasmic ribosomal proteins*,
Immunoregulatory interactions between a lymphoid and a non-lymphoid cell*, Pathogenic Escherichia coli infection*
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Ifit3, Stat1, Irf7, Slfn5, Zbp1, Rtp4, Usp18, Ifit3b, Trim30a, Isg15, Ifi47, Ifit1, Ifit2, Rsad2, Oasl2, Bst2,
Parp14, Gbp7, Rnf213, Oas3, Phf11b, Igtp, Ifi27l2a, Isg20, Eif2ak2, Serpina3g, Pkib, Lgals3bp, Gbp4, Ly6a, Ifitm3,
Herc6, Cybb, Sdc3, Plac8, Cmpk2, Mpeg1, Trafd1, Socs1, Irf1, Ms4a4c, Gbp2, Ccnd2, Phf11a, Epsti1, Serpina3f, Psmb9,
Tcf4, Ddx60, Sp140
```

```
---------------------------------------------------------------------------------------
```

```
Interferon alpha/beta signaling*, Interferon signaling*, Immune system signaling by interferons, interleukins,
prolactin, and growth hormones*, Type II interferon signaling (interferon-gamma)*, Immune system*, Interferon-gamma
signaling pathway*, Antiviral mechanism by interferon-stimulated genes*, Interferon alpha signaling regulation*,
Toll-like receptor signaling pathway regulation*, Interferon gamma signaling regulation*
```

```

```

```
Genes associated with SpatialPC2
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Cd79a, Cd74, H2-Eb1, H2-Aa, H2-Ab1, Ly6d, Ighm, Malat1, Ms4a1, Mef2c, Igkc, Fth1, Fcer2a, Vpreb3, Iglc3, Iglc2,
Napsa, Rnase6, Fcmr, Ctsh, Bcl11a, Fcrla, Hspa1b, Ly86, Jun, Icosl, Mzb1, Crip1, Serpinb1a, Itm2b, Ifi30, Slfn5,
Gm42418, Ciita, Fcgrt, Srgn, Unc93b1, Pxdc1, Ctss, Hist1h1c, Ifit3, Lsp1, Chchd10, Neat1, Id3, Cd38, Rhob, Cst3,
Pkib, Ly6a
```

```
---------------------------------------------------------------------------------------
```

```
Immune system*, Antigen-activated B-cell receptor generation of second messengers*, Innate immune system*, Antigen
processing and presentation*, Adaptive immune system*, Signaling by the B cell receptor (BCR)*, Toll receptor
cascades*, MHC class II antigen presentation*, Toll-like receptor endosomal trafficking and processing*, Complement
cascade
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Birc5, Ccna2, Tpx2, Ube2c, Mki67, Ccnb2, Rrm2, Hmmr, Cdk1, Cdca3, Kif11, Bub1, Kif4, Ncapg, Plk1, Cdca8, Ska1,
Cks1b, Ccnb1, Ncaph, Cdkn3, Kif2c, Kif22, Uhrf1, Spc24, Neil3, Pbk, Hist1h3c, Cdca5, Esco2, Top2a, Melk, Tyms,
Prc1, E2f8, Cenpf, Cdca2, Rgs10, Kif15, Kif20a, Ckap2l, Nuf2, Cenpe, Kif18b, Stmn1, Cep55, Lcp2, Nusap1, Mxd3,
Mcm10
```

```
---------------------------------------------------------------------------------------
```

```
Cell cycle*, M phase pathway*, Polo-like kinase 1 (PLK1) pathway*, DNA replication*, Aurora B signaling*, FOXM1
transcription factor network*, Kinesins*, Cyclin A/B1-associated events during G2/M transition*, Mitotic
prometaphase*, Mitotic G1-G1/S phases*
```

```

```

[![../../../\_images/f18a2a6a2f9ac8c55f5ee712d87b2769b8cc29178d6adccd65c17914117a42c0.png](https://docs.scvi-tools.org/en/stable/_images/f18a2a6a2f9ac8c55f5ee712d87b2769b8cc29178d6adccd65c17914117a42c0.png)](https://docs.scvi-tools.org/en/stable/_images/f18a2a6a2f9ac8c55f5ee712d87b2769b8cc29178d6adccd65c17914117a42c0.png)

```
Genes associated with SpatialPC1
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Ifit3, Ifit1, Isg15, Zbp1, Oasl2, Rsad2, Rtp4, Ifit3b, Irf7, Slfn5, Usp18, Igtp, Gbp7, Iigp1, Isg20, Trim30a, Gbp2,
Stat1, Parp14, Gbp4, Oas3, Herc6, Ly6a, Bst2, Rnf213, Slfn1, Ddx60, Phf11b, Cmpk2, Eif2ak2, Ifih1, Lgals3bp,
Ms4a4b, Ifi47, Trafd1, Gbp8, AW112010, Gbp5, Cd274, B2m, Gbp3, Parp12, Ifi27l2a, Epsti1, Ifit2, Ms4a4c, Psmb9,
Socs1, AW011738, Ly6c2
```

```
---------------------------------------------------------------------------------------
```

```
Interferon signaling*, Immune system signaling by interferons, interleukins, prolactin, and growth hormones*,
Interferon alpha/beta signaling*, Immune system*, Interferon-gamma signaling pathway*, Type II interferon signaling
(interferon-gamma)*, Antiviral mechanism by interferon-stimulated genes*, Interferon alpha signaling regulation*,
Toll-like receptor signaling pathway regulation*, TRAF3-dependent IRF activation pathway*
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Rplp0, Rps2, Rpsa, Ppia, Rpl41, Npm1, Actg1, Rplp1, Ptma, Eif4a1, Cd8b1, Nme2, Rps12, Ppp1r14b, Trac, Ran, Tubb5,
Mrpl12, Hspa8, Hsp90ab1, Npc2, Cd8a, Ftl1, Hspe1, Slc25a5, Npm3, Eif5a, Ehd1, Fbl, Tagln2, Dctpp1, Ube2s, Hnrnpa1,
Nme1, Nhp2, Set, Vim, Ybx1, Igfbp4, Atp5g1, Ddit4, Gapdh, Rexo2, Rgcc, C1qbp, Atp1a1, Rbbp7, Lat, Cct3, Gpx1
```

```
---------------------------------------------------------------------------------------
```

```
T cell receptor regulation of apoptosis*, Influenza infection*, Translation*, Protein metabolism*, Cytoplasmic
ribosomal proteins*, Disease*, Influenza viral RNA transcription and replication*, Myc active pathway*, Gene
expression*, Activation of mRNA upon binding of the cap-binding complex and eIFs, and subsequent binding to 43S*
```

```

```

```
Genes associated with SpatialPC2
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Ccl5, Ly6c2, Ctla2a, Cxcr3, Xcl1, Samd3, Il2rb, S100a6, 1700025G04Rik, Hopx, Il18rap, Ccr5, Cd44, Klrc2, Ahnak,
Gzmm, Plek, Klre1, Klrc1, Ctla2b, Slamf7, Lrrk1, Ifngr1, Dennd4a, Eomes, Klra7, Ifitm10, Il18r1, Ms4a4c, Klrk1,
Pglyrp1, Sidt1, Anxa2, Fasl, Itgb1, Gpr183, Ccr2, Fcer1g, Runx2, Serpina3g, Fosb, H2afz, Ccl4, Arl4d, Itm2a, Efhd2,
Gas7, Zyx, Myo1f, Klra6
```

```
---------------------------------------------------------------------------------------
```

```
Interleukin-2 signaling pathway*, Cytokine-cytokine receptor interaction*, Binding of chemokines to chemokine
receptors*, Selective expression of chemokine receptors during T-cell polarization*, Interleukin-12-mediated
signaling events*, T cell receptor regulation of apoptosis*, Interleukin-12/STAT4 pathway*, Chemokine signaling
pathway*, Leptin influence on immune response*, Peptide G-protein coupled receptors*
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Ccr9, Rgcc, Ramp1, Cd8b1, Cd3g, Itgae, Npc2, Igfbp4, Cd8a, Lef1, Ifi27l2a, Malat1, Actn2, Cd3e, Trbc2, Stat1,
Inpp4b, Cd226, Ppia, B2m, Actb, Bcl11b, Lat, Cd3d, Actn1, Plekho1, Iigp1, Itm2b, Lztfl1, Sox4, Tesc, Timp2, Gsn,
Zbp1, Gpr68, Tdrp, Dtx1, Trib2, Ifit1, Trac, Ift80, Izumo1r, Pmepa1, Slfn5, Igtp, Gbp2, Gria3, Saraf, Isg15, Art2b
```

```
---------------------------------------------------------------------------------------
```

```
T cell receptor signaling in naive CD8+ T cells*, Interleukin-12-mediated signaling events*, Immunoregulatory
interactions between a lymphoid and a non-lymphoid cell*, CTL mediated immune response against target cells*, T
helper cell surface molecules*, Generation of second messenger molecules*, Interleukin-17 signaling pathway*,
Immune system*, CD8/T cell receptor downstream pathway*, PD-1 signaling*
```

```

```

[![../../../\_images/f9eecbab7220e6c2249a718b7f34550a3db3066a650f7a6a5ff5daf418641e68.png](https://docs.scvi-tools.org/en/stable/_images/f9eecbab7220e6c2249a718b7f34550a3db3066a650f7a6a5ff5daf418641e68.png)](https://docs.scvi-tools.org/en/stable/_images/f9eecbab7220e6c2249a718b7f34550a3db3066a650f7a6a5ff5daf418641e68.png)

```
Genes associated with SpatialPC1
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Cybb, Cst3, Plac8, Itgal, Lsp1, Hp, Rnase6, Ace, Ms4a6b, Msrb1, Oas3, Ighm, Nxpe4, Ifit3, Rassf4, Ccl6, Gpr141,
Ear2, Lrp1, Smpdl3b, Ms4a6c, Ncf2, Ccl9, Ifitm3, Ms4a4c, Tnfrsf1b, Igkc, Rtp4, Spn, Ifit2, Prr5l, Hacd4, Ifitm6,
Ifit3b, Mgst1, Ifi204, Fcmr, Ly6c2, Vpreb3, Napsa, Rnf213, Pglyrp1, Mapkapk2, Ms4a1, Sat1, Mzb1, Cd300a, Nr4a1,
Tiam1, Arhgef10l
```

```
---------------------------------------------------------------------------------------
```

```
Interferon alpha/beta signaling*, Immune system*, Cross-presentation of particulate exogenous antigens
(phagosomes)*, T cell receptor regulation of apoptosis, Interferon signaling, Interleukin-2 signaling pathway, p38
MK2 pathway, Leukocyte transendothelial migration, Latent infection of Homo sapiens with Mycobacterium
tuberculosis, Adaptive immune system
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Dnase1l3, Cd63, Hebp1, Clec4n, Ppia, Csrp1, Vcam1, Itgax, Basp1, Mif, Spint1, Fabp5, Nr1h3, P2ry13, Cfp, Rgl1,
Tuba1a, Tuba1b, Cdk4, Tspan33, Sbf2, Cox5a, Plxnc1, Mmp14, Tfec, S100a1, Tspan3, C1qb, Ifi30, Tubb2a, Hspe1, Gpr68,
Asf1b, Actn1, Tuba1c, Ctsd, Kif2c, Rgs10, Tmem176a, Atpif1, Spic, Tmem176b, Cd81, Clec4a2, Apex1, Npl, Nrp2, Tubb5,
C1qc, Rgs1
```

```
---------------------------------------------------------------------------------------
```

```
Post-chaperonin tubulin folding pathway*, Cooperation of prefoldin and TriC/CCT  in actin and tubulin folding*,
Protein folding*, Pathogenic Escherichia coli infection*, Gap junction pathway*, Phagosome, Complement activation,
classical pathway, Downregulation of MTA-3 in ER-negative breast tumors, Response to elevated platelet cytosolic
calcium, G alpha (i) signaling events
```

```

```

```
Genes associated with SpatialPC2
```

```
```

```
Positively
```

```
---------------------------------------------------------------------------------------
```

```
Ifngr1, Ace, Ccl6, Spn, Samsn1, Slc16a3, Hfe, Cst3, Lgals3, Nxpe4, Ccl9, St8sia4, Sh2d1b1, Neat1, Gcnt1, Sat1,
Nabp1, Ighm, Cx3cr1, Cenpw, Hmgb2, Tppp3, Gm1673, Cd28, Atf3, Myb, Clec4a3, Hist1h1c, Ahnak, Selplg, Tnfrsf1b,
Rgcc, Adgre4, Nr4a1, Ifitm6, Trem2, Napsa, Zbtb20, Abcd2, Ly75, Ubash3a, Tox, Kdm6b, Fyb, Alcam, Mgst1, Emilin2,
Atp1a3, Fcmr, Gpx1
```

```
---------------------------------------------------------------------------------------
```

```
Cell adhesion molecules (CAMs), Activation of DNA fragmentation factor, T cell receptor regulation of apoptosis,
Interleukin-2 signaling pathway, Modulation of interferon signaling by chaperones, Th1/Th2 differentiation pathway,
Cell surface interactions at the vascular wall, Basigin interactions, Selective expression of chemokine receptors
during T-cell polarization, Inflammatory response pathway
```

```
```

```
Negatively
```

```
---------------------------------------------------------------------------------------
```

```
Cxcl9, Cfb, Scimp, Igtp, Isg15, Ctsc, Cd40, Serpina3g, Gbp4, Psme2, Batf2, Celf4, Ms4a6d, Ranbp1, Slamf8, Klrk1,
H2-DMb1, Ppa1, Pnp, Gbp2, Il1rn, Pdk3, Cd300lf, Fgl2, Ube2l6, Stat1, AW112010, Acp2, Glrx, Aif1, Dnase1l3, Psma4,
Gatm, Clic4, P2ry13, Iigp1, Batf3, Ifi30, Tspan33, Ass1, Ifit1, Cmklr1, Mmp14, Cxcl10, Il18bp, Lgals3bp, Pdlim4,
Ifi205, Trim30a, Csf2rb2
```

```
---------------------------------------------------------------------------------------
```

```
Immune system*, Interferon signaling*, Immune system signaling by interferons, interleukins, prolactin, and growth
hormones*, Thymic stromal lymphopoietin (TSLP) pathway*, Type II interferon signaling (interferon-gamma)*,
Interferon alpha/beta signaling*, Antiviral mechanism by interferon-stimulated genes*, Interleukin-4 regulation of
apoptosis*, Interferon-gamma signaling pathway*, TNF-alpha effects on cytokine activity, cell motility, and
apoptosis*
```

```

```

We anticipate this to be a valuable ressource for formulating scientific hypotheses from ST data.

## Example with B cells; and differential expression

First, we display the genes identified via the pipeline as well as Hotspot (see manuscript), using the B-cell-specific gene expression values imputed by DestVI.

    plt.figure(figsize=(8, 8))

    ct_name = "B cells"
    gene_name = ["Ifit3", "Ifit3b", "Ifit1", "Isg15", "Oas3", "Usp18", "Isg20"]

    # we must filter spots with low abundance (consult the paper for an automatic procedure)
    indices = np.where(st_adata.obsm["proportions"][ct_name].values > 0.2)[0]

    # impute genes and combine them
    specific_expression = np.sum(st_model.get_scale_for_ct(ct_name, indices=indices)[gene_name], 1)
    specific_expression = np.log(1 + 1e4 * specific_expression)

    # plot (i) background (ii) g
    plt.scatter(st_adata.obsm["location"][:, 0], st_adata.obsm["location"][:, 1], alpha=0.05)
    plt.scatter(
        st_adata.obsm["location"][indices][:, 0],
        st_adata.obsm["location"][indices][:, 1],
        c=specific_expression,
        s=10,
        cmap="Reds",
    )
    plt.colorbar()
    plt.title(f"Imputation of {gene_name} in {ct_name}")
    plt.show()

[![../../../\_images/3f2c0ac7c29872addcd240a38cd76cbb5e47183cd5ecf2a1202a358887c8d3ba.png](https://docs.scvi-tools.org/en/stable/_images/3f2c0ac7c29872addcd240a38cd76cbb5e47183cd5ecf2a1202a358887c8d3ba.png)](https://docs.scvi-tools.org/en/stable/_images/3f2c0ac7c29872addcd240a38cd76cbb5e47183cd5ecf2a1202a358887c8d3ba.png)

Second, we apply a Kolmogorov-Smirnov test on the generated counts to study the differential expression of B cells in the exposed lymph nodes, between the interfollicular area (IFA) and the rest. We display the identified IFN genes in a Volcano plot and see significant upregulation in the IFA area of exposed lymph nodes.

    ct = "B cells"
    imputation = st_model.get_scale_for_ct(ct)
    color = np.log(1 + 1e5 * imputation["Ifit3"].values)
    threshold = 4

    mask = np.logical_and(
        np.logical_or(st_adata.obs["LN"] == "TC", st_adata.obs["LN"] == "BD"),
        color > threshold,
    ).values

    mask2 = np.logical_and(
        np.logical_or(st_adata.obs["LN"] == "TC", st_adata.obs["LN"] == "BD"),
        color < threshold,
    ).values

    _ = destvi_utils.de_genes(
        st_model, mask=mask, mask2=mask2, threshold=ct_thresholds[ct], ct=ct, key="IFN_rich"
    )

    display(st_adata.uns["IFN_rich"]["de_results"].head(10))

    destvi_utils.plot_de_genes(
        st_adata,
        interesting_genes=["Ifit3", "Ifit3b", "Ifit1", "Isg15", "Oas3", "Usp18", "Isg20"],
        key="IFN_rich",
    )

|        | log2FC   | score    | pval          |
|--------|----------|----------|---------------|
| Ifit1  | 3.626171 | 0.700061 | 5.735469e-116 |
| Ifit3  | 4.100852 | 0.660979 | 2.347801e-101 |
| Ifit3b | 4.145724 | 0.660703 | 2.938096e-101 |
| Ifit2  | 3.082219 | 0.649908 | 1.705765e-97  |
| Slfn5  | 2.884517 | 0.603456 | 1.792035e-82  |
| Ifitm3 | 2.882723 | 0.594404 | 9.430130e-80  |
| Cmpk2  | 2.559185 | 0.573914 | 8.024509e-74  |
| Usp18  | 3.233653 | 0.565688 | 1.580326e-71  |
| Isg15  | 2.775119 | 0.563884 | 4.960394e-71  |
| Irf7   | 2.484594 | 0.556239 | 5.958267e-69  |

[![../../../\_images/c3eebe797da658008853ea948bf71b6774333bf132e1064f1e626f6735108d27.png](https://docs.scvi-tools.org/en/stable/_images/c3eebe797da658008853ea948bf71b6774333bf132e1064f1e626f6735108d27.png)](https://docs.scvi-tools.org/en/stable/_images/c3eebe797da658008853ea948bf71b6774333bf132e1064f1e626f6735108d27.png)
