# Linearly decoded VAE

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/linear_decoder.html

# Linearly decoded VAE

This notebook shows how to use the ‘linearly decoded VAE’ model which explicitly links latent variables of cells to genes.

The scVI model learns low-dimensional latent representations of cells which get mapped to parameters of probability distributions which can generate counts consistent to what is observed from data. In the standard version of scVI these parameters for each gene and cell arise from applying neural networks to the latent variables. Neural networks are flexible and can represent non-linearities in the data. This comes at a price, there is no direct link between a latent variable dimension and any potential set of genes which would covary across it.

The `LDVAE` model replaces the neural networks with linear functions. Now a higher value along a latent dimension will directly correspond to higher expression of the genes with high weights assigned to that dimension.

This leads to a generative model comparable to probabilistic PCA or factor analysis, but generates counts rather than real numbers. Using the framework of scVI also allows variational inference which scales to very large datasets and can make use of GPUs for additional speed.

This notebook demonstrates how to fit an `LDVAE` model to scRNA-seq data, plot the latent variables, and interpret which genes are linked to latent variables.

As an example, we use the PBMC 10K from 10x Genomics.

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    import os
    import tempfile

    import matplotlib.pyplot as plt
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.4.2

Note

You can modify `save_dir` below to change where the data files for this tutorial are saved.

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

## Initialization

Load data and select the top 1000 variable genes with seurat_v3 method

    adata_path = os.path.join(save_dir.name, "pbmc_10k_protein_v3.h5ad")
    adata = sc.read(
        adata_path,
        backup_url="https://github.com/YosefLab/scVI-data/raw/master/pbmc_10k_protein_v3.h5ad?raw=true",
    )

    adata

    AnnData object with n_obs × n_vars = 6855 × 16727
        obs: 'n_genes', 'percent_mito', 'n_counts'
        var: 'n_cells', 'highly_variable', 'encode', 'hvg_encode'
        uns: 'protein_names'
        obsm: 'protein_expression'

    adata.layers["counts"] = adata.X.copy()  # preserve counts
    sc.pp.normalize_total(adata, target_sum=10e4)
    sc.pp.log1p(adata)
    adata.raw = adata  # freeze the state in `.raw`

    sc.pp.highly_variable_genes(
        adata, flavor="seurat_v3", layer="counts", n_top_genes=1000, subset=True
    )

## Create and fit `LDVAE` model

First subsample 1,000 genes from the original data.

Then we initialize an `LinearSCVI` model. Here we set the latent space to have 10 dimensions.

    scvi.model.LinearSCVI.setup_anndata(adata, layer="counts")
    model = scvi.model.LinearSCVI(adata, n_latent=10)

    model.train(max_epochs=250, plan_kwargs={"lr": 5e-3}, check_val_every_n_epoch=10)

Inspecting the convergence

    train_elbo = model.history["elbo_train"][1:]
    test_elbo = model.history["elbo_validation"]

    ax = train_elbo.plot()
    test_elbo.plot(ax=ax)

    <Axes: xlabel='epoch'>

[![../../../\_images/c6545e5637ffa5264398ead2fbb9339c00ca40c718d517a07a724cd71d16057e.png](https://docs.scvi-tools.org/en/stable/_images/c6545e5637ffa5264398ead2fbb9339c00ca40c718d517a07a724cd71d16057e.png)](https://docs.scvi-tools.org/en/stable/_images/c6545e5637ffa5264398ead2fbb9339c00ca40c718d517a07a724cd71d16057e.png)

## Extract and plot latent dimensions for cells

From the fitted model we extract the (mean) values for the latent dimensions. We store the values in the AnnData object for convenience.

    Z_hat = model.get_latent_representation()
    for i, z in enumerate(Z_hat.T):
        adata.obs[f"Z_{i}"] = z

Now we can plot the latent dimension coordinates for each cell. A quick (albeit not complete) way to view these is to make a series of 2D scatter plots that cover all the dimensions. Since we are representing the cells by 10 dimensions, this leads to 5 scatter plots.

    fig = plt.figure(figsize=(12, 8))

    for f in range(0, 9, 2):
        plt.subplot(2, 3, int(f / 2) + 1)

        plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", s=4, label="Cells")

        plt.xlabel(f"Z_{f}")
        plt.ylabel(f"Z_{f + 1}")

    plt.subplot(2, 3, 6)
    plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], marker=".", label="Cells", s=4)
    plt.scatter(adata.obs[f"Z_{f}"], adata.obs[f"Z_{f + 1}"], c="w", label=None)
    plt.gca().set_frame_on(False)
    plt.gca().axis("off")

    lgd = plt.legend(scatterpoints=3, loc="upper left")
    for handle in lgd.legend_handles:
        handle.set_sizes([200])

    plt.tight_layout()

[![../../../\_images/0d8bd686d91982955273a2ed2497eb940179cc7e94c26361aabb61036126ef0b.png](https://docs.scvi-tools.org/en/stable/_images/0d8bd686d91982955273a2ed2497eb940179cc7e94c26361aabb61036126ef0b.png)](https://docs.scvi-tools.org/en/stable/_images/0d8bd686d91982955273a2ed2497eb940179cc7e94c26361aabb61036126ef0b.png)

The question now is how does the latent dimensions link to genes?

For a given cell x, the expression of the gene g is proportional to x_g = w\_(1, g) \* z_1 + … + w\_(10, g) \* z_10. Moving from low values to high values in z_1 will mostly affect expression of genes with large w\_(1, :) weights. We can extract these weights from the `LDVAE` model, and identify which genes have high weights for each latent dimension.

    loadings = model.get_loadings()
    loadings.head()

|            | Z_0       | Z_1      | Z_2       | Z_3       | Z_4       | Z_5       | Z_6       | Z_7       | Z_8       | Z_9      |
|------------|-----------|----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|----------|
| index      |           |          |           |           |           |           |           |           |           |          |
| AL645608.8 | -0.760367 | 0.760843 | 0.301623  | 0.480407  | -0.274246 | 0.045559  | -0.029862 | -0.294719 | 0.077846  | 0.676569 |
| HES4       | -0.409878 | 0.768322 | -0.030688 | 0.140514  | -0.552513 | -0.154036 | 0.592812  | 0.123878  | -0.100481 | 0.297997 |
| ISG15      | -0.261558 | 0.645831 | 0.329403  | 0.079524  | -0.004379 | 0.608386  | 0.143199  | 0.029590  | 0.141808  | 0.216327 |
| TNFRSF18   | -0.270520 | 0.301882 | -0.123427 | -0.028620 | -0.083936 | 1.871704  | -0.179320 | 0.443683  | 1.043598  | 0.249548 |
| TNFRSF4    | -0.280781 | 0.808697 | 0.033495  | 0.301809  | 0.029966  | 1.893768  | -0.136886 | 0.449409  | 0.885201  | 0.013030 |

For every latent variable Z, we extract the genes with largest *magnitude*, and separate genes with large negative values from genes with large positive values. We print out the top 5 genes in each direction for each latent variable.

    print(
        "Top loadings by magnitude\n------------------------------------------------------------------"
        "---------------------"
    )
    for clmn_ in loadings:
        loading_ = loadings[clmn_].sort_values()
        fstr = clmn_ + ":\t"
        fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.head(5).index])
        fstr += "\n\t...\n\t"
        fstr += "\t".join([f"{i}, {loading_[i]:.2}" for i in loading_.tail(5).index])
        print(
            fstr
            + "\n-------------------------------------------------------------------------------------"
            "--\n"
        )

    Top loadings by magnitude
    ---------------------------------------------------------------------------------------
    Z_0:    IFI27, -0.96    RRM2, -0.87 TWIST1, -0.86   KIF2C, -0.84    BATF3, -0.84
        ...
        SPINK2, 1.4 GZMK, 1.5   TCL1B, 1.5  CD8B, 1.6   CD8A, 1.6
    ---------------------------------------------------------------------------------------

    Z_1:    FCRL5, -1.2 HLA-DQA1, -0.94 SHISA8, -0.94   CLECL1, -0.87   SSPN, -0.8
        ...
        CD40LG, 1.7 S100B, 1.7  C7ORF57, 1.8    SLC40A1, 1.8    LRRN3, 1.9
    ---------------------------------------------------------------------------------------

    Z_2:    RASD1, -0.92    IGHG2, -0.74    ACY3, -0.71 DERL3, -0.67    RNASE1, -0.63
        ...
        AC004585.1, 1.0 LINC02195, 1.0  EGR3, 1.0   CXCL10, 1.1 ARG1, 1.2
    ---------------------------------------------------------------------------------------

    Z_3:    XCL2, -2.8  KLRC1, -2.8 KLRC2, -2.5 XCL1, -2.3  KLRD1, -2.3
        ...
        FOXP3, 1.3  LINC01781, 1.3  IGLC7, 1.3  COCH, 1.4   TSHZ2, 1.6
    ---------------------------------------------------------------------------------------

    Z_4:    LYPD2, -1.1 MIR3681HG, -0.98    CDKN1C, -0.93   GFI1B, -0.88    LINC02345, -0.84
        ...
        CEP55, 1.0  PTK7, 1.0   MIR4422HG, 1.1  CCNB2, 1.1  FCER1A, 1.4
    ---------------------------------------------------------------------------------------

    Z_5:    LYZ, -1.6   S100A9, -1.5    S100A8, -1.5    CXCL8, -1.3 S100A12, -1.3
        ...
        CXCR3, 2.2  CTLA4, 2.2  TRBC1, 2.2  FOXP3, 2.5  RTKN2, 2.6
    ---------------------------------------------------------------------------------------

    Z_6:    COL5A3, -1.2    CXCR6, -1.0 SERPINB2, -0.94 CES1, -0.93 SLC4A10, -0.86
        ...
        ENHO, 1.5   C1QB, 1.7   C1QA, 1.7   TCL1A, 1.7  PCDH9, 1.8
    ---------------------------------------------------------------------------------------

    Z_7:    GP9, -1.2   PF4, -1.2   ESAM, -1.1  PCDH1, -1.0 TMEM40, -0.95
        ...
        AXL, 1.1    GZMK, 1.2   C1QC, 1.3   LMNA, 1.3   ENHO, 1.5
    ---------------------------------------------------------------------------------------

    Z_8:    CD8B, -1.5  CD8A, -1.3  LINC02446, -1.2 SERPINB2, -0.97 LPL, -0.93
        ...
        PDZK1IP1, 0.94  TNFRSF18, 1.0   CLNK, 1.0   MPIG6B, 1.1 CXCL10, 1.2
    ---------------------------------------------------------------------------------------

    Z_9:    TMEM176B, -1.5  RNASE1, -1.5    NRG1, -1.4  SH3BGRL2, -1.4  F13A1, -1.4
        ...
        IGLC6, 0.92 TCL1B, 0.99 S100B, 1.0  KRT86, 1.0  ENPP1, 1.2
    ---------------------------------------------------------------------------------------

It is important to keep in mind that unlike traditional PCA, these latent variables are not ordered. Z_0 does not necessarily explain more variance than Z_1.

These top genes can be interpreted as following most of the structural variation in the data.

The `LinearSCVI` model further supports the same scVI functionality as the `SCVI` model, so all posterior methods work the same. Here we show how to use scanpy to visualize the latent space.

    SCVI_LATENT_KEY = "X_scVI"
    SCVI_CLUSTERS_KEY = "leiden_scVI"

    adata.obsm[SCVI_LATENT_KEY] = Z_hat
    sc.pp.neighbors(adata, use_rep=SCVI_LATENT_KEY, n_neighbors=20)
    sc.tl.umap(adata, min_dist=0.3)
    sc.tl.leiden(adata, key_added=SCVI_CLUSTERS_KEY, resolution=0.8)

    sc.pl.umap(adata, color=[SCVI_CLUSTERS_KEY])

[![../../../\_images/a6e1cf5331a0852f4c5eb63be5e82c9e24c1233dd838ec2d280f662e0011a027.png](https://docs.scvi-tools.org/en/stable/_images/a6e1cf5331a0852f4c5eb63be5e82c9e24c1233dd838ec2d280f662e0011a027.png)](https://docs.scvi-tools.org/en/stable/_images/a6e1cf5331a0852f4c5eb63be5e82c9e24c1233dd838ec2d280f662e0011a027.png)

    zs = [f"Z_{i}" for i in range(model.n_latent)]
    sc.pl.umap(adata, color=zs, ncols=3)

[![../../../\_images/cef633d8311728e4877f0f0ddad5b5b6d7edff16dfaa30a8ee58cd45b0fd61fd.png](https://docs.scvi-tools.org/en/stable/_images/cef633d8311728e4877f0f0ddad5b5b6d7edff16dfaa30a8ee58cd45b0fd61fd.png)](https://docs.scvi-tools.org/en/stable/_images/cef633d8311728e4877f0f0ddad5b5b6d7edff16dfaa30a8ee58cd45b0fd61fd.png)
