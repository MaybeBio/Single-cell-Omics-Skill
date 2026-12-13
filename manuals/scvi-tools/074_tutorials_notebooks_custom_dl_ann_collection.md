# Train a scVI model using Anncollection dataloader wrapper

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/custom_dl/ann_collection.html

# Train a scVI model using Anncollection dataloader wrapper

In this tutorial we will show how to apply the annCollection wrapper in scvi-tools to load and train SCANVI model on several adata’s that are stored on disk

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

    import tempfile
    from pathlib import Path

    import anndata
    import gdown
    import numpy as np
    import pandas as pd
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch
    from anndata.experimental import AnnCollection
    from scipy import sparse as sp
    from scvi.dataloaders import CollectionAdapter

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.2

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

We will use 2 types of datasets : PBMC and Covid data, both from SCVI datasets repo

    # the data is from this scvi reproducibility notebook
    # https://yoseflab.github.io/scvi-tools-reproducibility/scarches_totalvi_seurat_data/
    if Path("./pbmc_seurat_v4.h5ad").exists() and Path("./covid_cite.h5ad").exists():
        print("Data already downloaded")
    else:
        gdown.download(
            url="https://drive.google.com/uc?id=1X5N9rOaIqiGxZRyr1fyZ6NpDPeATXoaC",
            output="pbmc_seurat_v4.h5ad",
            quiet=False,
        )
        gdown.download(
            url="https://drive.google.com/uc?id=1JgaXNwNeoEqX7zJL-jJD3cfXDGurMrq9",
            output="covid_cite.h5ad",
            quiet=False,
        )

## Preprocessing of the data

    covid = sc.read("covid_cite.h5ad")
    pbmc = sc.read("pbmc_seurat_v4.h5ad")

    pbmc.obs["dataset"] = "pbmc"

    covid.obs["dataset"] = "covid"

    # take annotations from the `pbmc` dataset and leave annotations in `covid` as an Unknown (test)
    covid.obs["celltype.l1"] = "Unknown"

Note covid datasets has more genes than the pbmc. We manualy inersect the correct genes.

    covid = covid[:, list(pbmc.var.index)]

    # create a fake counts layer to test training
    covid.layers["test"] = covid.X.copy()
    pbmc.layers["test"] = pbmc.X.copy()
    covid.raw = covid
    pbmc.raw = pbmc

    covid

    AnnData object with n_obs × n_vars = 57669 × 20729
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'RNA_snn_res.0.4', 'seurat_clusters', 'set', 'Resp', 'disease', 'subj_code', 'covidpt_orhealth', 'mito', 'ncount', 'nfeat', 'bust_21', 'og_clust', 'severmod_other', 'og_clusts', 'nCount_ADT', 'nFeature_ADT', 'UMAP1', 'UMAP2', 'final_clust', 'final_clust_v2', 'new_pt_id', 'Resp_og', 'final_clust_withnum', 'final_clust_review', 'Age', 'Gender', 'Gender_num', 'dataset', 'celltype.l1'
        obsm: 'pro_exp'
        layers: None (.X), 'test'

    pbmc

    AnnData object with n_obs × n_vars = 161764 × 20729
        obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'dataset'
        obsm: 'protein_counts'
        layers: None (.X), 'test'

    # create an AnnCollection on a subset of the data
    # we're subsetting purely for speed
    adata = AnnCollection(
        [covid, pbmc],
        join_vars="inner",
        join_obs="inner",
        label="dataset",
    )
    adata

    AnnCollection object with n_obs × n_vars = 219433 × 20729
      constructed from 2 AnnData objects
        view of layers: None (.X), 'test'
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'

    collection_adapter = CollectionAdapter(adata)
    collection_adapter

    Adapter for:
    AnnCollection object with n_obs × n_vars = 219433 × 20729
      constructed from 2 AnnData objects
        view of layers: None (.X), 'test'
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'

    collection_adapter.adatas[0].X

    <Compressed Sparse Row sparse matrix of dtype 'float32'
        with 119919378 stored elements and shape (57669, 20729)>

But in this case we will run HVG selection first for both adatas together

    # have an object of 2 adatas from the collection concatenated together
    adatas = anndata.concat([collection_adapter.adatas[0], collection_adapter.adatas[1]])

we will do the usuall HVG selection and count transformation on the data

    sc.pp.filter_genes(adatas, min_counts=3)

    sc.pp.normalize_total(adatas, target_sum=1e4)
    sc.pp.log1p(adatas)

    sc.pp.highly_variable_genes(
        adatas,
        n_top_genes=1000,
        subset=True,
        layer="test",
        flavor="seurat_v3",
        batch_key="dataset",
    )

    adatas

    AnnData object with n_obs × n_vars = 219433 × 1000
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
        var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'highly_variable_nbatches', 'variances_norm'
        uns: 'log1p', 'hvg'
        layers: None (.X), 'test'

We can now save the adatas to disk to be used in anncollection

    adatas[adatas.obs.dataset == "covid"]

    View of AnnData object with n_obs × n_vars = 57669 × 1000
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
        var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'highly_variable_nbatches', 'variances_norm'
        uns: 'log1p', 'hvg'
        layers: None (.X), 'test'

    adatas[adatas.obs.dataset == "pbmc"].write("pbmc_subset.h5ad")

    adatas[adatas.obs.dataset == "covid"].write("covid_subset.h5ad")

## Reload data after preprocessing into an AnndataCollection

    # we load the adataq in backed disk mode
    covid_subset = sc.read("covid_subset.h5ad", backed="r")
    pbmc_subset = sc.read("pbmc_subset.h5ad", backed="r")

Note that our count data is in a sparse form, which is the only one supported currently when using the AnnCollection Wrapper in SCVI-Tools

    # create an AnnCollection on a subset of the adata's
    adata = AnnCollection(
        [covid_subset, pbmc_subset],
        join_vars="inner",
        join_obs="inner",
        label="dataset",
    )
    print(adata)

    AnnCollection object with n_obs × n_vars = 219433 × 1000
      constructed from 2 AnnData objects
        view of layers: None (.X), 'test'
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'

### Build a wrapper AnnData around the collection

    collection_adapter = CollectionAdapter(adata)
    collection_adapter

    Adapter for:
    AnnCollection object with n_obs × n_vars = 219433 × 1000
      constructed from 2 AnnData objects
        view of layers: None (.X), 'test'
        obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'

    sp.issparse(collection_adapter.layers["test"])

    True

    scvi.model.SCANVI.setup_anndata(
        collection_adapter,
        layer="test",
        batch_key="dataset",
        labels_key="celltype.l1",
        unlabeled_category="Unknown",
    )

    model = scvi.model.SCANVI(collection_adapter, n_latent=10)

    # we're only training for a few epochs to show it works
    model.train(max_epochs=25, early_stopping=True)

    INFO     Training for 25 epochs.

    SCANVI_LATENT_KEY = "X_scanVI"
    latent = model.get_latent_representation()
    latent.shape

    (219433, 10)

    adatas.obsm[SCANVI_LATENT_KEY] = latent

Generate predictions that will include the covid unknown cells types

    predictions = model.predict(collection_adapter)

    adatas.obs["predictions_scanvi"] = predictions

    adata.obs["predictions_scanvi"] = predictions

    collection_adapter.obs["predictions_scanvi"] = predictions

Lets compare the PCA vs SCANVI Integrations UMAP results. In order to show the UMAP’s we will save the generated embeddings in the adatas object.

    # run PCA then generate UMAP plots
    sc.tl.pca(adatas)
    sc.pp.neighbors(adatas, n_pcs=30, n_neighbors=20)
    sc.tl.umap(adatas, min_dist=0.3)

    sc.pl.umap(
        adatas,
        color=["predictions_scanvi", "dataset"],
        frameon=False,
    )

[![../../../\_images/95d6d2c1f0116e5725dec60f43d8770606e1b924591255574b7cea922eca8384.png](https://docs.scvi-tools.org/en/stable/_images/95d6d2c1f0116e5725dec60f43d8770606e1b924591255574b7cea922eca8384.png)](https://docs.scvi-tools.org/en/stable/_images/95d6d2c1f0116e5725dec60f43d8770606e1b924591255574b7cea922eca8384.png)

And for SCANVI Intgeration

    # use scVI latent space for UMAP generation
    sc.pp.neighbors(adatas, use_rep=SCANVI_LATENT_KEY)
    sc.tl.umap(adatas, min_dist=0.3)

    sc.pl.umap(
        adatas,
        color=["predictions_scanvi", "dataset"],
        frameon=False,
    )

[![../../../\_images/d5fe2f69631660520f5611a9e3821d0b952737b2a722ed8dba81c306588ab658.png](https://docs.scvi-tools.org/en/stable/_images/d5fe2f69631660520f5611a9e3821d0b952737b2a722ed8dba81c306588ab658.png)](https://docs.scvi-tools.org/en/stable/_images/d5fe2f69631660520f5611a9e3821d0b952737b2a722ed8dba81c306588ab658.png)

    # neighbors were already computed using scVI
    SCVI_CLUSTERS_KEY = "leiden_scVI"
    sc.tl.leiden(adatas, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)

    sc.pl.umap(
        adatas,
        color=[SCVI_CLUSTERS_KEY],
        frameon=False,
    )

[![../../../\_images/109db1825cda36d0c155c6fb0728a1f664b08f7ba265792b73205f81334c6ed5.png](https://docs.scvi-tools.org/en/stable/_images/109db1825cda36d0c155c6fb0728a1f664b08f7ba265792b73205f81334c6ed5.png)](https://docs.scvi-tools.org/en/stable/_images/109db1825cda36d0c155c6fb0728a1f664b08f7ba265792b73205f81334c6ed5.png)

Confusion Matrix

    df = adatas.obs.groupby(["celltype.l1", "predictions_scanvi"]).size().unstack(fill_value=0)
    norm_df = df / df.sum(axis=0)
    import matplotlib.pyplot as plt

    plt.figure(figsize=(8, 8))
    _ = plt.pcolor(norm_df)
    _ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
    _ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
    plt.xlabel("Predicted")
    plt.ylabel("Observed")

    Text(0, 0.5, 'Observed')

[![../../../\_images/e7b5689688098cb78a6112562911b4a364601ac2bdda5ed19ed66dc5b913ba11.png](https://docs.scvi-tools.org/en/stable/_images/e7b5689688098cb78a6112562911b4a364601ac2bdda5ed19ed66dc5b913ba11.png)](https://docs.scvi-tools.org/en/stable/_images/e7b5689688098cb78a6112562911b4a364601ac2bdda5ed19ed66dc5b913ba11.png)

    pd.crosstab(adatas.obs["celltype.l1"], adatas.obs["predictions_scanvi"])

| predictions_scanvi | B     | CD4 T | CD8 T | DC   | Mono  | NK    | other | other T |
|--------------------|-------|-------|-------|------|-------|-------|-------|---------|
| celltype.l1        |       |       |       |      |       |       |       |         |
| B                  | 13798 | 0     | 1     | 0    | 1     | 0     | 0     | 0       |
| CD4 T              | 2     | 40910 | 56    | 0    | 0     | 3     | 5     | 25      |
| CD8 T              | 0     | 444   | 24953 | 0    | 2     | 31    | 1     | 38      |
| DC                 | 0     | 0     | 0     | 3445 | 143   | 0     | 1     | 0       |
| Mono               | 0     | 2     | 1     | 2    | 49001 | 0     | 3     | 1       |
| NK                 | 0     | 9     | 5     | 0    | 1     | 18647 | 0     | 2       |
| Unknown            | 5679  | 11411 | 4911  | 5832 | 14132 | 7656  | 7227  | 821     |
| other              | 2     | 76    | 17    | 0    | 318   | 12    | 3013  | 4       |
| other T            | 0     | 136   | 94    | 0    | 2     | 30    | 0     | 6527    |

## Compare results

    from scib_metrics.benchmark import Benchmarker

    bm = Benchmarker(
        adatas[list(np.random.choice(np.arange(adatas.n_obs), size=10000, replace=False)), :],
        batch_key="dataset",
        label_key="predictions_scanvi",
        embedding_obsm_keys=["X_pca", "X_scanVI"],
        n_jobs=-1,
    )
    bm.benchmark()

    bm.plot_results_table(min_max_scale=False)

[![../../../\_images/53ca58ea793736a4f9a3345dcab21c4447ea5e751379a8c3fa00e0a69e80b241.png](https://docs.scvi-tools.org/en/stable/_images/53ca58ea793736a4f9a3345dcab21c4447ea5e751379a8c3fa00e0a69e80b241.png)](https://docs.scvi-tools.org/en/stable/_images/53ca58ea793736a4f9a3345dcab21c4447ea5e751379a8c3fa00e0a69e80b241.png)

    <plottable.table.Table at 0x78c89839f620>

Save and load model

    model.save("model_scanvi_anncollection", save_anndata=False, overwrite=True)

    # Load model again
    loaded_model = scvi.model.SCANVI.load("model_scanvi_anncollection", adata=collection_adapter)
    loaded_model

    INFO     File model_scanvi_anncollection/model.pt already downloaded

```
ScanVI Model with the following params:
unlabeled_category: Unknown, n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene,
gene_likelihood: zinb
Training status: Trained
Model's adata is minified?: False
```

    # We can continue training the loaded model
    loaded_model.train(max_epochs=1)

    INFO     Training for 1 epochs.

    # loaded_model.registry
