# Normalization

> Source: https://www.sc-best-practices.org/preprocessing-visualization/normalization

🧠 Key takeaways

Normalization techniques like the shifted logarithm, scran, and analytic Pearson residuals are essential for adjusting single-cell RNA-seq data to account for technical variability and improve downstream analysis.

⚙️ Environment setup

Stepsyml

1.  **Install conda**:

    - Before creating the environment, ensure that [conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html) is installed on your system.

2.  **Save the yml content**:

    - Copy the content from the yml tab into a file named `environment.yml`.

3.  **Create the environment**:

    - Open a terminal or command prompt.

    - Run the following command:

      ```
      conda env create -f environment.yml
      ```

4.  **Activate the environment**:

    - After the environment is created, activate it using:

      ```
      conda activate <environment_name>
      ```

    - Replace `<environment_name>` with the name specified in the `environment.yml` file. In the yml file it will look like this:

      ```
      name: <environment_name>
      ```

5.  **Verify the installation**:

    - Check that the environment was created successfully by running:

      ```
      conda env list
      ```

🗄️ Get data and notebooks

This book uses [lamindb](https://github.com/laminlabs/lamindb) to store, share, and load datasets and notebooks using the [theislab/sc-best-practices instance](https://lamin.ai/theislab/sc-best-practices). We acknowledge free hosting from [Lamin Labs](https://lamin.ai/).

1.  **Install lamindb**

    - Install the lamindb Python package:

    ```
    pip install lamindb
    ```

2.  **Optionally create a lamin account**

    - Sign up and log in following [the instructions](https://docs.lamin.ai/setup#sign-up-log-in)

3.  **Verify your setup**

    - Run the `lamin connect` command:

    ```
    import lamindb as ln

    ln.Artifact.connect("theislab/sc-best-practices").df()
    ```

    You should now see up to 100 of the stored datasets.

4.  **Accessing datasets (Artifacts)**

    - Search for the datasets on the [Artifacts page](https://lamin.ai/theislab/sc-best-practices/artifacts)

    - Load an Artifact and the corresponding object:

    ```
    import lamindb as ln

    af = ln.Artifact.connect("theislab/sc-best-practices").get(
        key="key_of_dataset", is_latest=True
    )
    obj = af.load()
    ```

    The object is now accessible in memory and is ready for analysis. Adapt the [`lamindb.Artifact.connect("theislab/sc-best-practices").get("SOMEIDXXXX")`](https://docs.lamin.ai/lamindb.artifact#lamindb.artifact.connect) suffix to get respective versions.

5.  **Accessing notebooks (Transforms)**

    - Search for the notebook on the [Transforms page](https://lamin.ai/theislab/sc-best-practices/transforms)

    - Load the notebook:

    ```
    lamin load <notebook url>
    ```

    which will download the notebook to the current working directory. Analogously to `Artifacts`, you can adapt the suffix ID to get older versions.

## Motivation[¶](#preprocessing-visualization-normalization-key-takeaway-1 "Link to this Section")

Up to this point, we removed low-quality cells, ambient RNA contamination, and doublets from the dataset and the data is available as a count matrix in the form of a `numeric matrix of shape cells x genes`. These counts represent a molecule’s capture, reverse transcription and [sequencing](https://www.sc-best-practices.org/glossary#term-sequencing) in the scRNA-seq experiment. Each of these steps adds a degree of variability to the measured [count depth](https://www.sc-best-practices.org/glossary#term-sequencing-depth) for identical cells, so the difference in gene expression between cells in the count data might simply be due to sampling effects. This means that the dataset and therefore the count matrix still contains widely varying variance terms. Analyzing the dataset is often challenging as many statistical methods assume data with uniform variance structure.

Gamma-Poisson distribution

A theoretically and empirically established model for UMI data is the Gamma-Poisson distribution which implies a quadratic mean-variance relation with ${Var}\lbrack Y\rbrack = \mu + \alpha\mu^{2}$Var\[Y\]=μ+αμ2 with mean $\mu$μ and overdispersion $\alpha$α. For $\alpha = 0$α=0 this is the Poisson distribution and $\alpha$α describes the additional variance on top of the Poisson.

Normalization aims to adjust the raw counts in the dataset for variable sampling effects by scaling the observable variance to a specified range. Several normalization techniques are used in practice varying in complexity.

A recent benchmark published by Ahlmann-Eltze and Huber[Ahlmann-Eltze & Huber, 2023](https://doi.org/10.1038/s41592-023-01814-1) compared 22 different normalization algorithms. Notably, a benchmark that also compares the impact of the normalization on a variety of different downstream analysis tasks is still outstanding. We advise analysts to choose the normalization method carefully and always evaluate based on the subsequent analysis task.

This chapter will introduce three different normalization techniques, the shifted logarithm transformation, scran normalization and analytic approximation of Pearson residuals. The shifted logarithm works beneficial for stabilizing variance for subsequent dimensionality reduction and identification of [differentially expressed genes](https://www.sc-best-practices.org/glossary#term-differential-gene-expression-dge). Scran was extensively tested and used for [batch](https://www.sc-best-practices.org/glossary#term-batch-effect) correction tasks and analytic Pearson residuals are well suited for selecting biologically variable genes and identification of rare cell types.

We first import all required Python packages and load the dataset for which we filtered low-quality cells, removed ambient RNA, and scored doublets.

```
import logging

import lamindb as ln
import numpy as np
import rpy2.rinterface_lib.callbacks as rcb
import rpy2.robjects as ro
import scanpy as sc
import seaborn as sns
from matplotlib import pyplot as plt
from rpy2.robjects import numpy2ri, pandas2ri
from rpy2.robjects.conversion import localconverter
from scipy.sparse import issparse

# Suppress verbose logging from Scanpy
sc.settings.verbosity = 0

# Set figure parameters for clean, minimal plots
sc.set_figure_params(dpi=80, facecolor="white", frameon=False)

rcb.logger.setLevel(logging.ERROR)

%load_ext rpy2.ipython

ln.connect("theislab/sc-best-practices")

ln.track("Z95qTilYUzGh")
```

Output

``` myst-jp-stream-output
→ connected lamindb: theislab/sc-best-practices
```

``` myst-jp-stream-output
→ loaded Transform('Z95qTilYUzGh0008', key='normalization.ipynb'), started new Run('dTkBnbvIpXYSgsRM') at 2026-09-29 11:55:39 UTC
```

``` myst-jp-stream-output
→ notebook imports: lamindb-core==2.10.0 matplotlib==3.11.2 numpy==2.5.3 rpy2-rinterface==3.6.7 rpy2-robjects==3.6.5 scanpy==1.12.4 scipy==1.18.1 seaborn==0.13.2
```

``` myst-jp-stream-output
• tip: to identify the notebook across renames, pass the uid: ln.track("Z95qTilYUzGh")
```

```
af = ln.Artifact.connect("theislab/sc-best-practices").get(
    key="preprocessing_visualization/s4d8_quality_control.h5ad", is_latest=True
)
adata = af.load()
adata
```

`AnnData object with n_obs × n_vars = 15998 × 20362 obs: 'n_genes_by_counts', 'log1p_n_genes_by_counts', 'total_counts', 'log1p_total_counts', 'pct_counts_in_top_20_genes', 'total_counts_mt', 'log1p_total_counts_mt', 'pct_counts_mt', 'total_counts_ribo', 'log1p_total_counts_ribo', 'pct_counts_ribo', 'total_counts_hb', 'log1p_total_counts_hb', 'pct_counts_hb', 'logit_mt_fraction', 'outlier', 'mt_outlier', 'soupx_groups', 'scDblFinder_score', 'scDblFinder_class' var: 'gene_ids', 'feature_types', 'genome', 'interval', 'mt', 'ribo', 'hb', 'n_cells_by_counts', 'mean_counts', 'log1p_mean_counts', 'pct_dropout_by_counts', 'total_counts', 'log1p_total_counts', 'n_cells' layers: 'counts', 'soupX_counts', None (.X)`

We can now inspect the distribution of the raw counts which we already calculated during quality control. This step can be neglected during a standard single-cell analysis pipeline, but might be helpful to understand the different normalization concepts.

```
p1 = sns.histplot(adata.obs["total_counts"], bins=100, kde=False)
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/f728298c87fdc620ca8bf4b512c99167.png)

## Shifted logarithm[¶](#shifted-logarithm "Link to this Section")

The first normalization technique we will introduce is the shifted logarithm which is based on the delta method Dorfman, 1938. The delta method applies a nonlinear function $f(Y)$f(Y) to the raw counts $Y$Y and aims to make the variances across the dataset more similar.

The shifted logarithm tackles this by

$$f(y) = \log\left( \frac{y}{s} + y_{0} \right)$$f(y)=log(sy​+y0​)[(1)](#O8qIDUYxaZ "Link to this Equation")

with $y$y being the raw counts, $s$s being a so-called size factor and $y_{0}$y0​ describing a pseudo-count. The size factors are determined for each cell to account for variations in sampling effects and different cell sizes. The size factor for a cell $c$c can be calculated by

$$s_{c} = \frac{\sum\limits_{g}y_{gc}}{L}$$sc​=L∑g​ygc​​[(2)](#gcuZnxjixh "Link to this Equation")

with $g$g indexing different genes and $L$L describing a target sum. There are different approaches to determine the size factors from the data. We will leverage the scanpy default in this section with $L$L being the median raw count depth in the dataset. Many analysis templates use fixed values for $L$L, for example $L = 10^{5}$L=105, or $L = 10^{6}$L=106 resulting in values commonly known as counts per million (CPM). For a beginner, these values may seem arbitrary, but it can lead to much larger overdispersions than typically seen in single-cell datasets.

Overdispersion

Overdispersion describes the presence of a greater variability in the dataset than one would expect.

The shifted logarithm is a fast normalization technique, outperforms other methods for uncovering the latent structure of the dataset (especially when followed by principal component analysis), and works beneficial for stabilizing variance for subsequent dimensionality reduction and identification of differentially expressed genes. We will now inspect how to apply this normalization method to our dataset. The shifted logarithm can be conveniently called with scanpy by running `pp.normalize_total` with `target_sum=None`. We are setting the `inplace` parameter to `False` as we want to explore three different normalization techniques in this tutorial. The second step now uses the scaled counts and we obtained the first normalized count matrix.

```
scales_counts = sc.pp.normalize_total(adata, target_sum=None, inplace=False)
# log1p transform
adata.layers["log1p_norm"] = sc.pp.log1p(scales_counts["X"], copy=True)
```

We can now inspect how the distribution of our counts changed after we applied the shifted logarithm and compare it to the total count from our raw (but filtered) dataset.

```
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
p1 = sns.histplot(adata.obs["total_counts"], bins=100, kde=False, ax=axes[0])
axes[0].set_title("Total counts")
p2 = sns.histplot(adata.layers["log1p_norm"].sum(1), bins=100, kde=False, ax=axes[1])
axes[1].set_title("Shifted logarithm")
plt.show()
```

![\<Figure size 800x400 with 2 Axes\>](https://www.sc-best-practices.org/build/17f321804e622e728f688b9703cd9df4.png)

A second normalization method, which is also based on the delta method, is Scran’s pooling-based size factor estimation method. Scran follows the same principles as the shifted logarithm by calculating $f(y) = \log(\frac{y}{s} + y_{0})$f(y)=log(sy​+y0​) with $y$y being the raw counts, $s$s the size factor and $y_{0}$y0​ describing a pseudo-count. The only difference now is that Scran leverages a deconvolution approach to estimate the size factors based on a linear regression over genes for pools of cells. This approach aims to better account for differences in count depths across all cells present in the dataset.

Cells are partitioned into pools and Scran estimates pool-based size factors using a linear regression over genes. Scran was extensively tested for batch correction tasks and can be easily called with the respective R package.

Scran’s pooling-based size factor estimation method

Scran estimates size factors for single cells by first pooling cells (combining the counts from multiple cells into a single “pseudo-sample”, or pool, by summing their gene expression values) into overlapping groups to reduce noise. It calculates size factors for these pools using gene-wise comparisons (via linear regression), then uses a deconvolution step to infer individual cell size factors from the pooled estimates. This approach improves normalization in sparse single-cell RNA-seq data by leveraging shared information across cells.

```
from scipy.sparse import csr_matrix
```

```
%%R
library(scran)
library(BiocParallel)
```

Output

`Loading required package: SingleCellExperiment Loading required package: SummarizedExperiment Loading required package: MatrixGenerics Loading required package: matrixStats Attaching package: ‘MatrixGenerics’ The following objects are masked from ‘package:matrixStats’: colAlls, colAnyNAs, colAnys, colAvgsPerRowSet, colCollapse, colCounts, colCummaxs, colCummins, colCumprods, colCumsums, colDiffs, colIQRDiffs, colIQRs, colLogSumExps, colMadDiffs, colMads, colMaxs, colMeans2, colMedians, colMins, colOrderStats, colProds, colQuantiles, colRanges, colRanks, colSdDiffs, colSds, colSums2, colTabulates, colVarDiffs, colVars, colWeightedMads, colWeightedMeans, colWeightedMedians, colWeightedSds, colWeightedVars, rowAlls, rowAnyNAs, rowAnys, rowAvgsPerColSet, rowCollapse, rowCounts, rowCummaxs, rowCummins, rowCumprods, rowCumsums, rowDiffs, rowIQRDiffs, rowIQRs, rowLogSumExps, rowMadDiffs, rowMads, rowMaxs, rowMeans2, rowMedians, rowMins, rowOrderStats, rowProds, rowQuantiles, rowRanges, rowRanks, rowSdDiffs, rowSds, rowSums2, rowTabulates, rowVarDiffs, rowVars, rowWeightedMads, rowWeightedMeans, rowWeightedMedians, rowWeightedSds, rowWeightedVars Loading required package: GenomicRanges Loading required package: stats4 Loading required package: BiocGenerics Loading required package: generics Attaching package: ‘generics’ The following objects are masked from ‘package:base’: as.difftime, as.factor, as.ordered, intersect, is.element, setdiff, setequal, union Attaching package: ‘BiocGenerics’ The following objects are masked from ‘package:stats’: IQR, mad, sd, var, xtabs The following objects are masked from ‘package:base’: anyDuplicated, aperm, append, as.data.frame, basename, cbind, colnames, dirname, do.call, duplicated, eval, evalq, Filter, Find, get, grep, grepl, is.unsorted, lapply, Map, mapply, match, mget, order, paste, pmax, pmax.int, pmin, pmin.int, Position, rank, rbind, Reduce, rownames, sapply, saveRDS, table, tapply, unique, unsplit, which.max, which.min Loading required package: S4Vectors Attaching package: ‘S4Vectors’ The following object is masked from ‘package:utils’: findMatches The following objects are masked from ‘package:base’: expand.grid, I, unname Loading required package: IRanges Loading required package: Seqinfo Loading required package: Biobase Welcome to Bioconductor Vignettes contain introductory material; view with 'browseVignettes()'. To cite Bioconductor, see 'citation("Biobase")', and for packages 'citation("pkgname")'. Attaching package: ‘Biobase’ The following object is masked from ‘package:MatrixGenerics’: rowMedians The following objects are masked from ‘package:matrixStats’: anyMissing, rowMedians Loading required package: scuttle `

`scran` requires a coarse clustering input to improve size factor estimation performance. In this tutorial, we use a simple preprocessing approach and cluster the data at a low resolution to get an input for the size factor estimation. The basic preprocessing includes assuming all size factors are equal (library size normalization to counts per million - CPM) and log-transforming the count data.

```
# Preliminary clustering for differentiated normalisation
adata_pp = adata.copy()
sc.pp.normalize_total(adata_pp)
sc.pp.log1p(adata_pp)
sc.pp.pca(adata_pp, n_comps=15)
sc.pp.neighbors(adata_pp)
sc.tl.leiden(
    adata_pp, key_added="groups", flavor="igraph", n_iterations=2, directed=False
)
```

We now add `data_mat` and our computed groups into our R environment.

```
# IMPORTANT: scran's computeSumFactors requires raw counts (not normalized or log-transformed).
# adata_pp.X is log-normalized and used only for clustering, so we pass the original counts here instead.
data_mat = adata.layers["counts"].T
# convert to CSC if possible. See https://github.com/MarioniLab/scran/issues/70
if issparse(data_mat):
    if data_mat.nnz > 2**31 - 1:
        data_mat = data_mat.tocoo()
    else:
        data_mat = data_mat.tocsc()
    # Convert sparse matrix to dense numpy array
    data_mat = data_mat.toarray()

with localconverter(ro.default_converter + numpy2ri.converter):
    ro.globalenv["data_mat"] = data_mat

with localconverter(ro.default_converter + pandas2ri.converter):
    ro.globalenv["input_groups"] = adata_pp.obs["groups"]
```

We can now also delete the copy of our anndata object, as we obtained all objects needed in order to run scran.

```
del adata_pp
```

We now compute the size factors based on the groups of cells we calculated before.

```
%%R -o size_factors

size_factors = sizeFactors(
    computeSumFactors(
        SingleCellExperiment(
            list(counts=data_mat)), 
            clusters = input_groups,
            min.mean = 0.1,
            BPPARAM = MulticoreParam()
    )
)
```

Output

We save `size_factors` in `.obs` and are now able to normalize the data and subsequently apply a log1p transformation.

```
adata.obs["size_factors"] = size_factors
scran = adata.X / adata.obs["size_factors"].values[:, None]
scran_logged = np.log1p(scran)
adata.layers["scran_normalization"] = csr_matrix(scran_logged)
```

```
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
p1 = sns.histplot(adata.obs["total_counts"], bins=100, kde=False, ax=axes[0])
axes[0].set_title("Total counts")
p2 = sns.histplot(
    adata.layers["scran_normalization"].sum(1), bins=100, kde=False, ax=axes[1]
)
axes[1].set_title("log1p with Scran estimated size factors")
plt.show()
```

![\<Figure size 800x400 with 2 Axes\>](https://www.sc-best-practices.org/build/c1a5bab0581582a36dbc3464bbbf82cf.png)

## Analytic Pearson residuals[¶](#analytic-pearson-residuals "Link to this Section")

The third normalization technique we are introducing in this chapter is the analytic approximation of Pearson residuals. This normalization technique was motivated by the observation that cell-to-cell variation in scRNA-seq data might be confounded by biological heterogeneity with technical effects. The method utilizes Pearson residuals from ‘regularized negative binomial regression’ to calculate a model of technical noise in the data. It explicitly adds the count depth as a covariate in a generalized linear model. [Germain *et al.*, 2020](https://doi.org/10.1186/s13059-020-02136-7) showed in an independent comparison of different normalization techniques that this method removed the impact of sampling effects while preserving cell heterogeneity in the dataset. Notably, analytic Pearson residuals do not require downstream heuristic steps like pseudo-count addition or log transformation. Furthermore, [Lause *et al.*, 2021](https://doi.org/10.1186/s13059-021-02451-7) and [Klebanoff, 2023](https://doi.org/10.1101/2023.12.21.572783) recommend the use of approximate analytic Pearson residuals as a robust and effective normalization method for single-cell RNA-seq UMI data. The output of this method is normalized values that can be positive or negative. Negative residuals for a cell and gene indicate that fewer counts are observed than expected compared to the gene’s average expression and cellular sequencing depth. Positive residuals indicate more counts respectively. Analytic Pearson residuals are implemented in scanpy and can directly be calculated on the raw count matrix.

Pearson residual

A Pearson residual is a measure used in statistical modeling to evaluate how well a model’s predicted values match the observed data. It tells you how far off a prediction is, taking into account the variability expected under the model.

The Pearson residual is given by:

$$r_{i} = \frac{y_{i} - {\hat{\mu}}_{i}}{\sqrt{{\hat{V}}_{i}}}$$ri​=V^i​​yi​−μ^​i​​[(3)](#xQWx7g9P1u "Link to this Equation")

where:

- $y_{i}$yi​ is the observed value

- ${\hat{\mu}}_{i}$μ^​i​ is the model’s predicted value for that observation

- ${\hat{V}}_{i}$V^i​ is the estimated variance for that observation

```
analytic_pearson = sc.experimental.pp.normalize_pearson_residuals(adata, inplace=False)
adata.layers["analytic_pearson_residuals"] = csr_matrix(analytic_pearson["X"])
```

```
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
p1 = sns.histplot(adata.obs["total_counts"], bins=100, kde=False, ax=axes[0])
axes[0].set_title("Total counts")
p2 = sns.histplot(
    adata.layers["analytic_pearson_residuals"].sum(1), bins=100, kde=False, ax=axes[1]
)
axes[1].set_title("Analytic Pearson residuals")
plt.show()
```

![\<Figure size 800x400 with 2 Axes\>](https://www.sc-best-practices.org/build/94538cf099d1e654723fb6046ceefdeb.png)

We applied different normalization techniques to our dataset and saved them as separate layers to our anndata object. Depending on the downstream analysis task it can be favourable to use a differently normalized layer and assess the result.

The code below is to save the adata object on our database.

```
af = ln.Artifact.from_anndata(
    adata,
    key="preprocessing_visualization/s4d8_normalization.h5ad",
    description="anndata after three different normalization methods",
).save()
af
```

Output

``` myst-jp-stream-output
→ creating new artifact version for key 'preprocessing_visualization/s4d8_normalization.h5ad' in storage 's3://lamin-eu-central-1/VPwcjx3CDAa2'
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad:  0.0%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad:  1.1%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad:  3.2%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad:  4.3%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 10.7%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 11.8%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 16.1%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 22.5%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 25.7%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 29.0%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 33.3%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 36.5%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 40.8%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 44.0%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 45.0%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 51.5%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 54.7%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 59.0%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 61.1%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 65.4%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 69.7%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 71.9%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 76.2%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 81.5%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 83.7%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 86.9%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 94.4%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 96.8%
```

``` myst-jp-stream-output
... uploading p24SHFvXmfAdGrmj0005.h5ad: 100.0%
• replacing the existing cache path /home/lheumos/.cache/lamindb/lamin-eu-central-1/VPwcjx3CDAa2/preprocessing_visualization/s4d8_normalization.h5ad
```

`Artifact(uid='p24SHFvXmfAdGrmj0005', key='preprocessing_visualization/s4d8_normalization.h5ad', description='anndata after three different normalization methods', suffix='.h5ad', kind='dataset', otype='AnnData', size=4887965616, hash='jRMmGbK1zI9exl6jAF2nT4', n_files=None, n_observations=15998, extra_data=None, branch_id=1, created_on_id=1, space_id=1, storage_id=1, run_id=147, schema_id=None, created_by_id=2, created_at=2026-09-29 11:57:00 UTC, is_locked=False, version_tag=None, is_latest=True)`

## Contributors[¶](#contributors "Link to this Section")

We gratefully acknowledge the contributions of:

### Authors[¶](#authors "Link to this Section")

- Anna Schaar

- Seo H. Kim

### Reviewers[¶](#reviewers "Link to this Section")

- Lukas Heumos

References[¶](#references "Link to References")

1.  Ahlmann-Eltze, C., & Huber, W. (2023). Comparison of Transformations for Single-Cell RNA-Seq Data. *Nature Methods*. [10.1038/s41592-023-01814-1](https://doi.org/10.1038/s41592-023-01814-1)
2.  Dorfman, R. (1938). A note on the! d-method for finding variance formulae. *Biometric Bulletin*.
3.  Germain, P.-L., Sonrel, A., & Robinson, M. D. (2020). pipeComp, a general framework for the evaluation of computational pipelines, reveals performant single cell RNA-seq preprocessing tools. *Genome Biology*, *21*(1), 227. [10.1186/s13059-020-02136-7](https://doi.org/10.1186/s13059-020-02136-7)
4.  Lause, J., Berens, P., & Kobak, D. (2021). Analytic Pearson Residuals for Normalization of Single-Cell RNA-Seq UMI Data. *Genome Biology*, *22*(1), 258. [10.1186/s13059-021-02451-7](https://doi.org/10.1186/s13059-021-02451-7)
5.  Klebanoff, V. (2023). Normalization and gene selection for single-cell RNA-seq UMI data using sampling-adjusted sums of squares of Pearson residuals with a Poisson model. *bioRxiv*. [10.1101/2023.12.21.572783](https://doi.org/10.1101/2023.12.21.572783)

[Preprocessing and visualizationQuality Control](https://www.sc-best-practices.org/preprocessing-visualization/quality-control)[Preprocessing and visualizationFeature selection](https://www.sc-best-practices.org/preprocessing-visualization/feature-selection)
