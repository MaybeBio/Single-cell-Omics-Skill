# Spatial deconvolution

> Source: https://www.sc-best-practices.org/spatial/deconvolution

🧠 Key takeaways

Reference based deconvolution methods can be used for increasing the resolution of spot-based spatial transcriptomics data.

Cell2location outperformed other approaches for cell type deconvolution, but requires more computational resources.

Alternative models are SpatialDWLS and RCTD which perform best in terms of the overall accuracy score.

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

## Motivation[¶](#spatial-deconvolution-key-takeaway-1 "Link to this Section")

Spot-based spatial transcriptomics data extends the classical readout from dissociated single-cell RNA sequencing with spatial locations. While still being sequencing based, and therefore unbiased in gene space, available methods do not have single-cell resolution. Visium, the commercial version of the original Spatial Transcriptomics protocol, for example, has circular capture areas with a diameter of 55um. Dependent on the tissue and spatial location multiple cells map onto a single capture area. In addition, a single cell might only be partly contained within the capture area, leading to further differences from the expression profiles we are used to when dealing with classical scRNA-seq data.

Since the biological entity of interest are single cells, we would like to demix the observed spatial expression profiles back to signals from individual cells. This process is referred to as deconvolution. Deconvolution comes in multiple flavours. The simplest form of deconvolution is to assign proportions of cell types to each spatial location. A more complex approach is to also identify within cell-type variation. Since spatial data by itself does not provide a clear notion of cell type, deconvolution methods usually rely on a single-cell reference.

While the alignment of reference data with the spatial data can be done in different ways, a very popular approach is to perform a probabilistic mapping where mixture parameters are inferred such that compositions of single-cell expression profiles match the spatial expression.

In this tutorial, we will describe two approaches, Stereoscope [Andersson *et al.*, 2020](https://doi.org/10.1038/s42003-020-01247-y) and Cell2Location [Kleshchevnikov *et al.*, 2022](https://doi.org/10.1038/s41587-021-01139-4), in more detail and provide a practical tutorial for one of them. We further name a few other methods which are worth testing when encountering the problem of deconvolution.

## A more mathematical description of deconvolution[¶](#a-more-mathematical-description-of-deconvolution "Link to this Section")

Spatial deconvolution is a rather complex approach that requires some understanding of the underlying methods. This section aims to explain the mathematical concepts of the task at hand. Readers only interested in how to apply deconvolution in practice can directly jump to the section **Cell2location in practice**.

In spatial transcriptomics, the observed transcriptome can be described as a latent variable model. The observed counts $x_{sg}$xsg​ for gene $g$g and spot $s$s is the sum of the cells’ contributions $x_{sig}$xsig​ that belong to this spot:

$$x_{sg} = \sum\limits_{i = 1}^{C(s)}x_{sig}\quad.$$xsg​=i=1∑C(s)​xsig​.[(1)](#RHzYDcCD4k "Link to this Equation")

If one ignores the variability within cell types, the problem of deconvolution simplifies to the identification of counts of cell types, that is to infer how often a cell type occurs ${\overset{\sim}{\beta}}_{st}$β~​st​ in each spot:

$$x_{sg} = \sum\limits_{i = 1}^{C(s)}c_{t(i)g} = \sum\limits_{t = 1}^{T}\beta_{st}c_{tg}\quad,$$xsg​=i=1∑C(s)​ct(i)g​=t=1∑T​βst​ctg​,[(2)](#vUcQnb2aXC "Link to this Equation")

where $t(i)$t(i) is cell’s $i$i cell type and $c_{tg}$ctg​ the prototype expression profiles. Note that the sum changes from summing over individual cells $i$i to summing over the distinct set of cell types $t \in \{ 1,\ldots,C\}$t∈{1,…,C}. Here, the parameter ${\overset{\sim}{\beta}}_{st}$β~​st​ counts how often a cell type occurs in a spot. Through normalisation of the spot’s library size $l_{s}$ls​, this count vector can be changed to indicate cell type proportions:

$$x_{sg} = l_{s}\sum\limits_{t = 1}^{T}\beta_{st}c_{tg}\quad.$$xsg​=ls​t=1∑T​βst​ctg​.[(3)](#QNcGH4mtHY "Link to this Equation")

This problem of identifying cell type proportions $\beta_{st}$βst​ is not easy to solve. One reason for this is limited number of spots within a dataset, usually 3-5k, while measuring almost all protein encoding genes of the human genome, $> 20\text{k}$\>20k.

Using reference scRNA-seq measurements, is a good way to alleviate this issue. Their single-cell resolution enables to compute the prototype expression profiles $\mathbf{c}_{t}$ct​. Knowing such prototypes reduces the above problem to finding the cell type proportions $\beta_{st}$βst​ within spots. Of course, such a transfer across technologies is only sensible if one can assume that the scRNA-seq profiles are representable for the measured counts in the spatial assay. Ideally, both experiments were conducted on the same tissue slice.

Over the past two years, multiple methods were introduced that tackle the problem of deconvolution in spatial transcriptomics data. Among others, there are Stereoscope [Andersson *et al.*, 2020](https://doi.org/10.1038/s42003-020-01247-y), DestVI [Lopez *et al.*, 2022](https://doi.org/10.1038/s41587-022-01272-8), RCTD [Cable *et al.*, 2022](https://doi.org/10.1038/s41587-021-00830-w), SPOTlight [Elosua-Bayes *et al.*, 2021](https://doi.org/10.1093/nar/gkab043), and Cell2Location [Kleshchevnikov *et al.*, 2022](https://doi.org/10.1038/s41587-021-01139-4) which we will describe in more detail for exemplary purposes.

### Stereoscope[¶](#spatial-deconvolution-key-takeaway-3 "Link to this Section")

Stereoscope [Andersson *et al.*, 2020](https://doi.org/10.1038/s42003-020-01247-y) is a reference deconvolution model, which uses the negative binomial distribution to model both single cell and spatial transcriptomics expression data. It makes the simplifying assumption, that gene expression of cells of one cell type is constant, not just within one spot but globally in the entire dataset:

$$c_{tsg} = c_{ts^{\prime}g}\text{~~},\quad\forall s,s^{\prime} \in \{ 1,...,N_{s}\}\quad.$$ctsg​=cts′g​  ,∀s,s′∈{1,...,Ns​}.[(4)](#eoRr08HGRf "Link to this Equation")

Stereoscope uses the above formulation as the rate parameter of a negative binomial distribution and extends it by two additional parameters. First, in order to model the technology dependent capture efficiencies of different genes, they introduce the capture efficiency parameter $e_{g}$eg​. In addition, they introduce the second parameter of the negative binomial distribution, the success probability $p_{g}$pg​. This parameter is considered to be shared between genes (this ensures that the $NB$NB distribution is closed under summation):

$$x_{sg} \sim NB(l_{s}e_{g}\sum\limits_{t = 1}^{T}\beta_{st}c_{tg},p_{g})\quad.$$xsg​∼NB(ls​eg​t=1∑T​βst​ctg​,pg​).[(5)](#qMmtxcBt2A "Link to this Equation")

The expression profiles $c_{tg}$ctg​ as well as the success probabilities $p_{g}$pg​ are obtained from the cell expressions $y_{ig}$yig​ of a reference dataset:

$$y_{ig} \sim NB(d_{i}c_{tg},p_{g})\quad,$$yig​∼NB(di​ctg​,pg​),[(6)](#abn0R2KixZ "Link to this Equation")

where $d_{c} = \sum_{g = 1}^{G}y_{ig}$dc​=∑g=1G​yig​ is the [count depth](https://www.sc-best-practices.org/glossary#term-sequencing-depth), i.e. the total number of a cell’s transcripts.

As a technical adjustment, a dummy cell type is considered for each spot to model additive shifts between technologies due to differences in the underlying cell types. The final Stereoscope model becomes:

$$x_{sg} \sim NB(l_{s}e_{g}\sum\limits_{t = 1}^{T}\beta_{st}c_{tg} + \kappa_{s}\epsilon_{g},p_{g})\quad$$xsg​∼NB(ls​eg​t=1∑T​βst​ctg​+κs​ϵg​,pg​)[(7)](#MXESJucu0s "Link to this Equation")

### Cell2location[¶](#cell2location "Link to this Section")

Another deconvolution model which uses the negative binomial distribution is Cell2Location [Kleshchevnikov *et al.*, 2022](https://doi.org/10.1038/s41587-021-01139-4). In contrast to Stereoscope, it uses the mean parameterisation of the negative binomial. The cell counts for each cell type are modeled directly via the mean $\mu_{sg}$μsg​ and the dispersion $a_{g}$ag​, which is also shared between genes. Additionally, technical parameters $l_{s}$ls​, $e_{g}$eg​ and $\epsilon_{g}$ϵg​ are used as in Stereoscope to account for multiplicative and additive shift:

$$x_{sg} \sim {NB}(\mu_{sg},a_{g}) = {NB}(l_{s}(e_{g}\sum\limits_{t = 1}^{T}\beta_{st}c_{stg} + \epsilon_{g}),a_{g})$$xsg​∼NB(μsg​,ag​)=NB(ls​(eg​t=1∑T​βst​cstg​+ϵg​),ag​)[(8)](#MNYt18deY1 "Link to this Equation")

Note that Cell2Location also considers batch and technology effects from using data collected over multiple batches. In order to make the comparison between the models shown easier, this will not be considered here.

In order to regularize parameters, Cell2location makes extensive use of priors which are supposed to match their biological meaning closely. All parameters of the spatial and reference model have priors of some form which are constructed in a hierarchical fashion. This means that the parameters of the prior distributions have themselves priors. Details can be found in the supplementary information of the original publication.

A particularly interesting modeling assumption is that the abundance of cell types $\beta_{st}$βst​ itself is modelled as a linear combination of cell type prototypes $\rho_{r}$ρr​ (or tissue prototypes). These are modeled to be distributed on the slide with proportion $\pi_{s}$πs​. This is expressed in a gamma prior with (fixed) prior strength parameter $v$v:

$$\beta_{st} \sim \text{Gamma}\left( (\mu_{sf}v,v) \right) = \text{Gamma}\left( \left( \sum\limits_{r = 1}^{R}\pi_{sf}\rho_{fr}v,v \right) \right)$$βst​∼Gamma((μsf​v,v))=Gamma((r=1∑R​πsf​ρfr​v,v))[(9)](#HpQcplfIrf "Link to this Equation")

As a reference-based model, Cell2location also relies on scRNA-seq measurements for the cell type profiles $\mathbf{c}_{t}$ct​. The single-cell model is quite similar to the one of Stereoscope but is mean-parametrised and further includes the technical parameter ${\hat{\epsilon}}_{g}$ϵ^g​:

$$y_{cg} \sim {NB}(\mu_{cg},{\hat{a}}_{g}) = {NB}(\beta_{tg} + {\hat{\epsilon}}_{g},{\hat{a}}_{g})$$ycg​∼NB(μcg​,a^g​)=NB(βtg​+ϵ^g​,a^g​)[(10)](#ktMu3WTvtV "Link to this Equation")

The posteriors of the hierarchical models shown here are all intractable. Thus variational inference is used in Cell2Location to infer the full posteriors.

## Cell2Location in practice[¶](#spatial-deconvolution-key-takeaway-2 "Link to this Section")

An independent benchmark[Li *et al.*, 2022](https://doi.org/10.1038/s41592-022-01480-9) showed that for simulated datasets cell2location outperformed other approaches for cell type deconvolution, but requires more computational resources. For real datasets, SpatialDWLS and RCTD performed best in terms of the overall accuracy score based on four different accuracy metrics.

The tutorial presented here follows parts of the tutorials available on the [cell2location documentation](https://cell2location.readthedocs.io/en/latest/notebooks/cell2location_tutorial.html#Visualising-cell-abundance-in-spatial-coordinates). Compared to other deconvolution methods cell2location requires more computational resources, especially on large datasets with many cells and cell types. The tutorial presented here was run with GPU access.

The dataset we are using here measures different physiological zones and timepoints of human myocardial infarction and human control myocardium with 10x Visium [Kuppe *et al.*, 2022](https://doi.org/10.1038/s41586-022-05060-x). Kuppe et al. also profiled single-cell gene expression with snRNA-seq which we will use as reference dataset in this tutorial.

![Deconvolution Overview](https://www.sc-best-practices.org/build/deconvolution-b1f84a4794ab974bb17882adf96089f7.jpeg)

[Figure 1:](#deconvolution "Link to this figure")Cell2location requires a single-nucleus or single-cell RNA-seq reference dataset on which one first applies gene selection with permissive thresholds. In a second step, one estimates the cell type signatures in the references dataset. The default model is a negative binomial regression which robustly combines data across technologies and batches. Along with the reference dataset, one requires a spatial dataset of one or multiple batches. The third step is then performing the actual cell type mapping with cell2location which estimates the cell type abundance per spot. The learnt abundance and cell-type specific expression per spot can then be used for downstream analysis tasks.

We are starting with importing respective packages

```
import cell2location as c2l
import matplotlib
import scanpy as sc
import squidpy as sq

sc.settings.verbosity = 3
sc.settings.set_figure_params(dpi=80, facecolor="white")
```

Output

``` myst-jp-stream-output
[rank: 0] Global seed set to 0
```

### Pre-processing of the spatial and single-cell data[¶](#pre-processing-of-the-spatial-and-single-cell-data "Link to this Section")

Let us first inspect the two datasets we will leverage in this tutorial. We start with the spatial dataset for which we selected the four control samples from Kuppe et al.[Kuppe *et al.*, 2022](https://doi.org/10.1038/s41586-022-05060-x).

```
adata_st = sc.read(
    filename="kuppe_visium_human_heart_2022_control.h5ad",
    backup_url="https://figshare.com/ndownloader/files/39347357",
)
adata_st
```

Output

``` myst-jp-stream-output
try downloading from url
https://figshare.com/ndownloader/files/39347357
... this may take a while but only happens once
```

Loading...`AnnData object with n_obs × n_vars = 11725 × 36601 obs: 'in_tissue', 'array_row', 'array_col', 'patient', 'patient_region_id', 'patient_group', 'major_label', 'batch' var: 'gene_ids', 'feature_types', 'genome' uns: 'spatial' obsm: 'spatial'`

We can inspect the dataset and the associated four images with squidpy and it’s `pl.spatial_scatter` function.

```
sq.pl.spatial_scatter(adata_st, library_key="patient_region_id")
```

![\<Figure size 1545.6x320 with 4 Axes\>](https://www.sc-best-practices.org/build/16f1eb61c719d1b127f7d0ed72738750.png)

The function returns one plot for each histological image present in the dataset. Each sample comes from one patient in the control group and looks substantially different when just observing the image representation.

Next, we load the reference dataset. In this case, we leverage the single-nucleus RNA sequencing also published by Kuppe et al. [Kuppe *et al.*, 2022](https://doi.org/10.1038/s41586-022-05060-x) with 41,663 nuclei measured across four control patients.

```
adata_sc = sc.read(
    filename="kuppe_snRNA_human_heart_2022_control.h5ad",
    backup_url="https://figshare.com/ndownloader/files/39347573",
)
adata_sc
```

Output

``` myst-jp-stream-output
try downloading from url
https://figshare.com/ndownloader/files/39347573
... this may take a while but only happens once
```

Loading...`AnnData object with n_obs × n_vars = 41663 × 29046 obs: 'sample', 'n_counts', 'n_genes', 'percent_mito', 'doublet_score', 'dissociation_score', 'patient_region_id', 'donor_id', 'patient_group', 'major_labl', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'cell_type', 'cell_type_original' var: 'feature_is_filtered', 'feature_name', 'feature_reference', 'feature_biotype' uns: 'X_approximate_distribution', 'batch_condition', 'cell_type_colors', 'cell_type_original_colors', 'default_embedding', 'schema_version', 'title' obsm: 'X_harmony', 'X_pca', 'X_umap' layers: 'counts', 'normalized_counts'`

The control reference dataset is already processed and annotated with the identified cell types. We will use the original cell type label throughout the notebook and reset `adata_sc.X` to the raw counts stored in layers.

Additionally, we can inspect the data in the stored [UMAP](https://www.sc-best-practices.org/glossary#term-uniform-manifold-approximation-and-projection-umap) embedding to better visualize what cell types are present in the reference.

```
adata_sc.X = adata_sc.layers["counts"]

sc.pl.umap(adata_sc, color="cell_type_original")
```

``` myst-jp-stream-output
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/scanpy/plotting/_tools/scatterplots.py:392: UserWarning: No data for colormapping provided via 'c'. Parameters 'cmap' will be ignored
  cax = scatter(
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/2d6367fd583842b4ee139d26c8dfe32f.png)

We observe the cell types adipocytes, cardiomyocyte, cycling cells, endothelial, fibroblast, lymphoid, mast, myeloid, neuronal, pericyte and vSMCs. Cell2location aims to deconvolve the spots in the spatial data in accordance to the above displayed cell types.

For performing the deconvolution, Cell2location requires ENSEMBL gene identifiers to be stored in `adata_st.var_names` to accurately map between single cell and spatial data. Let us inspect whether this is already given:

```
adata_st.var.head()
```

Loading...

We can see that `adata_st.var_names` are feature names instead of ENSEMBL gene identifiers. So, we are saving feature names into a new column in `adata_st.var` and replace the index of var by the gene identifiers.

```
adata_st.var["feature_name"] = adata_st.var_names
adata_st.var.set_index("gene_ids", drop=True, inplace=True)
```

As we can see, ENSEMBL gene identifiers are now correctly stored in `adata_st.var_names`.

```
adata_st.var.head()
```

Loading...

Before we perform the spatial mapping with cell2location, it is recommended to remove mitochondrial genes from the dataset as they represent technical artifacts rather than biological abundance of mitochondria. The dataset considered here is from humans, hence mitochondrial genes are encoded with the prefix `MT-`. We can subset all mitochondrial genes and move them to `.obsm['MT']` to ensure they are still available in case one needs them for any other downstream analysis.

```
# find mitochondrial (MT) genes
adata_st.var["MT_gene"] = [
    gene.startswith("MT-") for gene in adata_st.var["feature_name"]
]

# remove MT genes for spatial mapping (keeping their counts in the object)
adata_st.obsm["MT"] = adata_st[:, adata_st.var["MT_gene"].values].X.toarray()
adata_st = adata_st[:, ~adata_st.var["MT_gene"].values]
```

Next, we subset both datasets to the same gene set which is the baseline for the mapping between the single cell and spatial data.

```
shared_features = [
    feature for feature in adata_st.var_names if feature in adata_sc.var_names
]
adata_sc = adata_sc[:, shared_features].copy()
adata_st = adata_st[:, shared_features].copy()
```

### Fitting the reference model[¶](#fitting-the-reference-model "Link to this Section")

The first step when running cell2location is to fit the reference model which estimates the reference cell type signature. To ensure the reference is of high quality, cell2location recommends to perform a very permissive gene selection. For this purpose, one can use the function `filter_genes` with the default parameters `cell_count_cutoff=5`, `cell_percentage_cutoff2=0.03`, `nonz_mean_cutoff=1.12`. These parameters are a good starting point, but can also be adjusted depending on the dataset at hand. For more information on how to select these filtering parameters, we refer the reader to cell2location’s documentation.

```
selected = c2l.utils.filtering.filter_genes(
    adata_sc, cell_count_cutoff=5, cell_percentage_cutoff2=0.03, nonz_mean_cutoff=1.12
)
```

``` myst-jp-stream-output
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/pandas/core/arraylike.py:402: RuntimeWarning: divide by zero encountered in log10
  result = getattr(ufunc, method)(*inputs, **kwargs)
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/e92a7f85308d54ab8e91a270da6256c8.png)

The respective function returns a 2D histogram, where the orange rectangle indicated genes that are excluded based on the defined threshold. The Y-axis shows the number of cells expressing that gene and the X-axis the average RNA count for cells with a detected gene.

We can now subset both AnnData objects to the selected genes:

```
adata_sc = adata_sc[:, selected].copy()
adata_st = adata_st[:, selected].copy()
```

Cell2location estimates the signatures from the reference data using a Negative Binomial regression model which can also account for batch effects and additional categorical covariates. We are passing the `donor_id` and the `assay` as batch and covariate in this tutorial. `setup_anndata` will create the data object that is actually used for training the model.

```
c2l.models.RegressionModel.setup_anndata(
    adata=adata_sc,
    batch_key="donor_id",
    labels_key="cell_type_original",
    categorical_covariate_keys=["assay"],
    layer="counts",
)
```

Output

``` myst-jp-stream-output
No GPU/TPU found, falling back to CPU. (Set TF_CPP_MIN_LOG_LEVEL=0 and rerun for more info.)
```

We can now train the regression model and estimate the reference cell type signatures. The default number of epochs is `max_epochs=250`, which might need to be increased to achieve convergence for the dataset at hand.

Additionally, one might inspect that `batch_size=2500` which is much larger compared to other defaults in scvi-tools and that `train_size=1` which performs training on all cells present in the dataset.

```
model = c2l.models.RegressionModel(adata_sc)
# default, try on GPU:
use_gpu = True
model.train(max_epochs=250, batch_size=2500, train_size=1, lr=0.002, use_gpu=use_gpu)
```

Output

``` myst-jp-stream-output
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/lightning_fabric/plugins/environments/slurm.py:166: PossibleUserWarning: The `srun` command is available on your system but is not used. HINT: If your intention is to run Lightning on SLURM, prepend your python command with `srun` like so: srun python /home/icb/anna.schaar/miniconda3/envs/deconvolution_ ...
  rank_zero_warn(
GPU available: True (cuda), used: True
TPU available: False, using: 0 TPU cores
IPU available: False, using: 0 IPUs
HPU available: False, using: 0 HPUs
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/lightning_fabric/plugins/environments/slurm.py:166: PossibleUserWarning: The `srun` command is available on your system but is not used. HINT: If your intention is to run Lightning on SLURM, prepend your python command with `srun` like so: srun python /home/icb/anna.schaar/miniconda3/envs/deconvolution_ ...
  rank_zero_warn(
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/pytorch_lightning/trainer/configuration_validator.py:106: UserWarning: You passed in a `val_dataloader` but have no `validation_step`. Skipping val loop.
  rank_zero_warn("You passed in a `val_dataloader` but have no `validation_step`. Skipping val loop.")
LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
```

``` myst-jp-stream-output
Epoch 250/250: 100%|██████████████████| 250/250 [13:19<00:00,  3.14s/it, v_num=1, elbo_train=2.95e+8]
```

``` myst-jp-stream-output
`Trainer.fit` stopped: `max_epochs=250` reached.
```

``` myst-jp-stream-output
Epoch 250/250: 100%|██████████████████| 250/250 [13:19<00:00,  3.20s/it, v_num=1, elbo_train=2.95e+8]
```

By inspecting the training history, one can determine whether the model needs more training. This plot should have a decreasing trend and should level off, otherwise one needs to increase the `max_epochs` parameter.

```
model.plot_history(20)
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/2548a2f67dee5f44740247f367293e0c.png)

By looking at the training history, we actually inspect that the loss curve is decreasing and leveling off. This indicates that the model converged.

As a next step, cell2location summarises the posterior distribution by exporting the learned cell abundances to the anndata object. Specifically it computes the 5%, 50% and 95% quantiles of the expression signatures in each cell type in the reference dataset.

```
model.export_posterior(
    adata_sc,
    sample_kwargs={"num_samples": 1000, "batch_size": 2500, "use_gpu": use_gpu},
)
```

Output

``` myst-jp-stream-output
Sampling local variables, batch:   0%|                                        | 0/17 [00:01<?, ?it/s]
Sampling global variables, sample: 100%|██████████████████████████| 999/999 [00:09<00:00, 103.17it/s]
```

`AnnData object with n_obs × n_vars = 41663 × 14364 obs: 'sample', 'n_counts', 'n_genes', 'percent_mito', 'doublet_score', 'dissociation_score', 'patient_region_id', 'donor_id', 'patient_group', 'major_labl', 'assay', 'disease', 'organism', 'sex', 'tissue', 'self_reported_ethnicity', 'development_stage', 'cell_type', 'cell_type_original', '_indices', '_scvi_batch', '_scvi_labels' var: 'feature_is_filtered', 'feature_name', 'feature_reference', 'feature_biotype', 'n_cells', 'nonz_mean' uns: 'X_approximate_distribution', 'batch_condition', 'cell_type_colors', 'cell_type_original_colors', 'default_embedding', 'schema_version', 'title', '_scvi_uuid', '_scvi_manager_uuid', 'mod' obsm: 'X_harmony', 'X_pca', 'X_umap', '_scvi_extra_categorical_covs' varm: 'means_per_cluster_mu_fg', 'stds_per_cluster_mu_fg', 'q05_per_cluster_mu_fg', 'q95_per_cluster_mu_fg' layers: 'counts', 'normalized_counts'`

Cell2location provides a function for quality control of the model fit. Two plots are generated, showing:

1.  the reconstruction accuracy. This plot should have most observations along a noisy diagonal.

2.  the estimated expression signatures, which should also be mainly have observations along the diagonal.

```
model.plot_QC()
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/f0ba4bbd3da620f46c8a1383b2cd0c63.png)![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/0fe87f16058a0de0fc0d62e2518db0a7.png)

We can see in the quality control plots that the reconstruction accuracy and the estimated expression signatures are both roughly forming a diagonal. We can now continue with our analysis and extract the inferred cell types signatures. For the subsequent spatial mapping, cell2location needs the estimated gene expression in every cell type.

```
# export estimated expression in each cluster
if "means_per_cluster_mu_fg" in adata_sc.varm.keys():
    inf_aver = adata_sc.varm["means_per_cluster_mu_fg"][
        [f"means_per_cluster_mu_fg_{i}" for i in adata_sc.uns["mod"]["factor_names"]]
    ].copy()
else:
    inf_aver = adata_sc.var[
        [f"means_per_cluster_mu_fg_{i}" for i in adata_sc.uns["mod"]["factor_names"]]
    ].copy()

inf_aver.columns = adata_sc.uns["mod"]["factor_names"]
inf_aver.head()
```

Loading...

If you are running deconvolution on multiple slides for the same reference dataset, it might be reasonable to save the cell types’ signatures.

```
inf_aver.to_csv("inf_aver.csv")
```

### Cell2Location cell type mapping[¶](#cell2location-cell-type-mapping "Link to this Section")

Next, we can prepare the data for the actual spatial mapping with `setup_anndata` for the Cell2location model.

```
c2l.models.Cell2location.setup_anndata(
    adata=adata_st,
    batch_key="patient",
)
```

Cell2location requires two user-provided hyperparameters (`N_cells_per_location` and `detection_alpha`).

- `N_cells_per_location` describes the expected cell abundance in each location or spot. This can usually be obtained through paired histology images. We will use `N_cells_per_location=8` in this tutorial.

- `detection_alpha` handles the technical variability in RNA detection sensitivity within the slide/batch. The technical variability in RNA detection sensitivity can also be extracted based on histological examination. For more information we refer the analyst to the documentation of cell2location. The default value is `detection_alpha=20`.

Cell2location provides a detailed note on how to determine the model hyperparameters, which can be accessed [here](https://github.com/BayraktarLab/cell2location/blob/master/docs/images/Note_on_selecting_hyperparameters.pdf).

```
model = c2l.models.Cell2location(
    adata_st,
    cell_state_df=inf_aver,
    N_cells_per_location=8,
)
model.view_anndata_setup()
```

Loading...Loading...Loading...Loading...Loading...Loading...Loading...Loading...Loading...

We can now train cell2location and perform the spatial mapping. We will use the following default parameters for training: `max_epochs=30000`, `batch_size=None` and `train_size=1` indicating that all data points are used in training as all cell abundances are estimated in all spots. Additionally, we can again inspect the training history after fitting the model. The training history should again have a decreasing trend and should level off, otherwise increasing `max_epochs` might help.

```
model.train(max_epochs=30000, batch_size=None, train_size=1, use_gpu=use_gpu)
# plot training history
model.plot_history()
```

``` myst-jp-stream-output
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/lightning_fabric/plugins/environments/slurm.py:166: PossibleUserWarning: The `srun` command is available on your system but is not used. HINT: If your intention is to run Lightning on SLURM, prepend your python command with `srun` like so: srun python /home/icb/anna.schaar/miniconda3/envs/deconvolution_ ...
  rank_zero_warn(
GPU available: True (cuda), used: True
TPU available: False, using: 0 TPU cores
IPU available: False, using: 0 IPUs
HPU available: False, using: 0 HPUs
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/lightning_fabric/plugins/environments/slurm.py:166: PossibleUserWarning: The `srun` command is available on your system but is not used. HINT: If your intention is to run Lightning on SLURM, prepend your python command with `srun` like so: srun python /home/icb/anna.schaar/miniconda3/envs/deconvolution_ ...
  rank_zero_warn(
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/pytorch_lightning/trainer/configuration_validator.py:106: UserWarning: You passed in a `val_dataloader` but have no `validation_step`. Skipping val loop.
  rank_zero_warn("You passed in a `val_dataloader` but have no `validation_step`. Skipping val loop.")
LOCAL_RANK: 0 - CUDA_VISIBLE_DEVICES: [0]
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/pytorch_lightning/trainer/trainer.py:1600: PossibleUserWarning: The number of training batches (1) is smaller than the logging interval Trainer(log_every_n_steps=10). Set a lower value for log_every_n_steps if you want to see logs for the training epoch.
  rank_zero_warn(
```

``` myst-jp-stream-output
Epoch 30000/30000: 100%|████████| 30000/30000 [1:16:21<00:00,  6.51it/s, v_num=1, elbo_train=5.59e+7]
```

``` myst-jp-stream-output
`Trainer.fit` stopped: `max_epochs=30000` reached.
```

``` myst-jp-stream-output
Epoch 30000/30000: 100%|████████| 30000/30000 [1:16:21<00:00,  6.55it/s, v_num=1, elbo_train=5.59e+7]
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/dd372bd6ea7aae60a0e5cf97397fefd6.png)

Again, we see that the training history levels off and the model converged. We can now export the estimated cell type wise abundance in each spot and save it into the spatial data by sampling from the posterior distribution.

```
adata_st = model.export_posterior(
    adata_st,
    sample_kwargs={
        "num_samples": 1000,
        "batch_size": model.adata.n_obs,
        "use_gpu": use_gpu,
    },
)
```

Output

``` myst-jp-stream-output
Sampling local variables, batch: 100%|█████████████████████████████████| 1/1 [00:30<00:00, 30.86s/it]
Sampling global variables, sample: 100%|███████████████████████████| 999/999 [00:27<00:00, 36.86it/s]
```

We can again inspect the reconstruction accuracy, which should roughly show points around a noisy diagonal.

```
model.plot_QC()
```

![\<Figure size 320x320 with 1 Axes\>](https://www.sc-best-practices.org/build/191a77d89bd406278b6584381d87dc10.png)

As we can see the reconstruction accuracy roughly shows a diagonal, so we can continue with the analysis and inspecting the results.

We can now visualize the cell abundance mapped to the spatial coordinates. In this case we are using the 5% quantile of the posterior distribution, which represents that the model has a high confidence and at least 5% are present.

```
adata_st.obs[adata_st.uns["mod"]["factor_names"]] = adata_st.obsm[
    "q05_cell_abundance_w_sf"
]
```

```
# select one slide for visualization
slide = c2l.utils.select_slide(adata_st, "control_P1", batch_key="patient_region_id")

with matplotlib.rc_context({"figure.figsize": [4.5, 5]}):
    sc.pl.spatial(
        slide,
        cmap="magma",
        color=adata_st.uns["mod"]["factor_names"],
        ncols=4,
        size=1.3,
        img_key="hires",
        # limit color scale at 99.2% quantile of cell abundance
        vmin=0,
        vmax="p99.2",
    )
```

![\<Figure size 1708.8x1200 with 22 Axes\>](https://www.sc-best-practices.org/build/e21d06e46dd61eda4a4cf1122ed56a5c.png)

As one can see, the estimated cell type abundances vary between spots and cell types. Cardiomyocytes seem to be present in most spots while some cell types only appear in a few spots.

We can additionally visualize multiple cell types in one panel.

```
clust_col = ["Mast", "Cardiomyocyte", "Endothelial"]
clust_labels = clust_col

with matplotlib.rc_context({"figure.figsize": (15, 15)}):
    fig = c2l.plt.plot_spatial(
        adata=slide,
        color=clust_col,
        labels=clust_labels,
        max_color_quantile=0.992,
        circle_diameter=6,
        show_img=True,
        colorbar_position="right",
        colorbar_shape={"horizontal_gaps": 0.2},
    )
```

![\<Figure size 1200x1200 with 4 Axes\>](https://www.sc-best-practices.org/build/54c503a123aead3909912e429eabe6db.png)

The plot helps to identify the main cell types in the spots and assess which cell type might mainly be present in one spot. For example, we can observe that most spots are mainly formed by cardiomyocytes, but a few are also mainly composed of endothelial or mast cells.

### Downstream analysis[¶](#downstream-analysis "Link to this Section")

#### Cell-type specific expression of every gene in the spatial data[¶](#cell-type-specific-expression-of-every-gene-in-the-spatial-data "Link to this Section")

Cell2location can additionally compute the posterior distribution of the cell type specific expression. This step extracts the cell-type specific expression of every gene at every spatial location in the spatial data. The cell-type specific expression is saved for each cell type as an additional layer to the spatial data object.

```
# Compute expected expression per cell type
expected_dict = model.module.model.compute_expected_per_cell_type(
    model.samples["post_sample_q05"], model.adata_manager
)

# Add to anndata layers
for i, n in enumerate(model.factor_names_):
    adata_st.layers[n] = expected_dict["mu"][i]
```

We can visualize the cell-type specific expression by specifying the layer that should be used for plotting. Here we show four genes for cardiomyocytes.

```
slide = c2l.utils.select_slide(adata_st, "control_P1", batch_key="patient_region_id")

with matplotlib.rc_context({"figure.figsize": [4.5, 5]}):
    sq.pl.spatial_scatter(
        slide,
        color=["NPPB", "XIRP2", "FTH1", "ATP2A2"],
        layer="Cardiomyocyte",
        alt_var="feature_name",
    )
```

![\<Figure size 1708.8x400 with 8 Axes\>](https://www.sc-best-practices.org/build/989b57d1a7353b260e213a1e18cb1cc9.png)

#### Discrete tissue regions[¶](#discrete-tissue-regions "Link to this Section")

Based on the computed cell abundance estimated by cell2location, we can identify tissue regions with similar cell compositions. For this purpose we compute a KNN graph based on the 5% cell abundance and perform leiden clustering in the connectivities. The clustering is performed on all sections jointly to identify comparable tissue regions across samples.

We save the resulting clustering in `adata_vis.obs['region_cluster']`.

```
sc.pp.neighbors(adata_st, use_rep="q05_cell_abundance_w_sf")
sc.tl.leiden(adata_st, resolution=0.5)
adata_st.obs["region_cluster"] = adata_st.obs["leiden"].astype("category")
```

Output

``` myst-jp-stream-output
computing neighbors
    finished: added to `.uns['neighbors']`
    `.obsp['distances']`, distances for each pair of neighbors
    `.obsp['connectivities']`, weighted adjacency matrix (0:00:27)
running Leiden clustering
    finished: found 11 clusters and added
    'leiden', the cluster labels (adata.obs, categorical) (0:00:01)
```

We now compute a UMAP using the KNN graph based on the cell2location output and visualize the identified tissue regions both in the UMAP and in space.

```
sc.tl.umap(adata_st, min_dist=0.3, spread=1)

with matplotlib.rc_context({"axes.facecolor": "white", "figure.figsize": [8, 8]}):
    sc.pl.umap(
        adata_st,
        color=["region_cluster"],
        size=30,
        color_map="RdPu",
        ncols=2,
        legend_loc="on data",
        legend_fontsize=20,
    )
```

``` myst-jp-stream-output
computing UMAP
    finished: added
    'X_umap', UMAP coordinates (adata.obsm) (0:00:11)
```

``` myst-jp-stream-output
/home/icb/anna.schaar/miniconda3/envs/deconvolution_book/lib/python3.9/site-packages/scanpy/plotting/_tools/scatterplots.py:392: UserWarning: No data for colormapping provided via 'c'. Parameters 'cmap' will be ignored
  cax = scatter(
```

![\<Figure size 640x640 with 1 Axes\>](https://www.sc-best-practices.org/build/932ec1c51b7fed55d994b670b3a7817c.png)

```
sq.pl.spatial_scatter(adata_st, color="region_cluster", library_key="patient_region_id")
```

![\<Figure size 1545.6x320 with 4 Axes\>](https://www.sc-best-practices.org/build/5e176fafe43fdeb5fdaa59571b3ef4c0.png)

## Further Models in Reference Based Deconvolution[¶](#further-models-in-reference-based-deconvolution "Link to this Section")

DestVI [Lopez *et al.*, 2022](https://doi.org/10.1038/s41587-022-01272-8) incorporates complex nonlinear relationships into the latent variable setup through the use of neural networks. It is the first model that allows for variation of cell type expression prototypes in the data set through a latent variable. These concepts combine to parameterize the mean of a standard negative binomial distribution with gene dependent success probability $p_{g}$pg​ as in Stereoscope.

RCTD [Cable *et al.*, 2022](https://doi.org/10.1038/s41587-021-00830-w) is a reference based deconvolution model which uses the Poisson distribution instead of the more common negative binomial. For its reference cell type prototypes, it simply uses mean expressions for each cell type. This straightforward approach aims for maximum robustness and has shown particular promise in the deconvolution of cell doublets.

SPOTlight [Elosua-Bayes *et al.*, 2021](https://doi.org/10.1093/nar/gkab043) uses non-negative matrix factorisation to first decompose the cells by genes matrix from a reference into two parts. First, a cells by topics matrix $H$H and a topics by genes matrix $W$W. The matrix $W$W is then transferred to ST where a spots by topics matrix $H^{\prime}$H′ is inferred. Topics are not exactly cell types and much care has to be put to ensure that correct latent features are modeled.

## Contributors[¶](#contributors "Link to this Section")

### Authors[¶](#authors "Link to this Section")

- Leon Hetzel

- Anna Schaar

### Reviewers[¶](#reviewers "Link to this Section")

- Lukas Heumos

References[¶](#references "Link to References")

1.  Andersson, A., Bergenstråhle, J., Asp, M., Bergenstråhle, L., Jurek, A., Fernández Navarro, J., & Lundeberg, J. (2020). Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography. *Communications Biology*, *3*(1), 565. [10.1038/s42003-020-01247-y](https://doi.org/10.1038/s42003-020-01247-y)
2.  Kleshchevnikov, V., Shmatko, A., Dann, E., Aivazidis, A., King, H. W., Li, T., Elmentaite, R., Lomakin, A., Kedlian, V., Gayoso, A., Jain, M. S., Park, J. S., Ramona, L., Tuck, E., Arutyunyan, A., Vento-Tormo, R., Gerstung, M., James, L., Stegle, O., & Bayraktar, O. A. (2022). Cell2location maps fine-grained cell types in spatial transcriptomics. *Nature Biotechnology*, *40*(5), 661–671. [10.1038/s41587-021-01139-4](https://doi.org/10.1038/s41587-021-01139-4)
3.  Lopez, R., Li, B., Keren-Shaul, H., Boyeau, P., Kedmi, M., Pilzer, D., Jelinski, A., Yofe, I., David, E., Wagner, A., Ergen, C., Addadi, Y., Golani, O., Ronchese, F., Jordan, M. I., Amit, I., & Yosef, N. (2022). DestVI identifies continuums of cell types in spatial transcriptomics data. *Nature Biotechnology*, *40*(9), 1360–1369. [10.1038/s41587-022-01272-8](https://doi.org/10.1038/s41587-022-01272-8)
4.  Cable, D. M., Murray, E., Zou, L. S., Goeva, A., Macosko, E. Z., Chen, F., & Irizarry, R. A. (2022). Robust decomposition of cell type mixtures in spatial transcriptomics. *Nature Biotechnology*, *40*(4), 517–526. [10.1038/s41587-021-00830-w](https://doi.org/10.1038/s41587-021-00830-w)
5.  Elosua-Bayes, M., Nieto, P., Mereu, E., Gut, I., & Heyn, H. (2021). SPOTlight: seeded NMF regression to deconvolute spatial transcriptomics spots with single-cell transcriptomes. *Nucleic Acids Research*, *49*(9), e50–e50. [10.1093/nar/gkab043](https://doi.org/10.1093/nar/gkab043)
6.  Li, B., Zhang, W., Guo, C., Xu, H., Li, L., Fang, M., Hu, Y., Zhang, X., Yao, X., Tang, M., Liu, K., Zhao, X., Lin, J., Cheng, L., Chen, F., Xue, T., & Qu, K. (2022). Benchmarking spatial and single-cell transcriptomics integration methods for transcript distribution prediction and cell type deconvolution. *Nature Methods*, *19*(6), 662–670. [10.1038/s41592-022-01480-9](https://doi.org/10.1038/s41592-022-01480-9)
7.  Kuppe, C., Ramirez Flores, R. O., Li, Z., Hayat, S., Levinson, R. T., Liao, X., Hannani, M. T., Tanevski, J., Wünnemann, F., Nagai, J. S., Halder, M., Schumacher, D., Menzel, S., Schäfer, G., Hoeft, K., Cheng, M., Ziegler, S., Zhang, X., Peisker, F., … Kramann, R. (2022). Spatial multi-omic map of human myocardial infarction. *Nature*, *608*(7924), 766–777. [10.1038/s41586-022-05060-x](https://doi.org/10.1038/s41586-022-05060-x)

[Spatial omicsSpatially variable genes](https://www.sc-best-practices.org/spatial/spatially-variable-genes)[Spatial omicsImputation](https://www.sc-best-practices.org/spatial/imputation)
