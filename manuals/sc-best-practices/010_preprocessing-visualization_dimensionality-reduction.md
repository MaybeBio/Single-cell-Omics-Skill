# Dimensionality Reduction

> Source: https://www.sc-best-practices.org/preprocessing-visualization/dimensionality-reduction

🧠 Key takeaways

PCA is a linear dimensionality reduction technique that creates uncorrelated principal components ranked by variance, making it interpretable and efficient but less suitable for visualizing highly non-linear scRNA-seq data.

UMAP is a non-linear method that constructs and optimizes graph representations to preserve the local data structure, making it highly effective for visualization and clustering of single-cell data.

Cluster sizes and distances between clusters in t-SNE and UMAP plots carry little meaning, and their arrangement changes with the initialization.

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

scRNA-seq is a high-throughput [sequencing](https://www.sc-best-practices.org/glossary#term-sequencing) technology that produces datasets with high dimensions in the number of cells and genes. Therefore, scRNA-seq data suffers from the ‘curse of dimensionality’.

Curse of dimensionality

The Curse of dimensionality was first brought up by R. Bellman [Bellman *et al.*, 1957](https://books.google.de/books?id=rZW4ugAACAAJ) and describes that, in theory, [high-dimensional data](https://www.sc-best-practices.org/glossary#term-high-dimensional-data) contains more information, but in practice this is not the case. Higher-dimensional data often contains more noise and redundancy, and therefore, adding more information does not provide benefits for downstream analysis steps.

Not all genes are informative and therefore not all genes are essential for tasks such as clustering. We already aimed to reduce the dimensionality of the data with feature selection. As a next step, we will further reduce the dimensions of single-cell RNA-seq data with dimensionality reduction algorithms. These algorithms are an important step during preprocessing to reduce the data complexity and for visualization.

![Dimensionality reduction](https://www.sc-best-practices.org/build/dimensionality_reduc-4d4d298968d5a7202a6bbad2d33811b6.jpeg)

[Figure 1:](#dimensionality-reduction "Link to this figure")Dimensionality reduction embeds the high-dimensional data into a lower-dimensional space. The low-dimensional representation still captures the underlying structure of the data while having as few dimensions as possible. Here we visualize a three-dimensional object projected into two dimensions.

Xing et al. compared in an independent comparison the stability, accuracy, and computing cost of 10 different dimensionality reduction methods [Xiang *et al.*, 2021](https://doi.org/10.3389/fgene.2021.646936). They propose to use [t-distributed stochastic neighbor embedding (t-SNE)](https://www.sc-best-practices.org/glossary#term-t-distributed-stochastic-neighbor-embedding-t-sne) as it yielded the best overall performance. [Uniform manifold approximation and projection (UMAP)](https://www.sc-best-practices.org/glossary#term-uniform-manifold-approximation-and-projection-umap) showed the highest stability and separated the original cell populations best. An additional dimensionality reduction worth mentioning in this context is principal component analysis (PCA), which is still widely used.

Generally, t-SNE and UMAP are very robust and mostly equivalent if specific choices for the initialization are selected [Kobak & Linderman, 2021](https://doi.org/10.1038/s41587-020-00809-z).

All aforementioned methods are implemented in scanpy.

Now we start with importing all required Python packages and load the dataset after [quality control](https://www.sc-best-practices.org/preprocessing-visualization/quality-control), [normalization](https://www.sc-best-practices.org/preprocessing-visualization/normalization), and [feature selection](https://www.sc-best-practices.org/preprocessing-visualization/feature-selection).

Running this on a GPU

PCA, t-SNE, UMAP, and the neighbor graph are among the steps that benefit most from GPU acceleration. On large datasets, [rapids-singlecell](https://www.sc-best-practices.org/introduction/rapids-singlecell) drops their runtime by 1–2 orders of magnitude with a near-identical API.

```
import anndata as ad
import lamindb as ln
import matplotlib.pyplot as plt
import pandas as pd
import scanpy as sc

# Suppress verbose logging from Scanpy
sc.settings.verbosity = 0

# Set figure parameters for clean, minimal plots
sc.set_figure_params(dpi=80, facecolor="white", frameon=False)

ln.connect("theislab/sc-best-practices")

ln.track("liGMVGre4G5H")
```

Output

``` myst-jp-stream-output
→ connected lamindb: theislab/sc-best-practices
```

``` myst-jp-stream-output
→ loaded Transform('liGMVGre4G5H0008', key='dimensionality_reduction.ipynb'), started new Run('jAZqcc9RSdWRu2Jq') at 2026-09-29 11:59:14 UTC
```

``` myst-jp-stream-output
→ notebook imports: anndata==0.13.2 lamindb-core==2.10.0 matplotlib==3.11.2 pandas==3.0.6 scanpy==1.12.4
```

``` myst-jp-stream-output
• tip: to identify the notebook across renames, pass the uid: ln.track("liGMVGre4G5H")
```

```
af = ln.Artifact.connect("theislab/sc-best-practices").get(
    key="preprocessing_visualization/s4d8_feature_selection.h5ad", is_latest=True
)
adata = af.load()
```

We will use a normalized representation of the dataset for dimensionality reduction and visualization, specifically the shifted logarithm.

Why should you use normalized data for dimensionality reduction?

First, gene expression data is typically heavily right-skewed with many zeros and a few highly expressed genes. Log transformation helps normalize this distribution, making it more symmetric and reducing the impact of extreme values. This prevents highly expressed genes from dominating any distance calculations.

Second, biological signals in expression data often follow multiplicative rather than additive patterns. Log transformation converts multiplicative relationships to additive ones, which most dimensionality reduction algorithms (PCA, t-SNE, UMAP) are designed to detect.

Third, variance in raw expression data typically scales with mean expression levels. Log transformation stabilizes this variance, preventing highly expressed genes from dominating the analysis. For zero values (dropout events common in single-cell data), a pseudocount is typically added before log transformation (log1p) to avoid mathematical errors.

```
adata.X = adata.layers["scran_normalization"]
```

We start with:

## PCA[¶](#preprocessing-visualization-dimensionality-reduction-key-takeaway-1 "Link to this Section")

In our dataset, each cell is a vector of a `n_var`-dimensional vector space spanned by some orthonormal basis. As scRNA-seq suffers from the ‘curse of dimensionality’, we know that not all features are important to understand the underlying dynamics of the dataset and that there is an inherent redundancyGrün *et al.*, 2014. PCA creates a new set of uncorrelated variables, so-called principal components (PCs), via an orthogonal transformation of the original dataset. The PCs are linear combinations of features in the original dataset and are ranked in decreasing order of variance to define the transformation. In the ranking, the first PC typically captures the greatest amount of variance. PCs with the lowest variance are discarded to effectively reduce the dimensionality of the data without losing information.

PCA offers the advantage that it is highly interpretable and computationally efficient. However, as scRNA-seq datasets are rather sparse due to dropout events and therefore highly non-linear, visualization with the linear dimensionality reduction technique PCA is not very appropriate. PCA is typically used to select the top 10-50 PCs, which are used for downstream analysis tasks.

Should you scale genes before PCA?

Many tutorials z-score every gene to zero mean and unit variance before running PCA, and we deliberately do not. Scaling weights all genes equally in the components that follow, so a lowly expressed gene can contribute as much variance as a strongly expressed one. Refraining from it keeps the magnitude of expression as a proxy for how informative a gene is.

There is no consensus on which of the two is correct. The choice comes down to whether all genes should count equally for downstream analysis, or whether the magnitude of expression is itself informative, and we opt for the latter to retain as much biological signal as possible. Selecting highly deviant genes beforehand already restricts the components to genes that vary meaningfully across cells.

This is separate from centering. `sc.pp.pca` centers the data internally, so PCA is well defined without a preceding scaling step.

```
# setting highly variable as highly deviant to use scanpy 'use_highly_variable' argument in sc.pp.pca
adata.var["highly_variable"] = adata.var["highly_deviant"]
sc.pp.pca(adata, svd_solver="arpack", mask_var="highly_variable")
```

```
sc.pl.pca(adata, color="total_counts")
```

![\<Figure size 320x320 with 2 Axes\>](https://www.sc-best-practices.org/build/d41b2ff29667a61dceea0170639558c4.png)

How to understand a PCA scatter plot

PCA looks for the directions in the data where the values of the cells (or samples) differ the most.

1.  Axes: PC1 and PC2 are the first and second principal components(directions). PC1 is the direction where the data is most spread out, and PC2 is the next most variable direction, perpendicular to PC1.

2.  Points: Each point is a single cell. The color of each point represents the total number of transcripts ([UMIs](https://www.sc-best-practices.org/glossary#term-unique-molecular-identifier-umi)) detected in that cell.

By projecting the data onto PC1 and PC2, we capture most of the meaningful variation in fewer dimensions.

Although we do not aim to interpret biological meaning directly from this PCA plot at this stage, we can observe cellular heterogeneity: cells with similar expression profiles tend to cluster together, which may reflect different cell types or states.

## t-SNE[¶](#t-sne "Link to this Section")

t-SNE is a graph based, non-linear dimensionality reduction technique which projects the high dimensional data onto 2D or 3D components. The method defines a Gaussian probability distribution based on the high-dimensional Euclidean distances between data points. Subsequently, a Student t-distribution is used to recreate the probability distribution in a low dimensional space where the embeddings are optimized using gradient descent.

```
sc.tl.tsne(adata, use_rep="X_pca")
```

```
sc.pl.tsne(adata, color="total_counts")
```

![\<Figure size 320x320 with 2 Axes\>](https://www.sc-best-practices.org/build/b208c3ef31a386ce826849268e0a7123.png)

How to understand t-SNE plot

1.  Axes have no meaning!

2.  Points: Each point represents a single cell. Color represents the total number of transcripts ([UMIs](https://www.sc-best-practices.org/glossary#term-unique-molecular-identifier-umi)) detected in that cell.

This plot helps reveal cellular subpopulations: tight clusters may correspond to distinct cell types or states. Unlike PCA, which preserves global variance, t-SNE emphasizes local structure. For this reason, it is best practice to initialize t-SNE from PCA to reduce noise and improve stability of the embedding.

## UMAP[¶](#preprocessing-visualization-dimensionality-reduction-key-takeaway-2 "Link to this Section")

UMAP is a graph-based, non-linear dimensionality reduction technique and is principally similar to t-SNE. It constructs a high-dimensional graph representation of the dataset and optimizes the low-dimensional graph representation to be as structurally similar as possible to the original graph.

We first calculate PCA and subsequently create a neighborhood graph based on our data.

```
sc.pp.neighbors(adata)
sc.tl.umap(adata)
```

```
sc.pl.umap(adata, color="total_counts")
```

![\<Figure size 320x320 with 2 Axes\>](https://www.sc-best-practices.org/build/e8bec32eca4ff6c908f150e036d1c588.png)

How to understand a UMAP plot

1.  Axes have no meaning!

2.  Points: Each point represents a single cell.  
    Color indicates the total number of transcripts ([UMIs](https://www.sc-best-practices.org/glossary#term-unique-molecular-identifier-umi)) detected in that cell.

Like t-SNE, UMAP emphasizes local structure, and the arrangement of its clusters depends on the initialization, as we will see below. It constructs a neighborhood graph based on PCA-reduced data, then optimizes a low-dimensional layout that reflects relationships in the original high-dimensional space. UMAP is widely used for visualizing cell clusters and trajectories in single-cell data.

Interpreting t-SNE and UMAP

t-SNE and UMAP preserve which cells are neighbors, not the distances between cells that are far apart, so cluster sizes and distances between clusters carry little meaning [Kobak & Berens, 2019](https://doi.org/10.1038/s41467-019-13056-x)[Chari & Pachter, 2023](https://doi.org/10.1371/journal.pcbi.1011288). Where clusters end up relative to each other also depends on the initialization, and with the informative initializations scanpy uses, a spectral embedding for UMAP and PCA for t-SNE, the two methods arrange the data similarly, although UMAP keeps fewer exact neighbors because of its stronger attraction between neighbors [Kobak & Linderman, 2021](https://doi.org/10.1038/s41587-020-00809-z)Böhm *et al.*, 2022. To see the effect of the initialization, we also compute UMAP from a random starting point.

```
sc.tl.umap(adata, init_pos="random", key_added="X_umap_random")
```

We color both embeddings by the coarse Leiden clusters that we computed for SoupX during [quality control](https://www.sc-best-practices.org/preprocessing-visualization/quality-control).

```
initializations = {
    "X_umap": "UMAP, spectral initialization",
    "X_umap_random": "UMAP, random initialization",
}

fig, axes = plt.subplots(1, 2, figsize=(10, 5))
for ax, (basis, title) in zip(axes, initializations.items(), strict=True):
    sc.pl.embedding(
        adata,
        basis=basis,
        color="soupx_groups",
        title=title,
        legend_loc="on data",
        ax=ax,
        show=False,
    )
plt.show()
```

![\<Figure size 800x400 with 2 Axes\>](https://www.sc-best-practices.org/build/f03aa2e1773fffdb79added6a3f1ee2b.png)

Which clusters end up next to each other changes with the initialization, so neighboring clusters in an embedding are no evidence that the populations are related. To quantify how much of the local structure survives, we compute the neighborhood graph of every embedding and the fraction of the neighbors of every cell in the 50 principal components that it keeps, using the first two principal components as a linear reference.

```
embeddings = ad.AnnData(
    obsm={
        key: adata.obsm[key] for key in ["X_pca", "X_tsne", "X_umap", "X_umap_random"]
    }
)
reference = adata.obsp["distances"] > 0

preservation = {}
for title, kwargs in {
    "PCA, first two components": {"use_rep": "X_pca", "n_pcs": 2},
    "t-SNE, PCA initialization": {"use_rep": "X_tsne"},
    "UMAP, spectral initialization": {"use_rep": "X_umap"},
    "UMAP, random initialization": {"use_rep": "X_umap_random"},
}.items():
    sc.pp.neighbors(embeddings, **kwargs)
    neighbors = embeddings.obsp["distances"] > 0
    preservation[title] = neighbors.multiply(reference).sum() / reference.sum()
pd.Series(preservation, name="neighbor preservation").round(2)
```

`PCA, first two components 0.03 t-SNE, PCA initialization 0.25 UMAP, spectral initialization 0.11 UMAP, random initialization 0.11 Name: neighbor preservation, dtype: float64`

No two-dimensional embedding keeps the neighborhoods of the data: t-SNE keeps a quarter of the nearest neighbors of every cell, UMAP a tenth and the first two principal components almost none. The initialization rearranges the clusters of UMAP but not the neighborhoods, so any structure an embedding suggests, such as a cluster splitting off or two populations lying close together, should be checked in the high-dimensional data, for example with clustering and marker genes.

## Inspecting quality control metrics[¶](#inspecting-quality-control-metrics "Link to this Section")

We can now also inspect the quality control metrics we calculated previously in our PCA, TSNE or UMAP plot and potentially identify low-quality cells.

```
sc.pl.umap(
    adata,
    color=["total_counts", "pct_counts_mt", "scDblFinder_score", "scDblFinder_class"],
)
```

![\<Figure size 1545.6x320 with 7 Axes\>](https://www.sc-best-practices.org/build/63c5c7531da5380f30b1b8034dcd164f.png)

Cells with a high doublet score are projected to the same region in the UMAP. We will keep them in the dataset for now but generally this suggests to potentially re-visit the quality control strategy again to ensure that as few doublets as possible are retained.

```
af = ln.Artifact.from_anndata(
    adata,
    key="preprocessing_visualization/s4d8_dimensionality_reduction.h5ad",
    description="anndata after dimensionality reduction",
).save()
af
```

Output

``` myst-jp-stream-output
→ creating new artifact version for key 'preprocessing_visualization/s4d8_dimensionality_reduction.h5ad' in storage 's3://lamin-eu-central-1/VPwcjx3CDAa2'
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  0.0%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  1.1%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  2.1%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  3.2%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  4.3%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad:  7.5%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 10.7%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 11.8%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 18.2%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 22.4%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 26.7%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 33.1%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 35.3%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 37.4%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 43.8%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 48.1%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 50.2%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 53.4%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 54.5%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 56.6%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 58.8%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 65.2%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 71.6%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 75.9%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 80.2%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 86.6%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 91.9%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 94.1%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 96.8%
```

``` myst-jp-stream-output
... uploading 6MXF3Uy8DkG9wy720009.h5ad: 100.0%
```

``` myst-jp-stream-output
• replacing the existing cache path /home/lheumos/.cache/lamindb/lamin-eu-central-1/VPwcjx3CDAa2/preprocessing_visualization/s4d8_dimensionality_reduction.h5ad
```

`Artifact(uid='6MXF3Uy8DkG9wy720009', key='preprocessing_visualization/s4d8_dimensionality_reduction.h5ad', description='anndata after dimensionality reduction', suffix='.h5ad', kind='dataset', otype='AnnData', size=4905563524, hash='Bu6OFjrUQ5PaYkomL8lrz0', n_files=None, n_observations=15998, extra_data=None, branch_id=1, created_on_id=1, space_id=1, storage_id=1, run_id=149, schema_id=None, created_by_id=2, created_at=2026-09-29 12:00:07 UTC, is_locked=False, version_tag=None, is_latest=True)`

## Contributors[¶](#contributors "Link to this Section")

We gratefully acknowledge the contributions of:

### Authors[¶](#authors "Link to this Section")

- Anna Schaar

- Seo H. Kim

### Reviewers[¶](#reviewers "Link to this Section")

- Lukas Heumos

References[¶](#references "Link to References")

1.  Bellman, R., Bellman, R. E., & Corporation, R. (1957). *Dynamic Programming*. Princeton University Press. <https://books.google.de/books?id=rZW4ugAACAAJ>
2.  Xiang, R., Wang, W., Yang, L., Wang, S., Xu, C., & Chen, X. (2021). A Comparison for Dimensionality Reduction Methods of Single-Cell term\`RNA\`-seq Data. *Frontiers in Genetics*, *12*. [10.3389/fgene.2021.646936](https://doi.org/10.3389/fgene.2021.646936)
3.  Kobak, D., & Linderman, G. C. (2021). Initialization is critical for preserving global data structure in both t-SNE and UMAP. *Nature Biotechnology*, *39*(2), 156–157. [10.1038/s41587-020-00809-z](https://doi.org/10.1038/s41587-020-00809-z)
4.  Grün, D., Kester, L., & Van Oudenaarden, A. (2014). Validation of noise models for single-cell transcriptomics. *Nature Methods*, *11*(6), 637–640.
5.  Kobak, D., & Berens, P. (2019). The art of using t-SNE for single-cell transcriptomics. *Nature Communications*, *10*(1), 5416. [10.1038/s41467-019-13056-x](https://doi.org/10.1038/s41467-019-13056-x)
6.  Chari, T., & Pachter, L. (2023). The specious art of single-cell genomics. *PLOS Computational Biology*, *19*(8), e1011288. [10.1371/journal.pcbi.1011288](https://doi.org/10.1371/journal.pcbi.1011288)
7.  Böhm, J. N., Berens, P., & Kobak, D. (2022). Attraction-Repulsion Spectrum in Neighbor Embeddings. *Journal of Machine Learning Research*, *23*(95), 1–32.

[Preprocessing and visualizationFeature selection](https://www.sc-best-practices.org/preprocessing-visualization/feature-selection)[Identifying cellular structureClustering](https://www.sc-best-practices.org/cellular-structure/clustering)
