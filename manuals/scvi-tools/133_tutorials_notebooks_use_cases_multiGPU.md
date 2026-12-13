# Train a scVI model using multiGPU

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/multiGPU.html

# Train a scVI model using multiGPU

In this simple tutorial, we will show hot to train an scvi-tools model using multiGPU.

SCVI-Tools v1.3.0 now support training on a multi GPU system, which can significantly speed up training and allow you to handle larger datasets. It is supported only on Nvidia GPUs and DDP with CUDA backend.

We will start by downloading sample dataset and perform the standrad preprocessing

    import tempfile

    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch
    from scvi.model import SCVI

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.2

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

    adata = scvi.data.heart_cell_atlas_subsampled(save_path=".")

    INFO     Downloading file at ./hca_subsampled_20k.h5ad

    sc.pp.filter_genes(adata, min_counts=3)

    adata.layers["counts"] = adata.X.copy()  # preserve counts
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    adata.raw = adata  # freeze the state in `.raw`

    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=1200,
        subset=True,
        layer="counts",
        flavor="seurat_v3",
        batch_key="cell_source",
    )

    adata

    AnnData object with n_obs × n_vars = 18641 × 1200
        obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
        var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'highly_variable_nbatches', 'variances_norm'
        uns: 'cell_type_colors', 'log1p', 'hvg'
        layers: None (.X), 'counts'

    scvi.model.SCVI.setup_anndata(
        adata,
        layer="counts",
        categorical_covariate_keys=["cell_source", "donor"],
        continuous_covariate_keys=["percent_mito", "percent_ribo"],
    )

Lets compare the runtime of a single vs multigpu (X2) train for this small dataset (2 sessions of ddp cant be run in same session so we present the result of running single GPU here)

    # model_no_multigpu = SCVI(adata)

    # import time
    # print("Single GPU SCVI train")
    # start = time.time()
    # model_no_multigpu.train(
    #    max_epochs=100,
    #    check_val_every_n_epoch=1,
    # )
    # print("done")
    # end = time.time()
    # print(f"Elapsed time: {end - start:.2f} seconds")
    # Elapsed time: 62.12 seconds

    model = SCVI(adata)

Here we will set specific parameters (accelerator, devices and strategy) to be able to run this tutorial in an interactive environment such as jupyter or colab notebooks

    datasplitter_kwargs = {}
    datasplitter_kwargs["drop_dataset_tail"] = True
    datasplitter_kwargs["drop_last"] = False

    import time

    print("multi GPU SCVI train")
    start2 = time.time()
    model.train(
        max_epochs=100,
        check_val_every_n_epoch=1,
        accelerator="gpu",
        devices=-1,
        datasplitter_kwargs=datasplitter_kwargs,
        strategy="ddp_notebook_find_unused_parameters_true",
    )
    print("done")
    end2 = time.time()
    print(f"Elapsed time: {end2 - start2:.2f} seconds")

    multi GPU SCVI train
    done
    Elapsed time: 57.74 seconds

    model

```
SCVI model with the following parameters:
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb,
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

    assert model.is_trained

Model was trained and as can be seen faster than the single GPU version. If the data was larger we would have seen this gap increase. We will continue the down stream analysis in the same manner as was previously done in other tutorials (get the latent representation, save and load the model and plot umaps of the embeddings.

    SCVI_LATENT_KEY = "X_scVI"
    latent = model.get_latent_representation()
    adata.obsm[SCVI_LATENT_KEY] = latent
    latent.shape

    (18641, 10)

    model.save("scvi_model", overwrite=True)

    model = scvi.model.SCVI.load("scvi_model", adata=adata)

    INFO     File scvi_model/model.pt already downloaded

    model

```
SCVI model with the following parameters:
n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, gene_likelihood: zinb,
latent_distribution: normal.
Training status: Trained
Model's adata is minified?: False
```

    # run PCA then generate UMAP plots
    sc.tl.pca(adata)
    sc.pp.neighbors(adata, n_pcs=30, n_neighbors=20)
    sc.tl.umap(adata, min_dist=0.3)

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

[![../../../\_images/852af458dd7fe0e5ef2d45810e8842a8ea53016d7eb89649a997623555d5e9ef.png](https://docs.scvi-tools.org/en/stable/_images/852af458dd7fe0e5ef2d45810e8842a8ea53016d7eb89649a997623555d5e9ef.png)](https://docs.scvi-tools.org/en/stable/_images/852af458dd7fe0e5ef2d45810e8842a8ea53016d7eb89649a997623555d5e9ef.png) [![../../../\_images/25e1040d46bd4e4ba886585962580890121ac83f3bff79f573cc3670dfe8b3de.png](https://docs.scvi-tools.org/en/stable/_images/25e1040d46bd4e4ba886585962580890121ac83f3bff79f573cc3670dfe8b3de.png)](https://docs.scvi-tools.org/en/stable/_images/25e1040d46bd4e4ba886585962580890121ac83f3bff79f573cc3670dfe8b3de.png)

    # use scVI latent space for UMAP generation
    sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY)
    sc.tl.umap(adata, min_dist=0.3)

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

[![../../../\_images/b53da78c3bf16b4d2a4fcfa6d6f52a4d8ff5829938bfa56bb3c9327eac881cff.png](https://docs.scvi-tools.org/en/stable/_images/b53da78c3bf16b4d2a4fcfa6d6f52a4d8ff5829938bfa56bb3c9327eac881cff.png)](https://docs.scvi-tools.org/en/stable/_images/b53da78c3bf16b4d2a4fcfa6d6f52a4d8ff5829938bfa56bb3c9327eac881cff.png) [![../../../\_images/0dcb412cd2514ff6b2a22b320754f8467477a0dc78f2f766076a77cd07931855.png](https://docs.scvi-tools.org/en/stable/_images/0dcb412cd2514ff6b2a22b320754f8467477a0dc78f2f766076a77cd07931855.png)](https://docs.scvi-tools.org/en/stable/_images/0dcb412cd2514ff6b2a22b320754f8467477a0dc78f2f766076a77cd07931855.png)

    # neighbors were already computed using scVI
    SCVI_CLUSTERS_KEY = "leiden_scVI"
    sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)

    sc.pl.umap(
        adata,
        color=[SCVI_CLUSTERS_KEY],
        frameon=False,
    )

[![../../../\_images/84bd0b26d2ed961d11ac00652d4c8c245105a75a92df0071b2dee18462b7892b.png](https://docs.scvi-tools.org/en/stable/_images/84bd0b26d2ed961d11ac00652d4c8c245105a75a92df0071b2dee18462b7892b.png)](https://docs.scvi-tools.org/en/stable/_images/84bd0b26d2ed961d11ac00652d4c8c245105a75a92df0071b2dee18462b7892b.png)
