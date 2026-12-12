# Differential gene expression analysis

> Source: https://www.sc-best-practices.org/conditions/differential-gene-expression

🧠 Key takeaways

In scRNA-seq, there are two main approaches to identify differentially expressed genes: the sample-level view and the cell-level view. The sample-level approach has been shown to outperform the cell-level approach for scRNA-seq data.

In the sample-level view, a pseudobulk sample is created for each patient and cell type by aggregating counts (e.g., summing across cells). These pseudobulk profiles can then be analyzed using tools such as edgeR or DESeq2, which were originally developed for bulk RNA-seq data.

Explore your data before modeling. Performing PCA on pseudobulk samples can reveal major sources of variation that should be accounted for in your design matrix.

Remove lowly expressed genes separately for each cell type, as different cell populations express distinct gene sets.

If your dataset contains different subgroups, construct a design matrix that includes all relevant covariates. You can then define contrasts to test the specific comparisons of interest.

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

## Motivation[¶](#conditions-differential-gene-expression-key-takeaway-1 "Link to this Section")

This chapter is a more detailed continuation of the [annotation](https://www.sc-best-practices.org/glossary#term-annotation) [subchapter](https://www.sc-best-practices.org/cellular-structure/annotation#cellular-structure-annotation-dge) which already introduced [differential gene expression (DGE)](https://www.sc-best-practices.org/glossary#term-differential-gene-expression-dge) as a tool to annotate [clusters](https://www.sc-best-practices.org/glossary#term-cluster) with [cell types](https://www.sc-best-practices.org/glossary#term-cell-type). Here, we focus on more advanced use-cases of differential gene expression testing in complex experimental designs, which involve one or more conditions such as diseases, genetic knockouts or drugs. In such cases we are commonly interested in the magnitude and significance of differences in gene expression patterns between the condition of interest and a reference. This reference can be everything but is commonly a healthy sample. This statistical test can be applied to arbitrary groups, but in the case of single-cell [RNA](https://www.sc-best-practices.org/glossary#term-rna)-Seq is commonly applied on the cell type level.

![DGE analysis overview](https://www.sc-best-practices.org/build/differential_gene_ex-31d9553d65c44f674ce98b52d87aa7ec.jpg)

[Figure 1:](#differential-gene-expression-overview "Link to this figure")DGE analysis attempts to infer genes that are statistically significantly over- or underexpressed between any compared groups (commonly between healthy and condition per cell type).

The outcome of such an analysis could be genesets which effect and potentially explain any observed phenotypes. These genesets can then be examined more closely with respect to, for example, affected pathways or induced cell-cell communication changes.

A differential gene expression test usually returns the log2 fold-change and the adjusted p-value per compared genes per compared conditions. This list can then be sorted by p-value and investigated in more detail.

The popular student’s t-test is one way of conducting such a test. However, it fails to take several single-cell RNA-seq peculiarities into account such as the excess number of zeros originating from [dropouts](https://www.sc-best-practices.org/glossary#term-dropout) or the need for complex experimental designs. More specifically, very rarely does one have sufficient sample numbers to accurately estimate the variance without pooling information across genes. Moreover, raw counts are never an absolute measurement of expression for a specific gene within a given sample. The actual read number per gene depends on the efficiency of the [library](https://www.sc-best-practices.org/glossary#term-library) preparation, the amount of contamination from non-coding transcripts and the [sequencing](https://www.sc-best-practices.org/glossary#term-sequencing) depth. It does therefore lack in both, sensitivity and specificity for single-cell RNA-seq, let alone experimental design flexibility.

As a result, DGE testing is a classic bioinformatics problem which has been tackled by many tools already. Generally, the problem is currently being approached from two views, the sample-level view where expression is aggregated to create “[pseudobulks](https://www.sc-best-practices.org/glossary#term-pseudobulk)" and then analysed with methods originally designed for [bulk expression](https://www.sc-best-practices.org/glossary#term-bulk-rna-sequencing) samples such as edgeR [Robinson *et al.*, 2010](https://doi.org/10.1093/bioinformatics/btp616) or DEseq2 [Love *et al.*, 2014](https://doi.org/10.1186/s13059-014-0550-8) and the cell-level view where [cells](https://www.sc-best-practices.org/glossary#term-cell) are modeled individually using generalized mixed effect models such as MAST [Finak *et al.*, 2015](https://doi.org/10.1186/s13059-015-0844-5) or glmmTMB [Brooks *et al.*, 2017](https://doi.org/10.32614/RJ-2017-066). The consensus and robustness across datasets for DGE tools is low [Wang *et al.*, 2019](https://doi.org/10.1186/s12859-019-2599-6)Das *et al.*, 2021. As previously described, although single-cell data contains technical noise artifacts such as dropout, zero-inflation and high cell-to-cell variability [Hicks *et al.*, 2017](https://doi.org/10.1093/biostatistics/kxx053)[Vallejos *et al.*, 2017](https://doi.org/10.1038/nmeth.4292)[Luecken & Theis, 2019](https://doi.org/10.15252/msb.20188746), methods designed for bulk RNA-seq data performed favorably compared to methods explicitly designed for scRNA-seq data Das *et al.*, 2021[Soneson & Robinson, 2018](https://doi.org/10.1038/nmeth.4612)[Jaakkola *et al.*, 2016](https://doi.org/10.1093/bib/bbw057)[Squair *et al.*, 2021](https://doi.org/10.1038/s41467-021-25960-2). Single-cell specific methods were found to be especially prone to wrongly labeling highly expressed genes as differentially expressed.

A recent study highlighted the issue of pseudoreplication where inferential statistics is applied to biological replicates which are not statistically independent. Failing to account for the inherent correlation of replicates (cells from the same individual) inflates the false discovery rate (FDR) [Squair *et al.*, 2021](https://doi.org/10.1038/s41467-021-25960-2)[Zimmerman *et al.*, 2021](https://doi.org/10.1038/s41467-021-21038-1)[Junttila *et al.*, 2022](https://doi.org/10.1101/2022.02.16.480662). Therefore, [batch effect](https://www.sc-best-practices.org/glossary#term-batch-effect) correction or the aggregation of cell-type-specific expression values within an individual through either a sum, mean or random effect per individual, that is pseudobulk generation, should be applied prior to DGE analysis to account for within-sample correlations [Zimmerman *et al.*, 2021](https://doi.org/10.1038/s41467-021-21038-1). Generally, both, pseudobulk methods with sum aggregation such as edgeR, DESeq2, or Limma [Ritchie *et al.*, 2015](https://doi.org/10.1093/nar/gkv007) and mixed models such as MAST with random effect setting were found to be superior compared to naive methods, such as the popular Wilcoxon rank-sum test or Seurat’s [Hao *et al.*, 2021](https://doi.org/10.1016/j.cell.2021.04.048) latent models, which do not account for them [Junttila *et al.*, 2022](https://doi.org/10.1101/2022.02.16.480662).

In matters arising from the Zimmerman paper, Murphy et al. critically examined the Zimmerman [benchmarking](https://www.sc-best-practices.org/glossary#term-benchmark) strategy and improved it [Murphy & Skene, 2022](https://doi.org/10.1038/s41467-022-35519-4). They came to the conclusion that pseudobulk methods perform best but whether sum or mean aggregation works better requires further investigation.

Hence, in this notebook, we demonstrate how to perform DGE analysis using the pseudobulk approach. We choose DESeq2 due to its Python implementation, PyDESeq2. However, the code can be easily adapted for use with edgeR by following the [pertpy tutorial on differential gene expression](https://pertpy.readthedocs.io/en/stable/tutorials/notebooks/differential_gene_expression.html#differential-expression-testing-with-edger). For this chapter, we combined parts of the tutorials from [decoupler](https://decoupler.readthedocs.io/en/latest/notebooks/scell/rna_psbk.html) and [pertpy](https://pertpy.readthedocs.io/en/stable/tutorials/notebooks/differential_gene_expression.html). Please refer to their documentation for more details.

## Environment setup[¶](#environment-setup "Link to this Section")

```
import decoupler as dc
import lamindb as ln
import numpy as np
import pandas as pd
import pertpy as pt
import scanpy as sc

ln.connect("theislab/sc-best-practices")

ln.track("zt7x1ebMcoIA")
```

Output

``` myst-jp-stream-output
→ connected lamindb: theislab/sc-best-practices
```

``` myst-jp-stream-output
→ found notebook differential_gene_expression.ipynb, making new version -- luisheinzlmeier already works on this draft
```

``` myst-jp-stream-output
→ created Transform('zt7x1ebMcoIA0001', key='differential_gene_expression.ipynb'), started new Run('vEbb3sduUoKQ5nDY') at 2026-09-29 19:17:12 UTC
```

``` myst-jp-stream-output
→ notebook imports: decoupler==2.2.0 lamindb-core==2.8.1 numpy==2.5.3 pandas==2.3.3 pertpy==1.2.0 scanpy==1.12.3
```

## Preparing the dataset[¶](#preparing-the-dataset "Link to this Section")

We will use the Kang dataset, which is a 10x droplet-based scRNA-seq peripheral blood mononuclear cell (PBMC) data from 8 Lupus patients before and after 6h-treatment with INF-β (16 samples in total) Kang *et al.*, 2018. Interferon beta is used in the form of natural fibroblast or recombinant preparations (interferon beta-1a and interferon beta-1b) and exerts antiviral and antiproliferative properties similar to those of interferon alpha. Interferon beta has been approved for the treatment of relapsing–remitting multiple sclerosis and secondary progressive multiple sclerosis.

First, we load the full dataset.

```
adata = ln.Artifact.get(
    key="conditions/differential_gene_expression.h5ad",
).load()
adata
```

`AnnData object with n_obs × n_vars = 24673 × 15706 obs: 'nCount_RNA', 'nFeature_RNA', 'tsne1', 'tsne2', 'label', 'cluster', 'cell_type', 'replicate', 'nCount_SCT', 'nFeature_SCT', 'integrated_snn_res.0.4', 'seurat_clusters' var: 'name' obsm: 'X_pca', 'X_umap'`

We will need `label` (which contains the condition label), `replicate` (patient id) and `cell_type` columns of the `.obs`.

```
adata.obs[:5]
```

Loading...

We will need to work with raw counts so we check that `.X` indeed contains raw counts and put them into the `counts` layer of our [AnnData](https://www.sc-best-practices.org/glossary#term-anndata) object.

```
X = adata.X.data
np.array_equal(X, np.round(X))
```

`True`

```
adata.layers["counts"] = adata.X.copy()
```

We have 8 control and 8 disease patients.

```
print(len(adata[adata.obs["label"] == "ctrl"].obs["replicate"].cat.categories))
print(len(adata[adata.obs["label"] == "stim"].obs["replicate"].cat.categories))
```

``` myst-jp-stream-output
8
8
```

We filter cells which have less than 200 genes and genes which were found in less than 3 cells for a rudimentary quality control.

```
sc.pp.filter_cells(adata, min_genes=200)
sc.pp.filter_genes(adata, min_cells=3)
adata.shape
```

`(24562, 15701)`

## Pseudobulking[¶](#conditions-differential-gene-expression-key-takeaway-2 "Link to this Section")

Since PyDESeq2 was introduced as a method for DGE analysis for bulk data, we first need to create pseudobulk samples from our single-cell dataset. For each patient we create one pseudobulk sample per cell type by aggregating the cells from each subpopulation and taking the sum of gene expression counts. Regardless of whether we want to run the analysis only on a few cell subpopulations and fit a model for each one of them separately or fit one model for all of them, we first need to prepare the data.

Since we need to create pseudobulks for each patient-condition combination, we first need to create such a column by concatenating `replicate` and `label`.

```
adata.obs["sample"] = pd.Categorical(
    f"{rep}_{l}" for rep, l in zip(
        adata.obs["replicate"],
        adata.obs["label"],
        strict=False
    )
)
```

Next, we generate pseudobulk samples using decoupler. With 8 patients, 8 cell types, and 2 conditions (`ctrl` and `stim`), this yields a total of 128 pseudobulks (8 x 8 x 2).

```
adata_pb = dc.pp.pseudobulk(
    adata, sample_col="sample",
    groups_col="cell_type",
    layer="counts",
    mode="sum"
)
adata_pb
```

`AnnData object with n_obs × n_vars = 128 × 15701 obs: 'sample', 'cell_type', 'label', 'replicate', 'psbulk_cells', 'psbulk_counts' var: 'name', 'n_cells' layers: 'psbulk_props'`

Low-quality samples can be filtered using two criteria: the number of cells (`psbulk_cells`) and the total count sum (`psbulk_counts`). These metrics can be visualized in the following plot to guide filtering decisions.

```
dc.pl.filter_samples(
    adata=adata_pb,
    groupby=["label", "cell_type", "replicate"],
    min_cells=10,
    min_counts=1000,
    figsize=(5, 8),
)
```

![\<Figure size 500x800 with 3 Axes\>](https://www.sc-best-practices.org/build/03a0e7179a71ecac941d819c82e9e0d3.png)

While thresholds are dataset-specific and arbitrary, a commonly used guideline is to retain samples with a minimum of 10 cells and 1,000 total counts. Applying these thresholds (indicated by dashed lines) restricts the dataset to pseudobulks in the upper-right quadrant. The filtering step can be carried out with `decoupler.pp.filter_samples()`.

```
dc.pp.filter_samples(adata_pb, min_cells=10,min_counts=1000)
```

After filtering out low-quality samples, we can visualize the remaining profiles. All megakaryocyte pseudobulk samples failed quality control, and two CD8 T cell samples were removed.

```
dc.pl.obsbar(adata=adata_pb, y="cell_type", hue="label", figsize=(6, 3))
```

![\<Figure size 600x300 with 1 Axes\>](https://www.sc-best-practices.org/build/57ca7aa8479c33fe377871125a5eafb9.png)

## Variability Exploration[¶](#conditions-differential-gene-expression-key-takeaway-3 "Link to this Section")

The validity of DGE results highly depends on the capture of the major axis of variations in the statistical model. Intermediate data exploration steps such as [principal component analysis (PCA)](https://www.sc-best-practices.org/glossary#term-principal-component-analysis-pca) or multidimensional scaling (MDS) on pseudobulk samples allow for the identification of the sources of variation and thus can guide the construction of corresponding design and contrast matrices that model the data [Law *et al.*, 2020](https://pubmed.ncbi.nlm.nih.gov/33604029).

Failing to account for multiple sources of biological variability for experiments which include biological replicates will inflate the FDR Thurman *et al.*, 2021[Lähnemann *et al.*, 2020](https://doi.org/10.1186/s13059-020-1926-6). While increasing the number of cells per individual increases the precision, it has a limited effect on the power for the detection of differences across individuals. Therefore, the best way to increase statistical power is to increase the number of independent experimental samples [Zimmerman *et al.*, 2021](https://doi.org/10.1038/s41467-021-21038-1).

Since our data has already been generated, we cannot further increase the number of independent experimental samples. Nevertheless, we will now explore our data to determine the major axes of variation to properly generate our design matrices.

We perform very basic exploratory data analysis on the generated pseudo-replicates to identify potential outliers among patients or pseudobulks. These outliers can then be excluded to avoid biasing the differential expression results. We store the raw counts in the `'counts'` layer, then normalize and scale them before computing PCA. Afterwards, we revert to the raw counts for [downstream analysis](https://www.sc-best-practices.org/glossary#term-downstream-analysis).

```
adata_pb.layers['counts'] = adata_pb.X.copy()

sc.pp.normalize_total(adata_pb, target_sum=1e6)
sc.pp.log1p(adata_pb)
sc.pp.scale(adata_pb, max_value=10)
sc.tl.pca(adata_pb)

dc.pp.swap_layer(adata=adata_pb, key="counts", inplace=True)
```

We also include `psbulk_counts_log` and `psbulk_cells_log` because taking the log makes library sizes (`psbulk_counts` and `psbulk_cells`) less skewed and allows more reliable detection of correlations with principal components.

```
adata_pb.obs["psbulk_counts_log"] = np.log(adata_pb.obs["psbulk_counts"])
adata_pb.obs["psbulk_cells_log"] = np.log(adata_pb.obs["psbulk_cells"])
```

```
dc.tl.rankby_obsm(adata_pb, key="X_pca")
sc.pl.pca_variance_ratio(adata_pb)
dc.pl.obsm(
    adata=adata_pb,
    return_fig=True,
    nvar=5,
    titles=["PC scores", "Adjusted p-values"],
    figsize=(10, 5)
)
```

![\<Figure size 640x480 with 1 Axes\>](https://www.sc-best-practices.org/build/13c7efeff7f5482d8f170c2520f7be6b.png)![\<Figure size 1000x500 with 17 Axes\>](https://www.sc-best-practices.org/build/cee107bd6be2306089ca5bcbeec322d3.png)

In this dataset, PC1 appears to explain the largest proportion of variance because it shows the highest variance ratio of around 0.13. It is associated with the metadata variables cell type and pseudobulk cells. Metadata variables associated with PCs that capture a substantial amount of variance are important and should be accounted for as relevant covariates (e.g., include in the design matrix) in downstream differential expression analysis when possible. The principal components can also be directly visualized, colored by these metadata variables.

```
adata_pb.obs = adata_pb.obs.sort_index(axis=1)
sc.pl.pca(adata_pb, color=adata_pb.obs, ncols=2, size=300)
```

![\<Figure size 1455.6x1920 with 12 Axes\>](https://www.sc-best-practices.org/build/04381257c80833c32d137a4c6ae89dcf.png)

We observe separation of cell types on the PCA plots as well as the separation into stimulated and unstimulated cells. For pseudobulk cells and counts, we can also observe some clustering, with high values appearing in the top left and top right regions. Looking more closely, we see that these clusters of high values partially overlap with specific cell type clusters: the top right cluster overlaps with CD4 T cells, while the top left cluster overlaps with CD14+ monocytes. This suggests that the number of cells and counts assigned to a pseudospot may depend on the pseudospot’s cell type. The covariates replicate and sample do not seem to be clearly correlated with the PCA components so we do not include any of them in our design matrix.

## One cell type or group[¶](#one-cell-type-or-group "Link to this Section")

If you already know which cell types to focus on, subset them at this step to reduce confounding factors. Otherwise, you can first [analyze the full dataset](#conditions-differential-gene-expression-key-takeaway-5) to identify the most affected cell types, then return to this step.

If variability exploration showed that cell types are associated with PCs, it may help to rerun it on your cell type subsets to see if covariate effects disappear. In our case, the association with pseudobulk cells disappears in CD14+ monocytes. That’s why we won’t include it into our first design matrix.

### Feature selection[¶](#conditions-differential-gene-expression-key-takeaway-4 "Link to this Section")

In addition to filtering low-quality samples, lowly or noisily expressed genes can also be filtered prior to DGE analysis. This step should be performed at the cell type level, as different cell types may express distinct sets of genes. We run the [pipeline](https://www.sc-best-practices.org/glossary#term-pipeline) on CD14+ monocytes subset of the data, as it was shown in the paper that the highest number of differentially expressed genes was identified in this subpopulation.

```
adata_mono = adata_pb[adata_pb.obs["cell_type"] == "CD14+ Monocytes"].copy()
adata_mono.shape
```

`(16, 15701)`

Two strategies are used to filter genes:

1.  `decoupler.pp.filter_by_expr`: Retains genes with a minimum total number of reads across all samples (`min_total_count`) and a minimum number of counts in a given number of samples (`min_count`). This approach was introduced in [edgeR](https://rdrr.io/bioc/edgeR/man/filterByExpr.html) [Robinson *et al.*, 2010](https://doi.org/10.1093/bioinformatics/btp616).

2.  `decoupler.pp.filter_by_prop`: Retains genes that are expressed in at least a specified proportion of cells (`min_prop`) across a minimum number of samples (`min_smpls`). The number of retained genes can be visualized, and the filtering parameters can be adjusted interactively.

```
dc.pl.filter_by_expr(
    adata=adata_mono,
    group="label",
    min_count=10,
    min_total_count=15,
    large_n=10,
    min_prop=0.7,
)
dc.pl.filter_by_prop(
    adata=adata_mono,
    min_prop=0.1,
    min_smpls=2,
)
```

![\<Figure size 400x300 with 2 Axes\>](https://www.sc-best-practices.org/build/b6de164f28be0ba2c11144baa66427a4.png)![\<Figure size 400x300 with 1 Axes\>](https://www.sc-best-practices.org/build/40da903d29e377e0ee98c9a8f3d9ee9c.png)

The top plot displays gene frequencies based on the `filter_by_expr` metrics, while the bottom plot corresponds to `filter_by_prop`. Dashed lines indicate the current threshold values. In the top plot, only genes in the upper-right quadrant are retained, in the bottom plot, only those to the right of the vertical line are kept.

Although filtering thresholds are arbitrary, a common heuristic is to look for bimodal distributions and set thresholds that separate low-quality genes from the rest. In this example, the default parameters retain a substantial number of genes while removing potentially noisy ones.

Once the threshold parameters are set, the actual gene filtering can be performed by simply changing `pl` to `pp`.

```
dc.pp.filter_by_expr(
    adata=adata_mono,
    group="label",
    min_count=10,
    min_total_count=15,
    large_n=10,
    min_prop=0.7,
)
dc.pp.filter_by_prop(
    adata=adata_mono,
    min_prop=0.1,
    min_smpls=2,
)
adata_mono.shape
```

`(16, 2345)`

### Differential expression testing with PyDESeq2[¶](#differential-expression-testing-with-pydeseq2 "Link to this Section")

We now switch to the pertpy package, as it makes it easier to use its built-in plotting functions. However, DGE analysis can also be performed manually using PyDESeq2. The interface of PyDESeq2 in pertpy is very similar.

At the next step, it is important to define an appropriate design matrix for the model. For this purpose, we strongly recommend reading [this guide](https://f1000research.com/articles/9-1444), which provides a helpful introduction to design matrices.

Understand the design syntax

We combine all the variables we would like to include in our model with a `+`. The variable names correspond to the column names ins `.obs`. Interactions between variables can be added to the model with `:`. For example, the model `y ~ a + b + a:b` includes the effect of `a` and `b` on `y` as well as how the effect of `a` on `y` changes depending on `b` and vice versa. In our context, `y` is the observed gene expression and `a` and `b` could be `label` and `cell_type`. Now it also becomes clear where the `~` comes from: It separates the two sides of a formula. So just add `~` at the beginning of your design. Besides that, it might be useful to know that `a * b` is shorthand for `a + b + a:b`. In most cases, this is all you need. For a deeper dive, we recommend reading the [formulaic](https://matthew.wardrop.casa/formulaic/latest/formulas/) and [patsy](https://patsy.readthedocs.io/en/latest/formulas.html) documentation.

```
pds2 = pt.tl.PyDESeq2(adata=adata_mono,design='~ label')
```

```
pds2.fit()
```

Output

``` myst-jp-stream-output
Using None as control genes, passed at DeseqDataSet initialization
```

``` myst-jp-stream-output
Fitting size factors...
... done in 0.00 seconds.
```

``` myst-jp-stream-output
Fitting dispersions...
```

``` myst-jp-stream-output
... done in 0.26 seconds.

Fitting dispersion trend curve...
... done in 0.03 seconds.

Fitting MAP dispersions...
```

``` myst-jp-stream-output
... done in 0.31 seconds.

Fitting LFCs...
```

``` myst-jp-stream-output
... done in 0.26 seconds.

Calculating cook's distance...
... done in 0.01 seconds.

Replacing 2 outlier genes.

Fitting dispersions...
... done in 0.01 seconds.

Fitting MAP dispersions...
... done in 0.01 seconds.

Fitting LFCs...
... done in 0.01 seconds.
```

Before testing, we check the dispersion estimates of the fitted model.

```
pds2.plot_disp_ests()
```

![\<Figure size 1920x1440 with 1 Axes\>](https://www.sc-best-practices.org/build/94266cc9868143ab5718a54bcced052f.png)

The gene-wise estimates (black) are shrunk towards the fitted trend (red) to obtain the final estimates (blue) used for testing. Here, the trend is flat because PyDESeq2 could not fit a parametric mean-dispersion relationship and fell back to the mean dispersion.

```
res_df = pds2.test_contrasts(pds2.contrast(
    column="label",
    baseline="ctrl",
    group_to_compare="stim")
)
```

Output

``` myst-jp-stream-output
Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [0. 1.]
              baseMean  log2FoldChange     lfcSE       stat        pvalue  \
index                                                                       
HES4        179.827743        6.600818  0.378994  17.416675  6.165787e-68   
ISG15     19252.031373        7.076825  0.420063  16.847048  1.102835e-63   
SDF4         28.927758       -0.757190  0.178373  -4.244993  2.186003e-05   
UBE2J2       25.529327       -0.889015  0.187872  -4.732029  2.222861e-06   
AURKAIP1    115.547324       -0.572923  0.097558  -5.872663  4.288503e-09   
...                ...             ...       ...        ...           ...   
CSTB       1201.426144        0.864196  0.189353   4.563945  5.020113e-06   
SUMO3        72.227191       -0.429376  0.109301  -3.928390  8.551647e-05   
PTTG1IP      54.543949        0.213317  0.135536   1.573880  1.155153e-01   
ITGB2        41.979324        1.341234  0.240238   5.582937  2.364909e-08   
PRMT2        70.413437        0.566703  0.149067   3.801672  1.437226e-04   

                  padj  
index                   
HES4      2.950769e-66  
ISG15     4.383302e-62  
SDF4      4.556601e-05  
UBE2J2    5.228294e-06  
AURKAIP1  1.300975e-08  
...                ...  
CSTB      1.133028e-05  
SUMO3     1.669743e-04  
PTTG1IP   1.438574e-01  
ITGB2     6.689639e-08  
PRMT2     2.746778e-04  

[2345 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.22 seconds.
```

```
res_df.head(10)
```

Loading...

Let’s take a look at the columns in the [results table](https://hbctraining.github.io/DGE_workshop_salmon/lessons/05_DGE_DESeq2_analysis2.html#:~:text=Results%20exploration):

- `variable`. gene name

- `baseMean`: mean of normalized counts for all samples

- `log_fc`: log2 fold change

- `lfcSE`: standard error

- `stat`: Wald statistic

- `p_value`: Wald test p-value

- `adj_p_value`: Benjamini-Hochberg adjusted p-values

The rows are sorted by `adj_p_value`. The `log_fc` always depends on the defined baseline. A positive `log_fc` means gene expression is higher in the group of interest compared to the baseline group, while negative values indicate lower expression. In this case, *IFITM2* increased by around 4.7 in stimulated compared to control CD14+ monocytes. In contrast, *VCAN* decreased by around 4.4 (see the plot below).

Next, we visualize the results.

```
pds2.plot_volcano(res_df, log2fc_threshold=0)
```

![\<Figure size 500x500 with 1 Axes\>](https://www.sc-best-practices.org/build/5aedc1ff7972f69acf616df712c5b22a.png)

The higher a point is on the y-axis, the smaller the `adj_p_value`. The further a point is from 0 on the x-axis, the larger the change in expression. Overall, this means that genes in the upper left and upper right regions of the plot show the strongest changes in gene expression and, at the same time, are also the least likely to have changes that occurred by chance.

The MA plot shows the log2 fold change of every gene against its mean expression, with significant genes highlighted. It reveals whether the detected changes are biased towards lowly or highly expressed genes.

```
pds2.plot_ma(res_df)
```

![\<Figure size 500x500 with 1 Axes\>](https://www.sc-best-practices.org/build/6c4e5c5adce7a32d0e1b5a65428f8e76.png)

We can also visualize our results for different subgroups. In this case, we plot the results for individual patients.

```
pds2.plot_paired(
    adata_mono,
    results_df=res_df,
    n_top_vars=4,
    groupby="label",
    pairedby="replicate"
)
```

![\<Figure size 2000x500 with 4 Axes\>](https://www.sc-best-practices.org/build/a58295de33a4dbbf6d16f1eefd03a9a5.png)

We can see that the CD14+ monocytes from patient 1015 appear to be highly responsive to the treatment.

```
af = ln.Artifact.from_dataframe(res_df, key="conditions/differential_gene_expression/res_df_CD14_Monocytes.parquet").save()
```

Output

``` myst-jp-stream-output
→ creating new artifact version for key 'conditions/differential_gene_expression/res_df_CD14_Monocytes.parquet' in storage 's3://lamin-eu-central-1/VPwcjx3CDAa2'
```

``` myst-jp-stream-output
... uploading Mem61XmLNGot02R90001.parquet:  0.0%
```

``` myst-jp-stream-output
... uploading Mem61XmLNGot02R90001.parquet: 100.0%
```

Downstream analysis

We save the differential gene expression results for downstream [gene set enrichment analysis](https://www.sc-best-practices.org/glossary#term-gene-set-enrichment-analysis-gsea). See the [corresponding chapter](https://www.sc-best-practices.org/conditions/gsea-pathway#population-contrast-enrichment-scoring) for details.

## Multiple cell types or groups[¶](#conditions-differential-gene-expression-key-takeaway-5 "Link to this Section")

If you’re unsure which cell type will be most affected by a treatment, a good starting point is to fit a model to the entire dataset. Afterwards, you can return to the analysis steps from the [first part of this chapter](#one-cell-type-or-group) and focus on the cell type of interest.

In addition, the following steps demonstrate how to handle analyses involving multiple groups within the data. You may already know which cell type you want to examine more closely, but your dataset might include multiple groups (e.g., sex, responder vs. non-responder status or age groups). Then, this section provides an initial glimpse of the types of questions you can explore for a single cell type across multiple groups.

Since we do not have particularly interesting subgroups within our CD14+ monocyte subset (`adata_mono`), we will instead analyze multiple cell types together. Because this analysis includes several cell types simultaneously, we will skip the feature selection step at this stage. Feature selection is better performed at the level of individual cell types, as different cell types can express distinct gene sets.

We will begin by constructing a simple [design matrix](#design-syntax).

```
pds2 = pt.tl.PyDESeq2(adata=adata_pb, design="~ label")
```

```
pds2.fit()
```

Output

``` myst-jp-stream-output
Using None as control genes, passed at DeseqDataSet initialization
```

``` myst-jp-stream-output
Fitting size factors...
... done in 0.02 seconds.
```

``` myst-jp-stream-output
Fitting dispersions...
```

``` myst-jp-stream-output
... done in 0.71 seconds.

Fitting dispersion trend curve...
... done in 0.18 seconds.

Fitting MAP dispersions...
```

``` myst-jp-stream-output
... done in 1.13 seconds.

Fitting LFCs...
```

``` myst-jp-stream-output
... done in 0.87 seconds.

Calculating cook's distance...
... done in 0.07 seconds.

Replacing 36 outlier genes.

Fitting dispersions...
... done in 0.01 seconds.

Fitting MAP dispersions...
... done in 0.01 seconds.

Fitting LFCs...
... done in 0.01 seconds.
```

```
res_df = pds2.compare_groups(
    adata_pb,
    column="label",
    baseline="ctrl",
    groups_to_compare=["stim"]
)
```

Output

``` myst-jp-stream-output
Fitting size factors...
```

``` myst-jp-stream-output
... done in 0.02 seconds.
```

``` myst-jp-stream-output
Using None as control genes, passed at DeseqDataSet initialization
```

``` myst-jp-stream-output
Fitting dispersions...
```

``` myst-jp-stream-output
... done in 0.71 seconds.

Fitting dispersion trend curve...
... done in 0.13 seconds.

Fitting MAP dispersions...
```

``` myst-jp-stream-output
... done in 0.58 seconds.

Fitting LFCs...
```

``` myst-jp-stream-output
... done in 1.18 seconds.

Calculating cook's distance...
... done in 0.08 seconds.

Replacing 36 outlier genes.

Fitting dispersions...
... done in 0.01 seconds.

Fitting MAP dispersions...
... done in 0.01 seconds.

Fitting LFCs...
... done in 0.01 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [0. 1.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        0.043299  2.311137  0.018735  0.985052   
RP11-206L10.2   0.030188       -0.014208  2.116110 -0.006714  0.994643   
RP11-206L10.9   0.047391        0.120756  1.838519  0.065681  0.947632   
FAM87B          0.053617       -0.028965  2.604180 -0.011123  0.991126   
LINC00115       0.389827       -0.221982  0.420892 -0.527408  0.597910   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437       -0.262830  0.920079 -0.285661  0.775138   
PCNT            0.676612       -0.112715  0.333587 -0.337888  0.735447   
DIP2A           1.532521       -0.289120  0.273593 -1.056751  0.290625   
S100B           0.638731       -0.509241  0.795415 -0.640221  0.522029   
PRMT2          24.013222        0.241892  0.132709  1.822718  0.068346   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115           NaN  
...                 ...  
C21orf58            NaN  
PCNT           0.841615  
DIP2A          0.487456  
S100B          0.694476  
PRMT2          0.182655  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.60 seconds.
```

```
pds2.plot_paired(
    adata_pb,
    results_df=res_df,
    n_top_vars=4,
    groupby="label",
    pairedby="cell_type"
)
```

``` myst-jp-stream-output
• Performing pseudobulk for paired samples
```

![\<Figure size 2000x500 with 4 Axes\>](https://www.sc-best-practices.org/build/c780c899b288809d4582ebdb2a5d7487.png)

We can see that the top four differentially expressed genes show their strongest expression changes not only in CD14+ monocytes but also in CD4 T cells.

Now we could ask: Is the gene expression difference between `ctrl` and `stim` different between CD14+ Monocytes and CD4 T cells? In other words, could the gene expression changes depend on the cell type?

To do so, we create a more complex [design matrix](#design-syntax) and then use contrasts to specify the conditions of interest.

```
pds2 = pt.tl.PyDESeq2(adata=adata_pb, design="~ cell_type * label")
```

```
pds2.fit()
```

Output

``` myst-jp-stream-output
Fitting size factors...
... done in 0.02 seconds.
```

``` myst-jp-stream-output
Using None as control genes, passed at DeseqDataSet initialization
```

``` myst-jp-stream-output
Fitting dispersions...
```

``` myst-jp-stream-output
... done in 0.69 seconds.

Fitting dispersion trend curve...
... done in 0.13 seconds.

Fitting MAP dispersions...
```

``` myst-jp-stream-output
... done in 0.70 seconds.

Fitting LFCs...
```

``` myst-jp-stream-output
... done in 0.84 seconds.

Calculating cook's distance...
... done in 0.04 seconds.

Replacing 3 outlier genes.

Fitting dispersions...
... done in 0.01 seconds.

Fitting MAP dispersions...
... done in 0.01 seconds.

Fitting LFCs...
... done in 0.01 seconds.
```

```
interaction_contrast = (
    pds2.cond(cell_type="CD14+ Monocytes", label="stim") -
    pds2.cond(cell_type="CD14+ Monocytes", label="ctrl")
) - (
    pds2.cond(cell_type="CD4 T cells", label="stim") -
    pds2.cond(cell_type="CD4 T cells", label="ctrl")
)

res_df = pds2.test_contrasts(interaction_contrast)
```

Output

``` myst-jp-stream-output
Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0.  0.  0.  0.  0.  0.  0.  0.  1. -1.  0.  0.  0.  0.]
                baseMean  log2FoldChange      lfcSE      stat    pvalue  \
index                                                                     
AL627309.1      0.010607        1.740385  10.956334  0.158847  0.873789   
RP11-206L10.2   0.030188       -0.208432  10.939235 -0.019054  0.984798   
RP11-206L10.9   0.047391        0.917190  10.951037  0.083754  0.933252   
FAM87B          0.053617        0.882214  10.986500  0.080300  0.935999   
LINC00115       0.389827        0.455590   1.374591  0.331437  0.740315   
...                  ...             ...        ...       ...       ...   
C21orf58        0.121437        0.744934   4.380657  0.170051  0.864970   
PCNT            0.676612       -0.612979   1.088831 -0.562970  0.573455   
DIP2A           1.532521       -0.203085   0.684868 -0.296531  0.766825   
S100B           0.638731        0.746335   2.760212  0.270390  0.786860   
PRMT2          24.013222        0.705997   0.293171  2.408144  0.016034   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115           NaN  
...                 ...  
C21orf58            NaN  
PCNT                NaN  
DIP2A          0.898542  
S100B               NaN  
PRMT2          0.079249  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.99 seconds.
```

```
pds2.plot_volcano(res_df, log2fc_threshold=0)
```

``` myst-jp-stream-output
NaNs encountered, dropping rows with NaNs
```

![\<Figure size 500x500 with 1 Axes\>](https://www.sc-best-practices.org/build/930ec96e2583e3a1259842dc2d96447a.png)

As we can see, there are some genes that stand out in their differences in gene expression changes. For example, the change in expression of *RABGAP1L* is higher in CD14+ monocytes compared to CD4 T cells, while *ENO1* shows a lower change.

We can also plot the fold changes of the top differentially expressed genes. We only include genes that pass an adjusted p-value threshold, for example 0.01.

```
pds2.plot_fold_change(res_df, n_top_vars=15, padj_threshold=0.01)
```

![\<Figure size 1000x500 with 1 Axes\>](https://www.sc-best-practices.org/build/c749ded0b331d8e46c3cdd1e1f9753d2.png)

Finally, we can also plot multiple comparisons. In this case, we are comparing the gene expression of CD14+ monocytes to all other cell types. Comparing cell types with each other should roughly reflect the marker genes used during annotation. This therefore mainly shows what is possible and should ideally be replaced by your groups of interest (e.g., sex, responder vs. non-responder status or age groups).

```
res_df = pds2.compare_groups(adata_pb,
    column="cell_type",
    baseline="CD14+ Monocytes",
    groups_to_compare=list(set(adata_pb.obs["cell_type"].unique()) - {"CD14+ Monocytes"})
)
```

Output

``` myst-jp-stream-output
Fitting size factors...
... done in 0.02 seconds.
```

``` myst-jp-stream-output
Using None as control genes, passed at DeseqDataSet initialization
```

``` myst-jp-stream-output
Fitting dispersions...
```

``` myst-jp-stream-output
... done in 0.78 seconds.

Fitting dispersion trend curve...
```

``` myst-jp-stream-output
... done in 0.22 seconds.

Fitting MAP dispersions...
```

``` myst-jp-stream-output
... done in 0.73 seconds.

Fitting LFCs...
```

``` myst-jp-stream-output
... done in 0.90 seconds.

Calculating cook's distance...
... done in 0.06 seconds.

Replacing 6 outlier genes.

Fitting dispersions...
... done in 0.01 seconds.

Fitting MAP dispersions...
... done in 0.01 seconds.

Fitting LFCs...
... done in 0.01 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
... done in 0.66 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  0.  0.  0.  1.  0.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        2.151508  5.502361  0.391015  0.695786   
RP11-206L10.2   0.030188        1.959356  5.404192  0.362562  0.716932   
RP11-206L10.9   0.047391        1.959338  4.457357  0.439574  0.660246   
FAM87B          0.053617        2.295035  5.477388  0.419002  0.675215   
LINC00115       0.389827        1.067276  0.762873  1.399021  0.161807   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437        1.637420  1.891510  0.865668  0.386672   
PCNT            0.676612        2.224299  0.612129  3.633712  0.000279   
DIP2A           1.532521       -0.492112  0.514273 -0.956909  0.338613   
S100B           0.638731        1.730423  1.456065  1.188425  0.234666   
PRMT2          24.013222        0.148905  0.172718  0.862124  0.388619   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115      0.343605  
...                 ...  
C21orf58            NaN  
PCNT           0.002747  
DIP2A          0.540874  
S100B          0.432244  
PRMT2          0.590726  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 1.08 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  0.  0.  0.  0.  0.]
                baseMean  log2FoldChange     lfcSE      stat        pvalue  \
index                                                                        
AL627309.1      0.010607        1.472575  5.504369  0.267528  7.890624e-01   
RP11-206L10.2   0.030188        1.492243  5.395246  0.276585  7.820989e-01   
RP11-206L10.9   0.047391        1.491759  4.446565  0.335486  7.372588e-01   
FAM87B          0.053617        1.492273  5.484781  0.272075  7.855642e-01   
LINC00115       0.389827       -0.002381  0.804748 -0.002959  9.976391e-01   
...                  ...             ...       ...       ...           ...   
C21orf58        0.121437        1.376524  1.846629  0.745426  4.560144e-01   
PCNT            0.676612        0.990605  0.660382  1.500049  1.336016e-01   
DIP2A           1.532521       -0.665648  0.460728 -1.444776  1.485209e-01   
S100B           0.638731        1.090879  1.448833  0.752936  4.514882e-01   
PRMT2          24.013222       -1.228458  0.183578 -6.691736  2.205381e-11   

                       padj  
index                        
AL627309.1              NaN  
RP11-206L10.2           NaN  
RP11-206L10.9           NaN  
FAM87B                  NaN  
LINC00115      9.982341e-01  
...                     ...  
C21orf58                NaN  
PCNT           1.998324e-01  
DIP2A          2.184196e-01  
S100B          5.456799e-01  
PRMT2          1.417504e-10  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.70 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  0.  0.  0.  0.  1.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        2.474859  5.503200  0.449713  0.652918   
RP11-206L10.2   0.030188        2.282717  5.405035  0.422332  0.672783   
RP11-206L10.9   0.047391        2.677700  4.435609  0.603683  0.546055   
FAM87B          0.053617        2.282707  5.494428  0.415459  0.677806   
LINC00115       0.389827        1.199779  0.787914  1.522728  0.127827   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437        2.515586  1.834749  1.371079  0.170350   
PCNT            0.676612        2.175946  0.650830  3.343338  0.000828   
DIP2A           1.532521        1.044982  0.413968  2.524309  0.011593   
S100B           0.638731        3.882727  1.306516  2.971817  0.002960   
PRMT2          24.013222        0.373728  0.174178  2.145670  0.031899   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115      0.190854  
...                 ...  
C21orf58            NaN  
PCNT           0.002278  
DIP2A          0.024493  
S100B          0.007280  
PRMT2          0.058871  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.67 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  0.  0.  1.  0.  0.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        2.368673  5.495653  0.431009  0.666462   
RP11-206L10.2   0.030188        2.356867  5.388792  0.437365  0.661847   
RP11-206L10.9   0.047391        2.176679  4.449785  0.489165  0.624725   
FAM87B          0.053617        2.176522  5.486869  0.396678  0.691605   
LINC00115       0.389827        0.574409  0.876367  0.655443  0.512182   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437        2.037958  1.867642  1.091193  0.275188   
PCNT            0.676612        1.752893  0.702171  2.496389  0.012546   
DIP2A           1.532521       -0.969068  0.628551 -1.541749  0.123135   
S100B           0.638731        1.797298  1.482844  1.212061  0.225489   
PRMT2          24.013222       -0.333649  0.184530 -1.808109  0.070590   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115      0.660578  
...                 ...  
C21orf58            NaN  
PCNT           0.046502  
DIP2A          0.255090  
S100B          0.385608  
PRMT2          0.172516  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.69 seconds.

Running Wald tests...
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  1.  0.  0.  0.  0.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        0.161952  5.470482  0.029605  0.976382   
RP11-206L10.2   0.030188       -0.246900  5.379558 -0.045896  0.963393   
RP11-206L10.9   0.047391       -0.389012  4.435030 -0.087714  0.930104   
FAM87B          0.053617       -0.768141  5.492885 -0.139843  0.888784   
LINC00115       0.389827        0.908129  0.612080  1.483677  0.137895   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437        1.199311  1.736373  0.690699  0.489755   
PCNT            0.676612        1.931772  0.502355  3.845436  0.000120   
DIP2A           1.532521        0.735309  0.325070  2.262000  0.023697   
S100B           0.638731        4.501082  1.235556  3.642960  0.000270   
PRMT2          24.013222        0.239545  0.153832  1.557183  0.119427   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115      0.181537  
...                 ...  
C21orf58            NaN  
PCNT           0.000265  
DIP2A          0.036761  
S100B          0.000567  
PRMT2          0.159520  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
Log2 fold change & Wald test p-value, contrast vector: [ 0. -1.  0.  1.  0.  0.  0.]
                baseMean  log2FoldChange     lfcSE      stat    pvalue  \
index                                                                    
AL627309.1      0.010607        3.396434  5.696649  0.596216  0.551031   
RP11-206L10.2   0.030188        3.074764  5.603562  0.548716  0.583200   
RP11-206L10.9   0.047391        3.140186  4.619123  0.679823  0.496617   
FAM87B          0.053617        3.074880  5.696030  0.539829  0.589315   
LINC00115       0.389827        1.314156  0.839140  1.566074  0.117331   
...                  ...             ...       ...       ...       ...   
C21orf58        0.121437        2.718598  1.954655  1.390833  0.164276   
PCNT            0.676612        2.018692  0.690447  2.923748  0.003458   
DIP2A           1.532521        1.157830  0.443741  2.609246  0.009074   
S100B           0.638731        3.976857  1.383712  2.874051  0.004052   
PRMT2          24.013222       -0.180820  0.202838 -0.891454  0.372686   

                   padj  
index                    
AL627309.1          NaN  
RP11-206L10.2       NaN  
RP11-206L10.9       NaN  
FAM87B              NaN  
LINC00115      0.176694  
...                 ...  
C21orf58            NaN  
PCNT           0.008882  
DIP2A          0.020524  
S100B          0.010164  
PRMT2          0.455311  

[15701 rows x 6 columns]
```

``` myst-jp-stream-output
... done in 0.67 seconds.
```

```
pds2.plot_multicomparison_fc(res_df, n_top_vars=5, figsize=(12, 1.5))
```

![\<Figure size 1200x150 with 2 Axes\>](https://www.sc-best-practices.org/build/50c320423eded246c70548a91d67a5a7.png)

The plot shows genes that are differentially expressed in all other cell types compared to CD14+ monocytes. For example, *CLL2* and *CCL7* are significantly less expressed in all other cell types compared to CD14+ monocytes.

## Questions[¶](#questions "Link to this Section")

### Flipcards[¶](#flipcards "Link to this Section")

Loading...

### Multiple choice questions[¶](#multiple-choice-questions "Link to this Section")

Loading...

## Contributors[¶](#contributors "Link to this Section")

We gratefully acknowledge the contributions of:

### Authors[¶](#authors "Link to this Section")

- Lukas Heumos

- Anastasia Litinetskaya

- Soroor Hediyeh-Zadeh

- Luis Heinzlmeier

### Reviewers[¶](#reviewers "Link to this Section")

References[¶](#references "Link to References")

1.  Robinson, M. D., McCarthy, D. J., & Smyth, G. K. (2010). edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. *Bioinformatics (Oxford, England)*, *26*(1), 139–140. [10.1093/bioinformatics/btp616](https://doi.org/10.1093/bioinformatics/btp616)
2.  Love, M. I., Huber, W., & Anders, S. (2014). Moderated estimation of fold change and dispersion for term\`RNA\`-seq data with DESeq2. *Genome Biology*, *15*(12), 550. [10.1186/s13059-014-0550-8](https://doi.org/10.1186/s13059-014-0550-8)
3.  Finak, G., McDavid, A., Yajima, M., Deng, J., Gersuk, V., Shalek, A. K., Slichter, C. K., Miller, H. W., McElrath, M. J., Prlic, M., Linsley, P. S., & Gottardo, R. (2015). MAST: a flexible statistical framework for assessing transcriptional changes and characterizing heterogeneity in single-cell term\`RNA\` sequencing data. *Genome Biology*, *16*(1), 278. [10.1186/s13059-015-0844-5](https://doi.org/10.1186/s13059-015-0844-5)
4.  Brooks, M. E., Kristensen, K., van Benthem, K. J., Magnusson, A., Berg, C. W., Nielsen, A., Skaug, H. J., Mächler, M., & Bolker, B. M. (2017). glmmTMB Balances Speed and Flexibility Among Packages for Zero-inflated Generalized Linear Mixed Modeling. *The R Journal*, *9*(2), 378–400. [10.32614/RJ-2017-066](https://doi.org/10.32614/RJ-2017-066)
5.  Wang, T., Li, B., Nelson, C. E., & Nabavi, S. (2019). Comparative analysis of differential gene expression analysis tools for single-cell term\`RNA\` sequencing data. *BMC Bioinformatics*, *20*(1), 40. [10.1186/s12859-019-2599-6](https://doi.org/10.1186/s12859-019-2599-6)
6.  Das, S., Rai, A., Merchant, M. L., Cave, M. C., & Rai, S. N. (2021). A comprehensive survey of statistical approaches for differential Expression analysis in single-cell term\`RNA\` sequencing studies. *Genes (Basel)*, *12*(12), 1947.
7.  Hicks, S. C., Townes, F. W., Teng, M., & Irizarry, R. A. (2017). Missing data and technical variability in single-cell term\`RNA\`-sequencing experiments. *Biostatistics*, *19*(4), 562–578. [10.1093/biostatistics/kxx053](https://doi.org/10.1093/biostatistics/kxx053)
8.  Vallejos, C. A., Risso, D., Scialdone, A., Dudoit, S., & Marioni, J. C. (2017). Normalizing single-cell term\`RNA\` sequencing data: challenges and opportunities. *Nature Methods*, *14*(6), 565–571. [10.1038/nmeth.4292](https://doi.org/10.1038/nmeth.4292)
9.  Luecken, M. D., & Theis, F. J. (2019). Current best practices in single-cell term\`RNA\`-seq analysis: a tutorial. *Molecular Systems Biology*, *15*(6), e8746. <https://doi.org/10.15252/msb.20188746>
10. Soneson, C., & Robinson, M. D. (2018). Bias, robustness and scalability in single-cell differential expression analysis. *Nature Methods*, *15*(4), 255–261. [10.1038/nmeth.4612](https://doi.org/10.1038/nmeth.4612)
11. Jaakkola, M. K., Seyeterm\`DNA\`srollah, F., Mehmood, A., & Elo, L. L. (2016). Comparison of methods to detect differentially expressed genes between single-cell populations. *Briefings in Bioinformatics*, *18*(5), 735–743. [10.1093/bib/bbw057](https://doi.org/10.1093/bib/bbw057)
12. Squair, J. W., Gautier, M., Kathe, C., Anderson, M. A., James, N. D., Hutson, T. H., Hudelle, R., Qaiser, T., Matson, K. J. E., Barraud, Q., Levine, A. J., La Manno, G., Skinnider, M. A., & Courtine, G. (2021). Confronting false discoveries in single-cell differential expression. *Nature Communications*, *12*(1), 5692. [10.1038/s41467-021-25960-2](https://doi.org/10.1038/s41467-021-25960-2)
13. Zimmerman, K. D., Espeland, M. A., & Langefeld, C. D. (2021). A practical solution to pseudoreplication bias in single-cell studies. *Nature Communications*, *12*(1), 738. [10.1038/s41467-021-21038-1](https://doi.org/10.1038/s41467-021-21038-1)
14. Junttila, S., Smolander, J., & Elo, L. L. (2022). Benchmarking methods for detecting differential states between conditions from multi-subject single-cell term\`RNA\`-seq data. *bioRxiv*. [10.1101/2022.02.16.480662](https://doi.org/10.1101/2022.02.16.480662)
15. Ritchie, M. E., Phipson, B., Wu, D., Hu, Y., Law, C. W., Shi, W., & Smyth, G. K. (2015). limma powers differential expression analyses for term\`RNA\`-sequencing and microarray studies. *Nucleic Acids Research*, *43*(7), e47–e47. [10.1093/nar/gkv007](https://doi.org/10.1093/nar/gkv007)
16. 

[Inferring trajectoriesLineage tracing](https://www.sc-best-practices.org/trajectories/lineage-tracing)[Dealing with conditionsCompositional analysis](https://www.sc-best-practices.org/conditions/compositional)
