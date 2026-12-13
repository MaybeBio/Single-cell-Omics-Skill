# Disentangled representation learning with DRVI

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/DRVI_pipeline.html

# Disentangled representation learning with DRVI

DRVI ([Moinfar & Theis, 2024](https://doi.org/10.1101/2024.11.06.622266)) is an unsupervised deep generative model that learns an **interpretable, disentangled** latent representation of single-cell omics data. Disentanglement is induced in the decoder: the latent is split into distinct groups that are decoded separately and aggregated, so each factor tends to capture a distinct, biologically meaningful axis of variation.

In this notebook we analyze an immune dataset of 9 batches from four human peripheral blood and bone marrow studies with 16 annotated cell types, training DRVI with 128 latent dimensions, to showcase:

- How to train DRVI

- How to inspect the latent space (vanished dimensions, UMAP, heatmap)

- How to run the interpretability pipeline and link latent dimensions to genes

The model in this tutorial is imported entirely from scvi-tools (`scvi.external.DRVI`). But the visualization helpers (`drvi.utils.pl.*`) come from the companion [`drvi-py`](https://github.com/theislab/drvi) package, installed with `pip install drvi-py`.

Note

Running the following cell is necessary if running in Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

To install drvi-py package

    !pip install --quiet drvi-py

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

## Imports

    import os
    import tempfile
    import warnings

    warnings.filterwarnings("ignore")

    import anndata as ad

    # Helper functions from drvi-py package
    import drvi
    import scanpy as sc
    import scvi
    from matplotlib import pyplot as plt
    from scvi.external import DRVI

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)
    print("Last run with drvi version:", drvi.__version__)

    Last run with scvi-tools version: 1.5.2
    Last run with drvi version: 0.2.8

    sc.set_figure_params(figsize=(4, 4), frameon=False)
    save_dir = tempfile.TemporaryDirectory()
    plt.rcParams["figure.dpi"] = 100
    %config InlineBackend.print_figure_kwargs={'facecolor': 'w'}
    %config InlineBackend.figure_format='retina'

## Download and load data

We use the immune dataset (Luecken et al.) hosted on SCVERSE S3. The `Villani` batch is already removed because it contains non-count values, and 2000 batch-aware highly variable genes are selected.

    adata_path = os.path.join(save_dir.name, "immune_hvg.h5ad")
    adata = sc.read(
        adata_path, backup_url="https://exampledata.scverse.org/scvi-tools/Immune_HVG_human.h5ad"
    )
    adata

    AnnData object with n_obs × n_vars = 32484 × 2000
        obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue'
        uns: 'batch_colors', 'final_annotation_colors', 'log1p', 'neighbors', 'pca', 'umap'
        obsm: 'X_pca', 'X_umap'
        varm: 'PCs'
        obsp: 'connectivities', 'distances'
        layers: 'counts', None (.X)

## Train DRVI

We register the count layer with `scvi.external.DRVI.setup_anndata` and train a model with 128 latent dimensions and two hidden layers of width 128 in both the encoder and the decoder. By default DRVI splits every latent dimension (`n_split_latent = n_latent`) with `split_map` splitting and `logsumexp` aggregation — the fully disentangled setting.

DRVI’s general hyperparameters are **fully compatible with scVI** (encoder width/depth, likelihood, covariate handling, and training arguments carry over directly). DRVI expects count data and uses a negative-binomial likelihood by default. Provide additional covariates via `categorical_covariate_keys` / `continuous_covariate_keys` in `setup_anndata` if needed. Depending on the data and modality, users can also choose other appropriate likelihoods such as Normal (needs library- and log-normalized data) or Poisson. Please refer to the API documentation for hyperparameter choices.

    DRVI.setup_anndata(
        adata,
        layer="counts",
        batch_key="batch",
    )

    model = DRVI(
        adata,
        n_latent=128,
        n_hidden=128,
        n_layers=2,
        # depending on the variability of gene dispersions use 'gene' (default) or 'gene-batch'
        # dispersion='gene-batch',
    )
    model

    INFO     The model has been initialized

```
Model with the following params:
  n_latent: 128
  n_split_latent: 128
  split_method: 'split_map'
  split_aggregation: 'logsumexp'. gene_likelihood: 'pnb'
Training status: Not Trained
Model's adata is minified?: False
```

    n_epochs = 400
    model.train(
        max_epochs=n_epochs,
        plan_kwargs={"n_epochs_kl_warmup": n_epochs},
    )

    model_path = os.path.join(save_dir.name, "drvi_model")
    model.save(model_path, overwrite=True)
    # model = DRVI.load(model_path, adata)

## Latent space and interpretability scores

We store the latent representation in a new `AnnData` object (`embed`), where each factor is a latent dimension. `DRVI.set_latent_dimension_stats` annotates `embed.var` with per-dimension statistics (reconstruction effect, vanished status, ordering, min/max), and `DRVI.calculate_interpretability_scores` stores per-gene scores in `embed.varm`. The scores are calculated as follows:

- **OOD** (out-of-distribution): traverses each latent dimension through the decoder.

- **IND** (in-distribution): averages each dimension’s effect over the observed cells.

**Note:** The order of latent dimensions (DR 1, DR 2, …) is different from the order of columns in `embed`. Use `embed.var['title']`.

    embed = ad.AnnData(model.get_latent_representation(), obs=adata.obs.copy())

    model.set_latent_dimension_stats(embed, vanished_threshold=0.5)
    model.calculate_interpretability_scores(embed, "OOD")
    model.calculate_interpretability_scores(embed, "IND")

    sc.pp.neighbors(embed, n_neighbors=10, use_rep="X", n_pcs=embed.X.shape[1])
    sc.tl.umap(embed, spread=1.0, min_dist=0.5, random_state=123)
    embed

    AnnData object with n_obs × n_vars = 32484 × 128
        obs: 'batch', 'chemistry', 'data_type', 'dpt_pseudotime', 'final_annotation', 'mt_frac', 'n_counts', 'n_genes', 'sample_ID', 'size_factors', 'species', 'study', 'tissue', '_scvi_batch', '_scvi_labels'
        var: 'original_dim_id', 'reconstruction_effect', 'order', 'max_value', 'mean', 'min', 'max', 'std', 'std_abs', 'title', 'vanished', 'vanished_positive_direction', 'vanished_negative_direction'
        uns: 'neighbors', 'umap'
        obsm: 'X_umap'
        varm: 'OOD_min_possible_positive', 'OOD_min_possible_negative', 'OOD_max_possible_positive', 'OOD_max_possible_negative', 'OOD_combined_positive', 'OOD_combined_negative', 'IND_max_positive', 'IND_max_negative', 'IND_linear_weighted_mean_positive', 'IND_linear_weighted_mean_negative', 'IND_exp_weighted_mean_positive', 'IND_exp_weighted_mean_negative'
        obsp: 'connectivities', 'distances'
        layers: None (.X)

    sc.pl.umap(embed, color=["batch", "final_annotation"], ncols=1, frameon=False)

[![../../../\_images/53a25bbf0132290b4a9f5a6eb4193c6a98a45997e931beb06a4d43ab145f7aa5.png](https://docs.scvi-tools.org/en/stable/_images/53a25bbf0132290b4a9f5a6eb4193c6a98a45997e931beb06a4d43ab145f7aa5.png)](https://docs.scvi-tools.org/en/stable/_images/53a25bbf0132290b4a9f5a6eb4193c6a98a45997e931beb06a4d43ab145f7aa5.png)

### Latent dimension stats

    embed.var.sort_values("reconstruction_effect", ascending=False)[:5]

|     | original_dim_id | reconstruction_effect | order | max_value | mean      | min       | max      | std      | std_abs  | title | vanished | vanished_positive_direction | vanished_negative_direction |
|-----|-----------------|-----------------------|-------|-----------|-----------|-----------|----------|----------|----------|-------|----------|-----------------------------|-----------------------------|
| 83  | 83              | 44415404.0            | 0     | 2.436221  | -0.140901 | -2.436221 | 2.045359 | 0.922871 | 0.452747 | DR 1  | False    | False                       | False                       |
| 55  | 55              | 9569514.0             | 1     | 3.346653  | 0.035152  | -3.346653 | 1.483498 | 0.794375 | 0.622662 | DR 2  | False    | False                       | False                       |
| 31  | 31              | 8153476.0             | 2     | 3.686217  | -0.030319 | -2.142570 | 3.686217 | 0.845808 | 0.569193 | DR 3  | False    | False                       | False                       |
| 109 | 109             | 8009532.5             | 3     | 3.188157  | 0.014266  | -3.188157 | 1.340173 | 0.832103 | 0.535469 | DR 4  | False    | False                       | False                       |
| 17  | 17              | 7732248.0             | 4     | 4.226574  | -0.035316 | -4.226574 | 1.037524 | 0.719672 | 0.615889 | DR 5  | False    | False                       | False                       |

    drvi.utils.pl.plot_latent_dimension_stats(embed, ncols=2)

[![../../../\_images/ec545901e84b98597ba10c5a4f6e0f0a5e27058ba90e4d8593d263477b4b5aa0.png](https://docs.scvi-tools.org/en/stable/_images/ec545901e84b98597ba10c5a4f6e0f0a5e27058ba90e4d8593d263477b4b5aa0.png)](https://docs.scvi-tools.org/en/stable/_images/ec545901e84b98597ba10c5a4f6e0f0a5e27058ba90e4d8593d263477b4b5aa0.png)

The same plot after removing vanished (inactive) dimensions:

    drvi.utils.pl.plot_latent_dimension_stats(embed, ncols=2, remove_vanished=True)

[![../../../\_images/24548b94e30bea39ba6329a48d157aaaa3ad227ab706bc5ce30a88dfa3f9cc10.png](https://docs.scvi-tools.org/en/stable/_images/24548b94e30bea39ba6329a48d157aaaa3ad227ab706bc5ce30a88dfa3f9cc10.png)](https://docs.scvi-tools.org/en/stable/_images/24548b94e30bea39ba6329a48d157aaaa3ad227ab706bc5ce30a88dfa3f9cc10.png)

### Plot latent dimensions

By default vanished dimensions are not plotted.

#### On the latent UMAP

    drvi.utils.pl.plot_latent_dims_in_umap(embed)

[![../../../\_images/c7da0db50c8cb30d2488fafb8ef910f8c2c5af642bb9b61b0f0fa94a691de457.png](https://docs.scvi-tools.org/en/stable/_images/c7da0db50c8cb30d2488fafb8ef910f8c2c5af642bb9b61b0f0fa94a691de457.png)](https://docs.scvi-tools.org/en/stable/_images/c7da0db50c8cb30d2488fafb8ef910f8c2c5af642bb9b61b0f0fa94a691de457.png)

#### As a heatmap

Heatmaps are useful to relate latent dimensions to known categories of the data. Dimensions can optionally be sorted by the category they are most relevant to.

    drvi.utils.pl.plot_latent_dims_in_heatmap(embed, "final_annotation")

[![../../../\_images/e279b827ebc82ab9b573c0d9ae1595733a04bce1a058fcb93276e9b01f319711.png](https://docs.scvi-tools.org/en/stable/_images/e279b827ebc82ab9b573c0d9ae1595733a04bce1a058fcb93276e9b01f319711.png)](https://docs.scvi-tools.org/en/stable/_images/e279b827ebc82ab9b573c0d9ae1595733a04bce1a058fcb93276e9b01f319711.png)

    drvi.utils.pl.plot_latent_dims_in_heatmap(embed, "final_annotation", sort_by_categorical=True)

[![../../../\_images/19d2f4b256c7dd4cba81511e8ad5c77ca398a9c68f51c04bb41bfc7b018aee12.png](https://docs.scvi-tools.org/en/stable/_images/19d2f4b256c7dd4cba81511e8ad5c77ca398a9c68f51c04bb41bfc7b018aee12.png)](https://docs.scvi-tools.org/en/stable/_images/19d2f4b256c7dd4cba81511e8ad5c77ca398a9c68f51c04bb41bfc7b018aee12.png)

## Interpretability

The per-gene scores were already computed above and live in `embed.varm`.

    embed.varm

    AxisArrays with keys: 'OOD_min_possible_positive', 'OOD_min_possible_negative', 'OOD_max_possible_positive', 'OOD_max_possible_negative', 'OOD_combined_positive', 'OOD_combined_negative', 'IND_max_positive', 'IND_max_negative', 'IND_linear_weighted_mean_positive', 'IND_linear_weighted_mean_negative', 'IND_exp_weighted_mean_positive', 'IND_exp_weighted_mean_negative'

### Out-of-distribution (OOD) scores

The default `OOD_combined` score combines the maximum effect and the specificity of each gene per dimension, which makes it our suggested score for finding the most specific genes of a program. If human-readable gene symbols live in a column of `adata.var`, pass it as `gene_symbols=...`.

All scores can be obtained as a DataFrame (genes × dimensions). This includes all non-vanished dimensions / directions.

    gene_scores_df = model.get_interpretability_scores(embed, adata)
    gene_scores_df.iloc[:10, :10]

| title  | DR 1+        | DR 1-    | DR 2+        | DR 2-    | DR 3+    | DR 3-        | DR 4+        | DR 4-    | DR 5+        | DR 5-    |
|--------|--------------|----------|--------------|----------|----------|--------------|--------------|----------|--------------|----------|
| index  |              |          |              |          |          |              |              |          |              |          |
| TCL1A  | 0.000000e+00 | 0.003133 | 4.309994e-11 | 2.289335 | 0.000205 | 0.000000e+00 | 0.000000e+00 | 0.000226 | 3.914592e-09 | 0.002138 |
| IGLL5  | 0.000000e+00 | 0.000067 | 0.000000e+00 | 0.075762 | 0.000124 | 2.779012e-12 | 0.000000e+00 | 0.000062 | 0.000000e+00 | 0.000017 |
| PTGDS  | 0.000000e+00 | 0.000447 | 2.868773e-06 | 0.000002 | 0.000277 | 5.954664e-11 | 1.255785e-09 | 0.000022 | 0.000000e+00 | 0.926760 |
| GZMB   | 7.811549e-11 | 0.003999 | 2.961550e-08 | 0.000487 | 0.000366 | 1.018384e-08 | 2.408115e-09 | 0.000168 | 3.755354e-09 | 1.862986 |
| PPBP   | 0.000000e+00 | 0.000170 | 5.613553e-09 | 0.000022 | 0.000188 | 7.964142e-10 | 2.240995e-09 | 0.000015 | 1.087645e-08 | 0.000015 |
| CD79A  | 0.000000e+00 | 0.004561 | 2.359128e-10 | 0.999775 | 0.000621 | 4.010023e-08 | 5.175523e-07 | 0.000064 | 1.970845e-08 | 0.000440 |
| FGFBP2 | 4.279678e-11 | 0.006227 | 5.927157e-08 | 0.001176 | 0.000218 | 6.488234e-10 | 9.972104e-10 | 0.000480 | 3.588260e-09 | 6.203718 |
| FCGR3A | 9.497146e-10 | 0.005673 | 6.718531e-08 | 0.000375 | 0.002054 | 4.100409e-08 | 3.861639e-09 | 0.004868 | 1.251818e-10 | 1.006351 |
| GNLY   | 6.529414e-10 | 0.013780 | 8.753713e-07 | 0.002938 | 0.002400 | 2.157776e-09 | 1.265436e-08 | 0.000981 | 3.380819e-09 | 2.796350 |
| GZMH   | 2.890425e-10 | 0.007238 | 4.358973e-08 | 0.001173 | 0.001058 | 1.106426e-09 | 2.205171e-09 | 0.000139 | 2.727145e-09 | 1.703878 |

    drvi.utils.pl.plot_interpretability_scores(gene_scores_df, score_threshold=0.1)

[![../../../\_images/2016f0c974babb9f72b998f0db48134cfcb1d8ef567d1d0f5d0b55271d0c7d3b.png](https://docs.scvi-tools.org/en/stable/_images/2016f0c974babb9f72b998f0db48134cfcb1d8ef567d1d0f5d0b55271d0c7d3b.png)](https://docs.scvi-tools.org/en/stable/_images/2016f0c974babb9f72b998f0db48134cfcb1d8ef567d1d0f5d0b55271d0c7d3b.png)

We can dig into individual dimensions: visualize a dimension on the UMAP (directional, so `+` and `-` are shown separately) and color the cells by its top genes. The exact dimension titles vary with the run and initialization.

    # copy the latent UMAP onto the original (gene-level) AnnData
    adata.obsm["X_drvi_umap"] = embed[adata.obs.index].obsm["X_umap"]

    # We only show a few interpretable dimensions
    for dim_title in gene_scores_df.columns[:4]:
        if gene_scores_df[dim_title].max() < 0.1:
            continue
        top_genes = gene_scores_df[dim_title].sort_values(ascending=False).index.to_list()[:4]
        print(dim_title)
        drvi.utils.pl.plot_latent_dims_in_umap(embed, dim_subset=[dim_title], directional=True)
        sc.pl.embedding(adata, "X_drvi_umap", color=top_genes, frameon=False)

    DR 1-
    DR 2-

[![../../../\_images/abd7f743e706636b4d1f44f412b5990b955ecfe39828376670d18d837d3593da.png](https://docs.scvi-tools.org/en/stable/_images/abd7f743e706636b4d1f44f412b5990b955ecfe39828376670d18d837d3593da.png)](https://docs.scvi-tools.org/en/stable/_images/abd7f743e706636b4d1f44f412b5990b955ecfe39828376670d18d837d3593da.png) [![../../../\_images/f5588c0d608435dc8010e88ba26659207535c0baed1d271cfe5c3cf0014d67a5.png](https://docs.scvi-tools.org/en/stable/_images/f5588c0d608435dc8010e88ba26659207535c0baed1d271cfe5c3cf0014d67a5.png)](https://docs.scvi-tools.org/en/stable/_images/f5588c0d608435dc8010e88ba26659207535c0baed1d271cfe5c3cf0014d67a5.png) [![../../../\_images/3dcc825e247d37e157b81afebc5297d1822ce7292f79d6a107b20d4defff6a92.png](https://docs.scvi-tools.org/en/stable/_images/3dcc825e247d37e157b81afebc5297d1822ce7292f79d6a107b20d4defff6a92.png)](https://docs.scvi-tools.org/en/stable/_images/3dcc825e247d37e157b81afebc5297d1822ce7292f79d6a107b20d4defff6a92.png) [![../../../\_images/529a223ee497bf8d8ef066d7ca327ad40d9ffc3b48873fa4e6f8ebd6f59591ed.png](https://docs.scvi-tools.org/en/stable/_images/529a223ee497bf8d8ef066d7ca327ad40d9ffc3b48873fa4e6f8ebd6f59591ed.png)](https://docs.scvi-tools.org/en/stable/_images/529a223ee497bf8d8ef066d7ca327ad40d9ffc3b48873fa4e6f8ebd6f59591ed.png)

### In-distribution (IND) scores

The IND scores average each dimension’s effect on each gene over all cells. Because genes are not filtered for uniqueness, broadly affected genes also keep high scores, giving a complete view of how each factor influences the transcriptome.

    gene_scores_df_ind = model.get_interpretability_scores(
        embed, adata, key="IND_linear_weighted_mean"
    )
    gene_scores_df_ind.iloc[:10, :10]

| title  | DR 1+    | DR 1-    | DR 2+    | DR 2-    | DR 3+    | DR 3-    | DR 4+    | DR 4-    | DR 5+    | DR 5-    |
|--------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|
| index  |          |          |          |          |          |          |          |          |          |          |
| TCL1A  | 0.000355 | 2.471832 | 0.000962 | 7.154480 | 0.691778 | 0.001833 | 0.001135 | 0.905490 | 0.000176 | 1.919408 |
| IGLL5  | 0.000122 | 2.234208 | 0.000068 | 4.317388 | 0.689450 | 0.000366 | 0.000047 | 0.593979 | 0.000005 | 1.207594 |
| PTGDS  | 0.000053 | 2.392177 | 0.081468 | 0.479591 | 1.033482 | 0.000978 | 0.001609 | 0.523217 | 0.000010 | 6.070290 |
| GZMB   | 0.000913 | 2.590412 | 0.015469 | 1.851061 | 0.722530 | 0.012504 | 0.003871 | 0.668502 | 0.000006 | 6.304196 |
| PPBP   | 0.000370 | 1.969193 | 0.011190 | 1.084314 | 1.148769 | 0.000165 | 0.000735 | 0.359083 | 0.000191 | 0.883197 |
| CD79A  | 0.000347 | 3.027279 | 0.000076 | 5.998997 | 1.088884 | 0.012005 | 0.011903 | 0.544897 | 0.000083 | 1.611133 |
| FGFBP2 | 0.000493 | 2.596252 | 0.017443 | 1.596352 | 0.525191 | 0.000980 | 0.000185 | 0.897377 | 0.000005 | 6.622085 |
| FCGR3A | 0.001974 | 2.422057 | 0.022448 | 1.184167 | 0.790436 | 0.005454 | 0.004417 | 1.237115 | 0.000003 | 5.820592 |
| GNLY   | 0.000982 | 2.473941 | 0.026626 | 1.735915 | 1.095028 | 0.001558 | 0.003187 | 0.664662 | 0.000006 | 5.738505 |
| GZMH   | 0.001649 | 2.206982 | 0.014847 | 1.260095 | 0.793981 | 0.002814 | 0.002152 | 0.397661 | 0.000003 | 5.430239 |

    drvi.utils.pl.plot_interpretability_scores(gene_scores_df_ind)

[![../../../\_images/851340f514c761ed2045b85445aa781ca601733ff3ef96bb71fed94fe258e6f2.png](https://docs.scvi-tools.org/en/stable/_images/851340f514c761ed2045b85445aa781ca601733ff3ef96bb71fed94fe258e6f2.png)](https://docs.scvi-tools.org/en/stable/_images/851340f514c761ed2045b85445aa781ca601733ff3ef96bb71fed94fe258e6f2.png)

## Identification of programs

Once the top relevant genes of a dimension are known, the corresponding biological program can be identified using external information such as existing annotations, expert examination, gene-set enrichment analysis (GSEA), the literature, or automated annotation tools. Because this supervised information is never given to the model, the quality of the discovered signatures is neither affected nor biased by it — unidentified dimensions with high gene scores are promising candidates for further investigation.

## More resources

This notebook covered the core DRVI workflow. For more:

- **More tutorials** — the DRVI documentation hosts additional tutorials (e.g. identification of rare cell types and mapping query data onto a DRVI reference): https://drvi.readthedocs.io/latest/tutorials/

- **`drvi-py` package** — beyond the plotting helpers used here, the companion [`drvi-py`](https://github.com/theislab/drvi) package (`pip install drvi-py`) provides more utility functions for latent-space analysis. See the [API documentation](https://drvi.readthedocs.io/) for the full set of tools and plotting functions.
