# Isolating perturbation-induced variations with contrastiveVI

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/contrastiveVI_tutorial.html

# Isolating perturbation-induced variations with contrastiveVI

Perturb-seq is a platform for conducting large scale CRISPR-mediated gene perturbation screens in single-cells. A major goal of Perturb-seq experiments is to gain new insights as to gene functions (e.g. pathway membership) and the relationships between different genes. Unfortunately, analyzing the effects of CRISPR perturbation in Perturb-seq experiments can be confounded by sources of variation shared with control cells (e.g. cell-cycle-related variations).

Here we illustrate how contrastiveVI’s explicit deconvolution of shared and perturbed-cell-specific variations can overcome such challenges in the analysis of Perturb-seq data. For this case study, we’ll consider data from a large-scale Perturb-seq experiment originally collected in [Norman et al.](https://www.science.org/doi/10.1126/science.aax4438) In this study the authors assessed the effects of 284 different CRISPR-mediated perturbations on the growth of K562 cells, where each perturbation induced the overexpression of a single gene or a pair of genes.

If you use contrastiveVI in your work, please consider citing:

- Weinberger, E., Lin, C. & Lee, SI. Isolating salient variations of interest in single-cell data with contrastiveVI. Nature Methods 20, 1336–1345 (2023).

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

## Imports and data loading

    import os
    import tempfile

    import numpy as np
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch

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

This dataset was filtered as described in the contrastiveVI manuscript (low quality cells filtered out, high variable gene selection, etc.). Normalized, log-transformed values can be found in `adata.X`, while raw counts can be found in `adata.layers['count']`.

    adata_path = os.path.join(save_dir.name, "norman_2019.h5ad")

    adata = sc.read(
        adata_path,
        backup_url="https://exampledata.scverse.org/scvi-tools/norman_2019_adata.h5ad",
    )
    adata.var_names = adata.var["gene_name"]

    del adata.raw  # Save memory to stay within Colab free tier limits

As an extra preprocessing step, we’ll calculate cell cycle labels to be used later in our analysis:

    # Canonical cell cycle genes (Tirosh et al. 2016): 43 S-phase genes followed by 54 G2/M genes.
    # Same list as Seurat's `cc.genes`. Inlined because the scanpy_usage file
    # it used to be downloaded from no longer exists.
    S_GENES = [
        "MCM5",
        "PCNA",
        "TYMS",
        "FEN1",
        "MCM2",
        "MCM4",
        "RRM1",
        "UNG",
        "GINS2",
        "MCM6",
        "CDCA7",
        "DTL",
        "PRIM1",
        "UHRF1",
        "MLF1IP",
        "HELLS",
        "RFC2",
        "RPA2",
        "NASP",
        "RAD51AP1",
        "GMNN",
        "WDR76",
        "SLBP",
        "CCNE2",
        "UBR7",
        "POLD3",
        "MSH2",
        "ATAD2",
        "RAD51",
        "RRM2",
        "CDC45",
        "CDC6",
        "EXO1",
        "TIPIN",
        "DSCC1",
        "BLM",
        "CASP8AP2",
        "USP1",
        "CLSPN",
        "POLA1",
        "CHAF1B",
        "BRIP1",
        "E2F8",
    ]
    G2M_GENES = [
        "HMGB2",
        "CDK1",
        "NUSAP1",
        "UBE2C",
        "BIRC5",
        "TPX2",
        "TOP2A",
        "NDC80",
        "CKS2",
        "NUF2",
        "CKS1B",
        "MKI67",
        "TMPO",
        "CENPF",
        "TACC3",
        "FAM64A",
        "SMC4",
        "CCNB2",
        "CKAP2L",
        "CKAP2",
        "AURKB",
        "BUB1",
        "KIF11",
        "ANP32E",
        "TUBB4B",
        "GTSE1",
        "KIF20B",
        "HJURP",
        "CDCA3",
        "HN1",
        "CDC20",
        "TTK",
        "CDC25C",
        "KIF2C",
        "RANGAP1",
        "NCAPD2",
        "DLGAP5",
        "CDCA2",
        "CDCA8",
        "ECT2",
        "KIF23",
        "HMMR",
        "AURKA",
        "PSRC1",
        "ANLN",
        "LBR",
        "CKAP5",
        "CENPE",
        "CTCF",
        "NEK2",
        "G2E3",
        "GAS2L3",
        "CBX5",
        "CENPA",
    ]

    def get_cell_cycle_genes() -> list:
        return S_GENES + G2M_GENES

    cell_cycle_genes = get_cell_cycle_genes()

    s_genes = cell_cycle_genes[:43]
    g2m_genes = cell_cycle_genes[43:]
    cell_cycle_genes = [x for x in cell_cycle_genes if x in adata.var_names]

    sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes, use_raw=False)

    WARNING: genes are not in var_names and ignored: Index(['MCM2', 'MCM4', 'RRM1', 'MCM6', 'CDCA7', 'PRIM1', 'UHRF1', 'MLF1IP',
           'RPA2', 'WDR76', 'CCNE2', 'UBR7', 'POLD3', 'MSH2', 'RAD51', 'TIPIN',
           'DSCC1', 'BLM', 'CASP8AP2', 'USP1', 'POLA1', 'CHAF1B', 'BRIP1', 'E2F8'],
          dtype='str')
    WARNING: genes are not in var_names and ignored: Index(['UBE2C', 'TMPO', 'FAM64A', 'TTK', 'RANGAP1', 'NCAPD2', 'LBR', 'CTCF',
           'GAS2L3', 'CBX5'],
          dtype='str')

Now let’s briefly take a look at our data. In their original work Norman et al. labeled groups of perturbations with similar induced gene programs (e.g. inducing expression of megakaryocyte markers). Thus, we would expect perturbed cells to separate by these program labels (found in `adata.obs['gene_program']`).

However, contrary to our prior knowledge, we find that perturbed cells do not clearly separate by our gene program labels, and instead separate by confounding variations shared with controls, such as cell cycle phase.

    perturbed_adata = adata[adata.obs["gene_program"] != "Ctrl"]  # Only consider perturbed cells

    sc.pp.neighbors(perturbed_adata)
    sc.tl.umap(perturbed_adata)
    sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])

[![../../../\_images/97f42159e48bb63f788b74955bacfe0ce124f27287c1bebe01d4ad1033c21895.png](https://docs.scvi-tools.org/en/stable/_images/97f42159e48bb63f788b74955bacfe0ce124f27287c1bebe01d4ad1033c21895.png)](https://docs.scvi-tools.org/en/stable/_images/97f42159e48bb63f788b74955bacfe0ce124f27287c1bebe01d4ad1033c21895.png)

In the next section, we’ll see how to use contrastiveVI to alleviate such issues

## Prepare and run model

    scvi.external.ContrastiveVI.setup_anndata(adata, layer="count")

contrastiveVI explicitly isolates perturbed-cell-specific variations from variations shared with controls by assuming that the data is generated from two sets of latent variables. The first, called the ***background*** variables, are shared across perturbed and control cells. The second, called the ***salient*** variables, are only active in perturbed cells and are fixed at 0 for controls.

Because contrastiveVI uses a single decoder network to reconstruct all cells, the background variables are naturally encouraged during training to capture patterns shared across all cells, while the salient variables instead pick up the remaining perturbed-cell-specific variations (see the contrastiveVI manuscript for additional details).

    contrastive_vi_model = scvi.external.ContrastiveVI(
        adata, n_salient_latent=10, n_background_latent=10, use_observed_lib_size=False
    )

Before training, we thus need to tell contrastiveVI which cells are only generated from background (i.e., control cells), and which cells are our target (i.e., perturbed cells).

    background_indices = np.where(adata.obs["gene_program"] == "Ctrl")[0]
    target_indices = np.where(adata.obs["gene_program"] != "Ctrl")[0]

    contrastive_vi_model.train(
        background_indices=background_indices,
        target_indices=target_indices,
        early_stopping=True,
        max_epochs=500,
    )

    Monitored metric elbo_validation did not improve in the last 45 records. Best score: 2876.635. Signaling Trainer to stop.

Now let’s get the salient representation of our perturbed cells.

    perturbed_adata.obsm["salient_rep"] = contrastive_vi_model.get_latent_representation(
        perturbed_adata, representation_kind="salient"
    )

    INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup

Visualizing these salient representations, we find that they’re invariant to the confounding cell-cycle-related variations and now separate clearly by gene program label as desired.

    sc.pp.neighbors(perturbed_adata, use_rep="salient_rep")
    sc.tl.umap(perturbed_adata)
    sc.pl.umap(perturbed_adata, color=["phase", "gene_program"])

[![../../../\_images/96471c87b8c6e1acd9598cb018850db5719e71e2843197673e0cd1a69c09e476.png](https://docs.scvi-tools.org/en/stable/_images/96471c87b8c6e1acd9598cb018850db5719e71e2843197673e0cd1a69c09e476.png)](https://docs.scvi-tools.org/en/stable/_images/96471c87b8c6e1acd9598cb018850db5719e71e2843197673e0cd1a69c09e476.png)
