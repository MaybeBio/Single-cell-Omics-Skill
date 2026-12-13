# Joint analysis of paired and unpaired multiomic data with MultiVI

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/MultiVI_tutorial.html

# Joint analysis of paired and unpaired multiomic data with MultiVI

MultiVI is used for the joint analysis of scRNA and scATAC-seq datasets that were jointly profiled (multiomic / paired) and single-modality datasets (only scRNA or only scATAC). MultiVI uses the paired data as an anchor to align and merge the latent spaces learned from each individual modality.

This tutorial walks through how to read multiomic data, create a joint object with paired and unpaired data, set-up and train a MultiVI model, visualize the resulting latent space, and run differential analyses.

Note

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

    !pip install --quiet scvi-colab
    from scvi_colab import install

    install()

    WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.

    [notice] A new release of pip is available: 26.2.2 -> 26.3
    [notice] To update, run: pip install --upgrade pip

    import os
    import tempfile

    import muon
    import numpy as np
    import requests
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

## Data acquisition

First we download a sample multiome dataset from 10X, which we have preprocessed in a way similar to what is demonstrated in the scvi-tools [preprocessing tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/preprocessing.html#multiome) (Note: the exact dataset was not used in the preprocessing tutorial). We’ll use this throughout this tutorial. Importantly, MultiVI assumes that there are shared features between the datasets. This is trivial for gene expression datasets, which generally use the same set of genes as features. For ATAC-seq peaks, this is less trivial, and often requires preprocessing steps with other tools to get all datasets to use a shared set of peaks. That can be achieved with tools like SnapATAC, ArchR, and CellRanger in the case of 10X data.

Important

MultiVI requires the datasets to use shared features. scATAC-seq datasets need to be processed to use a shared set of peaks.

Note

The original 10X dataset has been modified to remove some modality specific data such that 1/3 of the cells contain just gene expression data, 1/3 contain both gene expression and peaks data, and the remaining 1/3 of cells contain just peaks. The modification was done in order to demonstrate MultiVI’s ability to mix multimodal and single-modal data. The dataset has 12012 cells total

Below we download the already preprocessed dataset.

    # download preprocessed dataset
    mdata_path = os.path.join(save_dir.name, "pbmc_10k_preprocessed.h5mu")

    # direct download URL
    url = "https://exampledata.scverse.org/scvi-tools/pbmc_10k_preprocessed.h5mu"

    # Download only if file doesn't already exist
    if not os.path.exists(mdata_path):
        print(f"Downloading MuData file to {mdata_path}...")
        r = requests.get(url)
        with open(mdata_path, "wb") as f:
            f.write(r.content)

    # Load the MuData object
    mdata = muon.read_h5mu(mdata_path)

    Downloading MuData file to /tmp/tmp7flgrka1/pbmc_10k_preprocessed.h5mu...

    # alternatively load the local preprocessed multivi data
    # mdata_path = "scvi-tutorials/use_cases/pbmc_multi_preprocessed.h5mu" #preprocessed file
    # Load the MuData object
    # mdata = muon.read_h5mu(mdata_path)

Important

MultiVI requires the features to be ordered so that genes appear before genomic regions. This must be enforced by the user.

## Setup and Training MultiVI

We can now set up and train the MultiVI model!

First, we need to setup the Anndata object using the `setup_mudata` function. At this point we specify any batch annotation that the model would account for. **Importantly**, the main batch annotation, specific by `batch_key`, should correspond to the modality of the cells.

Other batch annotations (e.g if there are multiple ATAC batches) should be provided using the `categorical_covariate_keys`.

The actual values of categorical covariates (include `batch_key`) are not important, as long as they are different for different samples. I.e it is not important to call the expression-only samples “expression”, as long as they are called something different than the multi-modal and accessibility-only samples.

Important

MultiVI requires the main batch annotation to correspond to the modality of the samples. Other batch annotation, such as in the case of multiple RNA-only batches, can be specified using `categorical_covariate_keys`.

    mdata

    MuData object with n_obs × n_vars = 12012 × 8000
      var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      2 modalities
        rna_subset: 12012 × 4000
          var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
          uns:  'hvg'
          layers:   None
        atac_subset:    12012 × 4000
          var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
          uns:  'hvg'
          layers:   None

    scvi.model.MULTIVI.setup_mudata(
        mdata,
        modalities={
            "rna_layer": "rna_subset",
            "atac_layer": "atac_subset",
        },
    )

When creating the object, we need to specify how many of the features are genes, and how many are genomic regions. This is so MultiVI can determine the exact architecture for each modality.

    model = scvi.model.MULTIVI(
        mdata,
        n_genes=len(mdata.mod["rna_subset"].var),
        n_regions=len(mdata.mod["atac_subset"].var),
    )

    model.view_anndata_setup()

```
Anndata setup with scvi-tools version 1.5.2.
```

```
```

```
Setup via `MULTIVI.setup_anndata` with arguments:
```

```
{
│   'rna_layer': None,
│   'atac_layer': None,
│   'protein_layer': None,
│   'batch_key': None,
│   'size_factor_key': None,
│   'categorical_covariate_keys': None,
│   'continuous_covariate_keys': None,
│   'idx_layer': None,
│   'modalities': {'rna_layer': 'rna_subset', 'atac_layer': 'atac_subset'}
}
```

```
```

```
         Summary Statistics
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┓
┃     Summary Stat Key     ┃ Value ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━┩
│          n_atac          │ 4000  │
│         n_batch          │   1   │
│         n_cells          │ 12012 │
│ n_extra_categorical_covs │   0   │
│ n_extra_continuous_covs  │   0   │
│         n_labels         │   1   │
│      n_size_factor       │   0   │
│          n_vars          │ 4000  │
└──────────────────────────┴───────┘
```

```
                Data Registry
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Registry Key ┃    scvi-tools Location     ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│      X       │ adata.mod['rna_subset'].X  │
│     atac     │ adata.mod['atac_subset'].X │
│    batch     │  adata.obs['_scvi_batch']  │
│    ind_x     │   adata.obs['_indices']    │
│    labels    │ adata.obs['_scvi_labels']  │
└──────────────┴────────────────────────────┘
```

```
                     batch State Registry
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃     Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_batch'] │     0      │          0          │
└──────────────────────────┴────────────┴─────────────────────┘
```

```
                     labels State Registry
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃      Source Location      ┃ Categories ┃ scvi-tools Encoding ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ adata.obs['_scvi_labels'] │     0      │          0          │
└───────────────────────────┴────────────┴─────────────────────┘
```

    # For our sparse matrices, we want CSR rather than CSC as training will be faster
    # We convert here since our downloaded dataset uses CSC (might not be the case for other datasets)
    mdata.mod["rna_subset"].X = mdata.mod["rna_subset"].X.tocsr()
    mdata.mod["atac_subset"].X = mdata.mod["atac_subset"].X.tocsr()
    mdata.update()

    model.train()

    Monitored metric reconstruction_loss_validation did not improve in the last 50 records. Best score: 928.074. Signaling Trainer to stop.

## Save and Load MultiVI models

Saving and loading models is similar to all other scvi-tools models, and is very straight forward:

    model_dir = os.path.join(save_dir.name, "multivi_pbmc10k")

    model.save(model_dir, overwrite=True)

    model = scvi.model.MULTIVI.load(model_dir, adata=mdata)

    INFO     File /tmp/tmp7flgrka1/multivi_pbmc10k/model.pt already downloaded

    mdata = model.adata

    model = scvi.model.MULTIVI.load(model_dir, adata=mdata)

    INFO     File /tmp/tmp7flgrka1/multivi_pbmc10k/model.pt already downloaded

    mdata

    MuData object with n_obs × n_vars = 12012 × 8000
      obs:  '_indices', '_scvi_batch', '_scvi_labels'
      var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
      uns:  '_scvi_uuid', '_scvi_manager_uuid'
      2 modalities
        rna_subset: 12012 × 4000
          var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
          uns:  'hvg'
          layers:   None
        atac_subset:    12012 × 4000
          var:  'gene_ids', 'feature_types', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm'
          uns:  'hvg'
          layers:   None

## Extracting and visualizing the latent space

We can now use the `get_latent_representation` to get the latent space from the trained model, and visualize it using scanpy functions:

    # Below we an cell annotations for modality, so we can color the UMAP

    MULTIVI_LATENT_KEY = "X_multivi"

    mdata.obsm[MULTIVI_LATENT_KEY] = model.get_latent_representation()
    sc.pp.neighbors(mdata, use_rep=MULTIVI_LATENT_KEY)
    sc.tl.umap(mdata, min_dist=0.2)

    n = mdata.n_obs // 3

    # initialize the column first
    mdata.obs["modality"] = ""

    # set modality of first third to rna
    mdata.obs.iloc[:n, mdata.obs.columns.get_loc("modality")] = "expression"

    # set modality of second third to both
    mdata.obs.iloc[n : 2 * n, mdata.obs.columns.get_loc("modality")] = "paired"

    # set modality of last third to atac
    mdata.obs.iloc[2 * n :, mdata.obs.columns.get_loc("modality")] = "accessibility"

    sc.pl.umap(mdata, color="modality")

[![../../../\_images/f4edcb95a88df10f6c40a53936f723a2fbe0e9246aafbaa23cd1d2175f61ebc8.png](https://docs.scvi-tools.org/en/stable/_images/f4edcb95a88df10f6c40a53936f723a2fbe0e9246aafbaa23cd1d2175f61ebc8.png)](https://docs.scvi-tools.org/en/stable/_images/f4edcb95a88df10f6c40a53936f723a2fbe0e9246aafbaa23cd1d2175f61ebc8.png)

## Impute missing modalities

In a well-mixed space, MultiVI can seamlessly impute the missing modalities for single-modality cells. First, imputing expression and accessibility is done with `get_normalized_expression` and `get_normalized_accessibility`, respectively.

We’ll demonstrate this by imputing gene expression for all cells in the dataset (including those that are ATAC-only cells):

    imputed_expression = model.get_normalized_expression()
    imputed_expression

|                    | PLEKHN1  | HES4     | ISG15    | TNFRSF18 | TNFRSF4  | TAS1R3   | ANKRD65      | PRDM16   | SMIM1        | AJAP1    | ... | SRPK3    | SSR4     | RPL10    | CLIC2    | LINC00278 | PRKY     | UTY      | TTTY14   | EIF1AY       | AC233755.2 |
|--------------------|----------|----------|----------|----------|----------|----------|--------------|----------|--------------|----------|-----|----------|----------|----------|----------|-----------|----------|----------|----------|--------------|------------|
| AAACAGCCAAAGCCTC-1 | 0.000005 | 0.000029 | 0.000290 | 0.000026 | 0.000017 | 0.000021 | 5.511532e-07 | 0.000005 | 2.007222e-04 | 0.000018 | ... | 0.000016 | 0.000346 | 0.003432 | 0.000023 | 0.000354  | 0.000501 | 0.000105 | 0.000421 | 1.310586e-04 | 0.000261   |
| AAACAGCCAGAATGAC-1 | 0.000052 | 0.000045 | 0.000167 | 0.000012 | 0.000036 | 0.000005 | 1.155825e-05 | 0.000011 | 4.824220e-07 | 0.000024 | ... | 0.000008 | 0.000162 | 0.000878 | 0.000016 | 0.000021  | 0.000015 | 0.000050 | 0.000012 | 9.354564e-07 | 0.000772   |
| AAACAGCCAGCTACGT-1 | 0.000038 | 0.000067 | 0.000326 | 0.000015 | 0.000016 | 0.000002 | 7.865262e-06 | 0.000002 | 2.270501e-06 | 0.000033 | ... | 0.000011 | 0.000072 | 0.000490 | 0.000008 | 0.000033  | 0.000019 | 0.000032 | 0.000019 | 1.272328e-06 | 0.000356   |
| AAACAGCCAGGCCTTG-1 | 0.000043 | 0.000059 | 0.000207 | 0.000012 | 0.000045 | 0.000005 | 1.294457e-05 | 0.000024 | 6.966086e-07 | 0.000023 | ... | 0.000016 | 0.000257 | 0.001135 | 0.000034 | 0.000017  | 0.000027 | 0.000059 | 0.000017 | 1.916439e-06 | 0.001686   |
| AAACAGCCATAAGGAC-1 | 0.000005 | 0.000104 | 0.001164 | 0.000020 | 0.000043 | 0.000017 | 8.587816e-07 | 0.000007 | 2.371709e-05 | 0.000022 | ... | 0.000030 | 0.000946 | 0.005709 | 0.000046 | 0.000092  | 0.000197 | 0.000068 | 0.000213 | 2.497622e-05 | 0.001734   |
| ...                | ...      | ...      | ...      | ...      | ...      | ...      | ...          | ...      | ...          | ...      | ... | ...      | ...      | ...      | ...      | ...       | ...      | ...      | ...      | ...          | ...        |
| TTTGTTGGTACGCGCA-1 | 0.000037 | 0.000023 | 0.000370 | 0.000058 | 0.000042 | 0.000012 | 5.129129e-07 | 0.000002 | 1.294951e-04 | 0.000016 | ... | 0.000012 | 0.000479 | 0.003356 | 0.000025 | 0.000270  | 0.000370 | 0.000124 | 0.000149 | 5.825330e-05 | 0.000137   |
| TTTGTTGGTATTTGCC-1 | 0.000039 | 0.000067 | 0.000380 | 0.000011 | 0.000016 | 0.000002 | 4.050138e-06 | 0.000005 | 8.791625e-07 | 0.000019 | ... | 0.000010 | 0.000129 | 0.000796 | 0.000012 | 0.000025  | 0.000018 | 0.000045 | 0.000017 | 7.346308e-07 | 0.000536   |
| TTTGTTGGTGATTACG-1 | 0.000021 | 0.000027 | 0.000298 | 0.000039 | 0.000018 | 0.000014 | 3.959581e-07 | 0.000004 | 1.951672e-04 | 0.000016 | ... | 0.000017 | 0.000366 | 0.002775 | 0.000028 | 0.000366  | 0.000525 | 0.000126 | 0.000213 | 9.020870e-05 | 0.000133   |
| TTTGTTGGTTTCAGGA-1 | 0.000002 | 0.000039 | 0.000300 | 0.000026 | 0.000013 | 0.000019 | 6.120607e-07 | 0.000008 | 2.248470e-04 | 0.000020 | ... | 0.000018 | 0.000284 | 0.002573 | 0.000030 | 0.000389  | 0.000537 | 0.000103 | 0.000533 | 1.557966e-04 | 0.000254   |
| TTTGTTGGTTTCCACG-1 | 0.000031 | 0.000111 | 0.000440 | 0.000015 | 0.000017 | 0.000002 | 5.044988e-06 | 0.000006 | 1.203147e-06 | 0.000015 | ... | 0.000018 | 0.000121 | 0.000712 | 0.000016 | 0.000022  | 0.000023 | 0.000044 | 0.000019 | 1.435998e-06 | 0.000867   |

12012 rows × 4000 columns

    imputed_accesssibility = model.get_normalized_accessibility()
    imputed_accesssibility

|                    | chr1:633579-634475 | chr1:1098926-1099916 | chr1:1143891-1144761 | chr1:1216752-1217590 | chr1:1371321-1371887 | chr1:1629782-1630675 | chr1:2049872-2050768 | chr1:2152741-2153614 | chr1:2304855-2305732 | chr1:2839941-2840870 | ... | chrY:56869583-56870368 | chrY:56870647-56871468 | KI270728.1:232268-233167 | KI270728.1:1791274-1791981 | GL000194.1:21209-22162 | GL000194.1:58250-58981 | GL000205.2:67740-68619 | GL000219.1:143461-144312 | GL000218.1:44651-45083 | GL000218.1:53403-54268 |
|--------------------|--------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|-----|------------------------|------------------------|--------------------------|----------------------------|------------------------|------------------------|------------------------|--------------------------|------------------------|------------------------|
| AAACAGCCAAAGCCTC-1 | 0.682424           | 0.652213             | 0.568993             | 0.026023             | 0.751818             | 0.997389             | 0.974214             | 0.263807             | 0.046420             | 0.760825             | ... | 0.000163               | 0.003727               | 0.010393                 | 0.005109                   | 0.011908               | 0.007200               | 0.009335               | 0.001982                 | 0.002942               | 0.001504               |
| AAACAGCCAGAATGAC-1 | 0.590133           | 0.005635             | 0.034935             | 0.025165             | 0.231144             | 0.473168             | 0.104791             | 0.019313             | 0.124554             | 0.034546             | ... | 0.009983               | 0.009605               | 0.001557                 | 0.020732                   | 0.003938               | 0.005772               | 0.040792               | 0.010829                 | 0.003152               | 0.003664               |
| AAACAGCCAGCTACGT-1 | 0.423444           | 0.007415             | 0.024257             | 0.011928             | 0.080516             | 0.201431             | 0.064436             | 0.032235             | 0.027284             | 0.011301             | ... | 0.001100               | 0.009165               | 0.002855                 | 0.004344                   | 0.002495               | 0.006344               | 0.032264               | 0.008672                 | 0.000746               | 0.002082               |
| AAACAGCCAGGCCTTG-1 | 0.734120           | 0.008581             | 0.087691             | 0.020065             | 0.485632             | 0.309731             | 0.122408             | 0.040744             | 0.109033             | 0.058041             | ... | 0.033963               | 0.006299               | 0.002068                 | 0.030349                   | 0.005944               | 0.006370               | 0.130444               | 0.008607                 | 0.012300               | 0.004386               |
| AAACAGCCATAAGGAC-1 | 0.739880           | 0.346511             | 0.226188             | 0.010659             | 0.555706             | 0.961401             | 0.827045             | 0.114005             | 0.031992             | 0.563764             | ... | 0.000421               | 0.001670               | 0.026396                 | 0.006034                   | 0.022257               | 0.007996               | 0.035170               | 0.000621                 | 0.004030               | 0.001673               |
| ...                | ...                | ...                  | ...                  | ...                  | ...                  | ...                  | ...                  | ...                  | ...                  | ...                  | ... | ...                    | ...                    | ...                      | ...                        | ...                    | ...                    | ...                    | ...                      | ...                    | ...                    |
| TTTGTTGGTACGCGCA-1 | 0.679501           | 0.502482             | 0.535876             | 0.115329             | 0.666574             | 0.991245             | 0.984252             | 0.183957             | 0.024927             | 0.693490             | ... | 0.000496               | 0.006762               | 0.003993                 | 0.004641                   | 0.006787               | 0.013144               | 0.009641               | 0.003680                 | 0.002021               | 0.001435               |
| TTTGTTGGTATTTGCC-1 | 0.467622           | 0.005510             | 0.020226             | 0.010138             | 0.093196             | 0.151444             | 0.053336             | 0.026328             | 0.027859             | 0.011011             | ... | 0.001565               | 0.004812               | 0.001614                 | 0.003927                   | 0.002406               | 0.006948               | 0.044614               | 0.006136                 | 0.000776               | 0.002171               |
| TTTGTTGGTGATTACG-1 | 0.639215           | 0.558845             | 0.571210             | 0.055734             | 0.688546             | 0.992004             | 0.974285             | 0.248347             | 0.028725             | 0.733468             | ... | 0.000272               | 0.005233               | 0.005534                 | 0.004802                   | 0.009270               | 0.010055               | 0.007633               | 0.003163                 | 0.002712               | 0.001256               |
| TTTGTTGGTTTCAGGA-1 | 0.649023           | 0.674234             | 0.639977             | 0.034053             | 0.779173             | 0.997370             | 0.965358             | 0.341880             | 0.058650             | 0.784710             | ... | 0.000194               | 0.004177               | 0.015527                 | 0.008147                   | 0.014533               | 0.006900               | 0.011684               | 0.003544                 | 0.005637               | 0.001514               |
| TTTGTTGGTTTCCACG-1 | 0.475358           | 0.003674             | 0.021218             | 0.009883             | 0.101714             | 0.148456             | 0.048821             | 0.023888             | 0.027048             | 0.010365             | ... | 0.001991               | 0.003071               | 0.001545                 | 0.003422                   | 0.002762               | 0.004838               | 0.046402               | 0.005174                 | 0.000863               | 0.001554               |

12012 rows × 4000 columns

    model.differential_accessibility(groupby="modality", group1="accessibility").sort_values("prob_da")

|                           | prob_da | is_da_fdr | bayes_factor | effect_size   | emp_effect | est_prob1    | est_prob2    | emp_prob1 | emp_prob2 |
|---------------------------|---------|-----------|--------------|---------------|------------|--------------|--------------|-----------|-----------|
| chr20:29124775-29125699   | 0.1252  | False     | -1.944083    | -8.906881e-09 | -0.000250  | 6.462353e-08 | 5.571665e-08 | 0.000250  | 0.000000  |
| chr1:16644267-16645178    | 0.2620  | False     | -1.035599    | 1.728594e-03  | -0.276973  | 9.235177e-01 | 9.252463e-01 | 0.559940  | 0.282967  |
| chr12:123972581-123973483 | 0.2806  | False     | -0.941487    | -4.071712e-03 | -0.233267  | 8.226674e-01 | 8.185956e-01 | 0.474026  | 0.240759  |
| chr20:50730818-50731721   | 0.2870  | False     | -0.909999    | -1.299381e-04 | -0.253122  | 8.281100e-01 | 8.279801e-01 | 0.501998  | 0.248876  |
| chr10:12348918-12349781   | 0.3032  | False     | -0.832106    | 7.737875e-04  | -0.183317  | 7.893816e-01 | 7.901554e-01 | 0.395854  | 0.212537  |
| ...                       | ...     | ...       | ...          | ...           | ...        | ...          | ...          | ...       | ...       |
| chr5:158189492-158190140  | 0.5238  | False     | 0.095272     | -1.417477e-03 | -0.000375  | 6.009348e-03 | 4.591871e-03 | 0.001249  | 0.000874  |
| chr20:30921873-30922544   | 0.5244  | False     | 0.097678     | -2.025977e-03 | -0.000749  | 7.015911e-03 | 4.989934e-03 | 0.001748  | 0.000999  |
| chr4:121706383-121707273  | 0.5248  | False     | 0.099281     | 1.187399e-04  | -0.009615  | 7.328863e-02 | 7.340737e-02 | 0.021728  | 0.012113  |
| chr15:101062432-101063348 | 0.5254  | False     | 0.101688     | -1.203101e-03 | -0.006494  | 3.865663e-02 | 3.745353e-02 | 0.012238  | 0.005744  |
| chr11:19777082-19777941   | 0.5272  | False     | 0.108908     | -8.788817e-04 | -0.005370  | 2.357596e-02 | 2.269708e-02 | 0.007992  | 0.002622  |

4000 rows × 9 columns

We can demonstrate this on some known marker genes:

First, T-cell marker CD3.

    mdata.mod["rna_subset"].var.index

    Index(['PLEKHN1', 'HES4', 'ISG15', 'TNFRSF18', 'TNFRSF4', 'TAS1R3', 'ANKRD65',
           'PRDM16', 'SMIM1', 'AJAP1',
           ...
           'SRPK3', 'SSR4', 'RPL10', 'CLIC2', 'LINC00278', 'PRKY', 'UTY', 'TTTY14',
           'EIF1AY', 'AC233755.2'],
          dtype='str', length=4000)

    np.where(mdata.mod["rna_subset"].var.index == "CD3G")

    (array([2489]),)

    gene_idx = np.where(mdata.mod["rna_subset"].var.index == "CD3G")[0]
    mdata.obs["CD3G_imputed"] = imputed_expression.iloc[:, gene_idx]
    sc.pl.umap(mdata, color="CD3G_imputed")

[![../../../\_images/533b2cddb3766b13919c1b1c236b60c08a3c9ec102bd9ccac89628d04d324d3e.png](https://docs.scvi-tools.org/en/stable/_images/533b2cddb3766b13919c1b1c236b60c08a3c9ec102bd9ccac89628d04d324d3e.png)](https://docs.scvi-tools.org/en/stable/_images/533b2cddb3766b13919c1b1c236b60c08a3c9ec102bd9ccac89628d04d324d3e.png)

Next, NK-Cell marker gene NCAM1 (CD56):

    gene_idx = np.where(mdata.var.index == "NCAM1")[0]
    mdata.obs["NCAM1_imputed"] = imputed_expression.iloc[:, gene_idx]
    sc.pl.umap(mdata, color="NCAM1_imputed")

[![../../../\_images/07e3ef3b0dc57e9a6921da09b8e823b707280a9f245fc7d18953a558188f0ae9.png](https://docs.scvi-tools.org/en/stable/_images/07e3ef3b0dc57e9a6921da09b8e823b707280a9f245fc7d18953a558188f0ae9.png)](https://docs.scvi-tools.org/en/stable/_images/07e3ef3b0dc57e9a6921da09b8e823b707280a9f245fc7d18953a558188f0ae9.png)

Finally, B-Cell Marker MS4A1:

    gene_idx = np.where(mdata.var.index == "MS4A1")[0]
    mdata.obs["MS4A1_imputed"] = imputed_expression.iloc[:, gene_idx]
    sc.pl.umap(mdata, color="MS4A1_imputed")

[![../../../\_images/29b7bc698fc82437ca39b097c93083080e94203bbe68853af9a1349ea2bdb76f.png](https://docs.scvi-tools.org/en/stable/_images/29b7bc698fc82437ca39b097c93083080e94203bbe68853af9a1349ea2bdb76f.png)](https://docs.scvi-tools.org/en/stable/_images/29b7bc698fc82437ca39b097c93083080e94203bbe68853af9a1349ea2bdb76f.png)

All three marker genes clearly identify their respective populations. Importantly, the imputed gene expression profiles are stable and consistent within that population, **even though many of those cells only measured the ATAC profile of those cells**.

Finaly lets see the most lowly expressed region as was found in the DE above:

    region_idx = np.where(mdata.var.index == "chr20:29124775-29125699")[0] - 4000
    mdata.obs["chr20:29124775-29125699_imputed"] = imputed_accesssibility.iloc[:, region_idx]
    sc.pl.umap(mdata, color="chr20:29124775-29125699_imputed")

[![../../../\_images/a1d1e748e32232f565d3f1314a2c4283f479666d6cf3158ea6e346ba29582145.png](https://docs.scvi-tools.org/en/stable/_images/a1d1e748e32232f565d3f1314a2c4283f479666d6cf3158ea6e346ba29582145.png)](https://docs.scvi-tools.org/en/stable/_images/a1d1e748e32232f565d3f1314a2c4283f479666d6cf3158ea6e346ba29582145.png)
