# ResolVI to address noise and biases in spatial transcriptomics

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/resolVI_tutorial.html

# ResolVI to address noise and biases in spatial transcriptomics

In this tutorial, we go through the steps of training resolVI for correction in cellular-resolved spatial transcriptomics. This addresses erroneous co-expression pattern after cellular segmentation as well as unspecific background in these technologies. We highly recommend to optimize cell segmentation before running resolVI as a better cell segmentation will also yield better downstream results and both steps are complementary.

Plan for this tutorial:

1.  Loading the data

2.  Training an unsupervised and (semi-)supervised resolVI model

3.  Visualizing the latent space

4.  Transfer mapping.

5.  Generating corrected counts and perform DE analysis

<!-- -->

    # Install from GitHub for now
    !pip install --quiet scvi-colab
    !pip install --quiet decoupler
    !pip install --quiet adjustText
    from scvi_colab import install

    install()

    import os
    import tempfile

    import decoupler as dc
    import matplotlib.pyplot as plt
    import numpy as np
    import scanpy as sc
    import scvi

    sc.set_figure_params(figsize=(4, 4))
    save_dir = tempfile.TemporaryDirectory()
    %config InlineBackend.print_figure_kwargs={'facecolor' : "w"}
    %config InlineBackend.figure_format='retina'

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.3.0

    # Quickly check the correct folder is used.
    scvi.__file__

    '/home/access/.conda/envs/scvi/lib/python3.12/site-packages/scvi/__init__.py'

## Data Loading

For the purposes of this notebook, we will be loading a Xenium dataset of a mouse brain. We will use the left hemisphere for model training and the right hemisphere for transfer mapping. The data was originally labeled using Leiden clustering of an optimized segmentation using the [ProSeg](https://www.biorxiv.org/content/10.1101/2024.04.25.591218v1) algorithm, which is a scalable algorithm for transcriptome-informed segmentation.

    adata_path = os.path.join(save_dir.name, "xenium_tutorial.h5ad")
    adata = sc.read(adata_path, backup_url="https://figshare.com/ndownloader/files/49710699")
    adata

    AnnData object with n_obs × n_vars = 130604 × 248
        obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype'
        var: 'gene_ids', 'feature_types', 'genome'
        uns: 'log1p'
        obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred'
        layers: 'counts'

We computed a UMAP after transfering labels using the ProSeg segmented dataset and the UMAP serves as ground truth.

    adata.obsm["X_umap"] = adata.obsm["X_umap_transferred"]
    sc.pl.umap(adata, color="predicted_celltype")
    sc.pl.spatial(adata, color="predicted_celltype", spot_size=30)

[![../../../\_images/90440f44987245e512566361dfe5dd042bd09fdef625ce48e80315c0e4137a2a.png](https://docs.scvi-tools.org/en/stable/_images/90440f44987245e512566361dfe5dd042bd09fdef625ce48e80315c0e4137a2a.png)](https://docs.scvi-tools.org/en/stable/_images/90440f44987245e512566361dfe5dd042bd09fdef625ce48e80315c0e4137a2a.png) [![../../../\_images/7ba9c0973490c4f750fa33c052995be25083b3d5cec134e0075c953c04532ec6.png](https://docs.scvi-tools.org/en/stable/_images/7ba9c0973490c4f750fa33c052995be25083b3d5cec134e0075c953c04532ec6.png)](https://docs.scvi-tools.org/en/stable/_images/7ba9c0973490c4f750fa33c052995be25083b3d5cec134e0075c953c04532ec6.png)

    adata.obs["predicted_celltype"].value_counts()

    predicted_celltype
    Astrocytes                            17315
    Oligodendrocyte                       14567
    Fibroblast                            10070
    Endothelial Cells                      9775
    Inhibitory Neurons Hypothalamus        9284
    Excitatory Neurons Amygdala            8640
    Excitatory Neurons Thalamus            7947
    Excitatory Neurons L5                  7004
    Excitatory Neurons L2/3                6393
    Inhibitory Neurons Putamen             5753
    Inhibitory Neurons Cortical            5711
    Excitatory Neurons L4                  5500
    Excitatory Neurons L6                  5052
    Microglia                              4141
    Oligodendrocyte Precursor Cells        3872
    Excitatory Neurons Dentate Gyrus       3283
    Excitatory Neurons Cornu ammonis       2787
    Ependymal Cells                        2202
    Inhibitory Neurons Pallidum             658
    Excitatory Neurons Amygdala medial      650
    Name: count, dtype: int64

We use this dataset to set up a semisupervised and an unsupervised model in resolVI and train these. We split the dataset into right and left hemisphere to demonstrate query mapping.

    adata.obs["hemisphere"] = ["right" if x > 5000 else "left" for x in adata.obsm["X_spatial"][:, 0]]
    sc.pl.spatial(adata, color="hemisphere", spot_size=30)

[![../../../\_images/6641e1dc40cdb5fe8417a3fe8785b325eaf6f1c8d794ae1a898fcd196019f0f0.png](https://docs.scvi-tools.org/en/stable/_images/6641e1dc40cdb5fe8417a3fe8785b325eaf6f1c8d794ae1a898fcd196019f0f0.png)](https://docs.scvi-tools.org/en/stable/_images/6641e1dc40cdb5fe8417a3fe8785b325eaf6f1c8d794ae1a898fcd196019f0f0.png)

    ref_adata = adata[adata.obs["hemisphere"] == "left"].copy()
    query_adata = adata[adata.obs["hemisphere"] == "right"].copy()

## Train resolVI model

As in the scANVI notebook, we need to register the AnnData object for use in resolVI. Namely, we can ignore the batch parameter because those cells don’t have much batch effect to begin with as they are derived from a single slice. However, we will give the celltype labels for resolVI to use. Setting up AnnData computes spatial neighbors within each batch. This step might take minutes for very large datasets. It is important that different slices are used as batch covariate.

    scvi.external.RESOLVI.setup_anndata(ref_adata, labels_key="predicted_celltype", layer="counts")

    INFO     Generating sequential column names
    INFO     Generating sequential column names

    supervised_resolvi = scvi.external.RESOLVI(ref_adata, semisupervised=True)

We use here only 20 epochs to speed up running the tutorial. We would recommend using 100 epochs here.

    supervised_resolvi.train(max_epochs=50)

Now we can predict the cell type labels using the trained model, and get the latent space. ResolVI uses pyro. Pyro stores parameters in a pyro_param_store. It is necessary that only a single model is used at a time, e.g. after query training only the query model is valid and the reference model gets overwritten.

    ref_adata

    AnnData object with n_obs × n_vars = 66457 × 248
        obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype', 'hemisphere', '_indices', '_scvi_batch', '_scvi_ind_x', '_scvi_labels'
        var: 'gene_ids', 'feature_types', 'genome'
        uns: 'log1p', 'predicted_celltype_colors', 'hemisphere_colors', '_scvi_uuid', '_scvi_manager_uuid'
        obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred', 'X_umap', 'index_neighbor', 'distance_neighbor'
        layers: 'counts'

    ref_adata.obsm["resolvi_celltypes"] = supervised_resolvi.predict(
        ref_adata, num_samples=3, soft=True
    )

    ref_adata.obs["resolvi_predicted"] = ref_adata.obsm["resolvi_celltypes"].idxmax(axis=1)
    ref_adata.obsm["X_resolVI"] = supervised_resolvi.get_latent_representation(ref_adata)

Again, we may visualize the latent space as well as the inferred labels

    sc.pp.neighbors(ref_adata, use_rep="X_resolVI")
    sc.tl.umap(ref_adata)

    ref_adata

    AnnData object with n_obs × n_vars = 66457 × 248
        obs: 'x_centroid', 'y_centroid', 'transcript_counts', 'control_probe_counts', 'control_codeword_counts', 'total_counts', 'cell_area', 'nucleus_area', 'fov', 'predicted_celltype', 'hemisphere', '_indices', '_scvi_batch', '_scvi_ind_x', '_scvi_labels', 'resolvi_predicted'
        var: 'gene_ids', 'feature_types', 'genome'
        uns: 'log1p', 'predicted_celltype_colors', 'hemisphere_colors', '_scvi_uuid', '_scvi_manager_uuid', 'neighbors', 'umap'
        obsm: 'X_resolvi_transferred', 'X_spatial', 'X_umap_transferred', 'X_umap', 'index_neighbor', 'distance_neighbor', 'resolvi_celltypes', 'X_resolVI'
        layers: 'counts'
        obsp: 'distances', 'connectivities'

    sc.pl.umap(ref_adata, color=["predicted_celltype", "resolvi_predicted"])
    sc.pl.spatial(ref_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)

[![../../../\_images/55f24a583e766ddba8a56bbdf7da902308d9e0d38c6386b2e51fa29b6dd21240.png](https://docs.scvi-tools.org/en/stable/_images/55f24a583e766ddba8a56bbdf7da902308d9e0d38c6386b2e51fa29b6dd21240.png)](https://docs.scvi-tools.org/en/stable/_images/55f24a583e766ddba8a56bbdf7da902308d9e0d38c6386b2e51fa29b6dd21240.png) [![../../../\_images/085cc719090a89fd657de72f2bd76b6f2b8ac8a0f2831cafb676d515d8d1d353.png](https://docs.scvi-tools.org/en/stable/_images/085cc719090a89fd657de72f2bd76b6f2b8ac8a0f2831cafb676d515d8d1d353.png)](https://docs.scvi-tools.org/en/stable/_images/085cc719090a89fd657de72f2bd76b6f2b8ac8a0f2831cafb676d515d8d1d353.png)

We can use the trained model to perform differential expression of two groups of cells. We compute here genes differentially expressed between neurons in two distinct layers. This uses a similar test to the scVI DE test. Please keep in mind this test doesn’t test for differences in the mean between two groups but tests for differences between random pairs of single cell.

    de_result_importance = supervised_resolvi.differential_expression(
        ref_adata,
        groupby="resolvi_predicted",
        group1="Excitatory Neurons L6",
        group2="Excitatory Neurons L5",
        weights="importance",
        pseudocounts=1e-2,
        delta=0.05,
        filter_outlier_cells=True,
        mode="change",
        test_mode="three",
    )
    de_result_importance.head(5)

|         | proba_de | proba_not_de | bayes_factor | scale1   | scale2   | pseudocounts | delta | lfc_mean  | lfc_median | lfc_std  | ... | raw_mean1 | raw_mean2 | non_zeros_proportion1 | non_zeros_proportion2 | raw_normalized_mean1 | raw_normalized_mean2 | is_de_fdr_0.05 | comparison                                     | group1                | group2                |
|---------|----------|--------------|--------------|----------|----------|--------------|-------|-----------|------------|----------|-----|-----------|-----------|-----------------------|-----------------------|----------------------|----------------------|----------------|------------------------------------------------|-----------------------|-----------------------|
| Tle4    | 0.9958   | 0.0042       | 5.468460     | 0.028078 | 0.006143 | 0.01         | 0.05  | 2.379082  | 2.460799   | 0.828706 | ... | 7.875953  | 2.030373  | 0.979060              | 0.719114              | 257.871887           | 58.038486            | True           | Excitatory Neurons L6 vs Excitatory Neurons L5 | Excitatory Neurons L6 | Excitatory Neurons L5 |
| Gadd45a | 0.9944   | 0.0056       | 5.179371     | 0.017432 | 0.003308 | 0.01         | 0.05  | 2.446918  | 2.469673   | 0.871799 | ... | 5.266322  | 1.189719  | 0.903200              | 0.518603              | 169.826843           | 32.502850            | True           | Excitatory Neurons L6 vs Excitatory Neurons L5 | Excitatory Neurons L6 | Excitatory Neurons L5 |
| Foxp2   | 0.9936   | 0.0064       | 5.045035     | 0.012354 | 0.001021 | 0.01         | 0.05  | 3.778523  | 3.829400   | 1.406031 | ... | 3.196361  | 0.399037  | 0.813908              | 0.262425              | 102.339798           | 11.177025            | True           | Excitatory Neurons L6 vs Excitatory Neurons L5 | Excitatory Neurons L6 | Excitatory Neurons L5 |
| Nell1   | 0.9932   | 0.0068       | -4.984008    | 0.000707 | 0.006636 | 0.01         | 0.05  | -3.173012 | -3.227477  | 0.999305 | ... | 0.323192  | 2.671095  | 0.239431              | 0.650667              | 10.864615            | 69.391838            | True           | Excitatory Neurons L6 vs Excitatory Neurons L5 | Excitatory Neurons L6 | Excitatory Neurons L5 |
| Bdnf    | 0.9838   | 0.0162       | -4.106411    | 0.000825 | 0.009664 | 0.01         | 0.05  | -3.287954 | -3.322028  | 1.326788 | ... | 0.500592  | 3.026376  | 0.295930              | 0.672252              | 15.982127            | 84.273277            | True           | Excitatory Neurons L6 vs Excitatory Neurons L5 | Excitatory Neurons L6 | Excitatory Neurons L5 |

5 rows × 22 columns

    dc.plot_volcano_df(
        de_result_importance,
        x="lfc_mean",
        y="proba_not_de",
        sign_thr=0.1,
        lFCs_thr=0.4,
        top=30,
        figsize=(10, 10),
    )
    plt.show()

[![../../../\_images/9ae4ed97a0d60cc4a5a3a404979bcdea3b46a1543fa1878cafef6bb71f01ba44.png](https://docs.scvi-tools.org/en/stable/_images/9ae4ed97a0d60cc4a5a3a404979bcdea3b46a1543fa1878cafef6bb71f01ba44.png)](https://docs.scvi-tools.org/en/stable/_images/9ae4ed97a0d60cc4a5a3a404979bcdea3b46a1543fa1878cafef6bb71f01ba44.png)

We can use the trained model to perform differential abundance of cell states in the neighborhood of two groups of cells. We find here that excitatory neurons in thalamus and cortex preferentially colocalize with themselves as well as adjacent layer neurons. This uses a similar test to the scVI DE test.

    da = supervised_resolvi.differential_niche_abundance(
        groupby="resolvi_predicted",
        group1="Excitatory Neurons L4",
        group2="Excitatory Neurons Thalamus",
        neighbor_key="index_neighbor",
        test_mode="three",
        delta=0.05,
        pseudocounts=3e-2,
    )
    da.head(5)

|                             | proba_de | proba_not_de | bayes_factor | scale1   | scale2   | pseudocounts | delta | lfc_mean   | lfc_median | lfc_std  | lfc_min    | lfc_max   | is_de_fdr_0.05 | comparison                                        | group1                | group2                      |
|-----------------------------|----------|--------------|--------------|----------|----------|--------------|-------|------------|------------|----------|------------|-----------|----------------|---------------------------------------------------|-----------------------|-----------------------------|
| Excitatory Neurons Thalamus | 0.9972   | 0.0028       | -5.875328    | 0.001980 | 0.527142 | 0.03         | 0.05  | -11.394114 | -12.393059 | 2.863338 | -14.868810 | 7.292531  | True           | Excitatory Neurons L4 vs Excitatory Neurons Th... | Excitatory Neurons L4 | Excitatory Neurons Thalamus |
| Excitatory Neurons L4       | 0.9942   | 0.0058       | 5.144079     | 0.478554 | 0.000736 | 0.03         | 0.05  | 11.724375  | 12.036836  | 1.962587 | -2.988526  | 14.879125 | True           | Excitatory Neurons L4 vs Excitatory Neurons Th... | Excitatory Neurons L4 | Excitatory Neurons Thalamus |
| Excitatory Neurons L2/3     | 0.8864   | 0.1136       | 2.054485     | 0.078125 | 0.000040 | 0.03         | 0.05  | 8.319235   | 8.197361   | 3.140490 | -4.544894  | 14.637014 | True           | Excitatory Neurons L4 vs Excitatory Neurons Th... | Excitatory Neurons L4 | Excitatory Neurons Thalamus |
| Excitatory Neurons L5       | 0.6512   | 0.3488       | 0.624318     | 0.050832 | 0.000098 | 0.03         | 0.05  | 6.270683   | 6.062303   | 4.025794 | -5.788933  | 14.485220 | False          | Excitatory Neurons L4 vs Excitatory Neurons Th... | Excitatory Neurons L4 | Excitatory Neurons Thalamus |
| Oligodendrocyte             | 0.6474   | 0.3526       | -0.607630    | 0.022201 | 0.084171 | 0.03         | 0.05  | -5.113423  | -5.379434  | 6.368150 | -14.490676 | 12.332048 | False          | Excitatory Neurons L4 vs Excitatory Neurons Th... | Excitatory Neurons L4 | Excitatory Neurons Thalamus |

    dc.plot_volcano_df(
        da,
        x="lfc_mean",
        y="proba_not_de",
        sign_thr=0.1,
        lFCs_thr=0.5,
        top=30,
        figsize=(10, 10),
    )
    plt.show()

[![../../../\_images/a3c29da4d3d9d92046b1ff0fd3ba32a6591fcf20381b37385e15d6d9b58251ca.png](https://docs.scvi-tools.org/en/stable/_images/a3c29da4d3d9d92046b1ff0fd3ba32a6591fcf20381b37385e15d6d9b58251ca.png)](https://docs.scvi-tools.org/en/stable/_images/a3c29da4d3d9d92046b1ff0fd3ba32a6591fcf20381b37385e15d6d9b58251ca.png)

We can also generate counts that are corrected for counts from neighboring cells wrongly assigned due to missegmentation as well as unspecific background. We use custom parameters for num_samples and and summary_fun to accelerate computation. “px_rate” of model_corrected generates corrected count data. “mixture_proportions” of model_residuals generates the amount of diffusion and background for each cell. Batch steps defines how many batches are accumulated before computing summary statistics. To increase the amount of correction, use lower quantiles instead of median.

    import pandas as pd

    samples_corr = supervised_resolvi.sample_posterior(
        model=supervised_resolvi.module.model_corrected,
        return_sites=["px_rate"],
        summary_fun={"post_sample_q50": np.median},
        num_samples=3,
        summary_frequency=30,
    )
    samples_corr = pd.DataFrame(samples_corr).T

    samples = supervised_resolvi.sample_posterior(
        model=supervised_resolvi.module.model_residuals,
        return_sites=["mixture_proportions"],
        summary_fun={"post_sample_means": np.mean},
        num_samples=3,
        summary_frequency=100,
    )
    samples = pd.DataFrame(samples).T

    ref_adata.obs[["true_proportion", "diffusion_proportion", "background_proportion"]] = samples.loc[
        "post_sample_means", "mixture_proportions"
    ]

    sc.pl.umap(
        ref_adata,
        color=["total_counts", "true_proportion", "diffusion_proportion", "background_proportion"],
    )

[![../../../\_images/074bff10d9f477cd00195157c86d9e7604cf59d123b245b83e3d40391af58206.png](https://docs.scvi-tools.org/en/stable/_images/074bff10d9f477cd00195157c86d9e7604cf59d123b245b83e3d40391af58206.png)](https://docs.scvi-tools.org/en/stable/_images/074bff10d9f477cd00195157c86d9e7604cf59d123b245b83e3d40391af58206.png)

    ref_adata.layers["generated_expression"] = samples_corr.loc["post_sample_q50", "px_rate"]

    sc.pl.umap(ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="counts", vmax="p98")
    sc.pl.umap(
        ref_adata, color=["resolvi_predicted", "Slc17a6"], layer="generated_expression", vmax="p98"
    )

[![../../../\_images/f13a0c8c74c286108bfd2773717a992e2e725e47dfa6b42132d8efc800362af0.png](https://docs.scvi-tools.org/en/stable/_images/f13a0c8c74c286108bfd2773717a992e2e725e47dfa6b42132d8efc800362af0.png)](https://docs.scvi-tools.org/en/stable/_images/f13a0c8c74c286108bfd2773717a992e2e725e47dfa6b42132d8efc800362af0.png) [![../../../\_images/5a8ac296cae4206237513d631c14639fe16239fa257d184af08adfe18e16359e.png](https://docs.scvi-tools.org/en/stable/_images/5a8ac296cae4206237513d631c14639fe16239fa257d184af08adfe18e16359e.png)](https://docs.scvi-tools.org/en/stable/_images/5a8ac296cae4206237513d631c14639fe16239fa257d184af08adfe18e16359e.png)

## Query transfer

We can train the reference model on query data to reannotate this data. We rely on the observation names for non-amortized parameters in resolVI. It is important to make sure cells have unique names between query and reference dataset. We set the cell-type to unknown, so that resolVI needs to predict the celltype leveraging the reference model.

    query_adata.obs["predicted_celltype"] = "unknown"
    query_adata.obs_names = [f"query_{i}" for i in query_adata.obs_names]

    supervised_resolvi.prepare_query_anndata(query_adata, reference_model=supervised_resolvi)
    query_resolvi = supervised_resolvi.load_query_data(query_adata, reference_model=supervised_resolvi)

    INFO     Found 100.0% reference vars in query data.

    query_resolvi.train(max_epochs=20)

    Running scArches. Set lr to 0 and blocking variables.

    query_adata.obs["resolvi_predicted"] = query_resolvi.predict(
        query_adata, num_samples=3, soft=False
    )
    query_adata.obsm["X_resolVI"] = query_resolvi.get_latent_representation(query_adata)

Again, we may visualize the latent space as well as the inferred labels

    sc.pp.neighbors(query_adata, use_rep="X_resolVI")
    sc.tl.umap(query_adata)

    sc.pl.umap(query_adata, color=["predicted_celltype", "resolvi_predicted"])
    sc.pl.spatial(query_adata, color=["predicted_celltype", "resolvi_predicted"], spot_size=30)

[![../../../\_images/6d8b0c65643099f64cceca122e6c5a138023390ecc24b08deae8f07f95804588.png](https://docs.scvi-tools.org/en/stable/_images/6d8b0c65643099f64cceca122e6c5a138023390ecc24b08deae8f07f95804588.png)](https://docs.scvi-tools.org/en/stable/_images/6d8b0c65643099f64cceca122e6c5a138023390ecc24b08deae8f07f95804588.png) [![../../../\_images/188144dc5865c25a154996d531f6f4923b616c115b64defd19e4a8ed7f101917.png](https://docs.scvi-tools.org/en/stable/_images/188144dc5865c25a154996d531f6f4923b616c115b64defd19e4a8ed7f101917.png)](https://docs.scvi-tools.org/en/stable/_images/188144dc5865c25a154996d531f6f4923b616c115b64defd19e4a8ed7f101917.png)

We can now concatenate the datasets again and find good integration and accurate cell-type information.

    full_adata = ref_adata.concatenate(
        query_adata, batch_key="source", batch_categories=["reference", "query"]
    )

    sc.pp.neighbors(full_adata, use_rep="X_resolVI")
    sc.tl.umap(full_adata)

    sc.pl.umap(full_adata, color=["source", "resolvi_predicted"])
    sc.pl.spatial(full_adata, color=["source", "resolvi_predicted"], spot_size=30)

[![../../../\_images/a94d47553dcc19a827913dc5fc038378a197eb5806b237add44b240cc04e5f7f.png](https://docs.scvi-tools.org/en/stable/_images/a94d47553dcc19a827913dc5fc038378a197eb5806b237add44b240cc04e5f7f.png)](https://docs.scvi-tools.org/en/stable/_images/a94d47553dcc19a827913dc5fc038378a197eb5806b237add44b240cc04e5f7f.png) [![../../../\_images/a43ff087474897967cd875da9b29ff739f887b33a5467e7d565c84a17be6a000.png](https://docs.scvi-tools.org/en/stable/_images/a43ff087474897967cd875da9b29ff739f887b33a5467e7d565c84a17be6a000.png)](https://docs.scvi-tools.org/en/stable/_images/a43ff087474897967cd875da9b29ff739f887b33a5467e7d565c84a17be6a000.png)
