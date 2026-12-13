# VIVS: identifying genes that depend on the cellular niche

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/VIVS_niche_gene_selection.html

# VIVS: identifying genes that depend on the cellular niche

This tutorial demonstrates [VIVS](https://doi.org/10.1186/s13059-024-03419-z) \[[Boyeau *et al.*, 2024](https://docs.scvi-tools.org/en/stable/references.html#id16 "Pierre Boyeau, Stephen Bates, Can Ergen, Michael I Jordan, and Nir Yosef. Vi-vs: calibrated identification of feature dependencies in single-cell multiomics. Genome Biology, 2024. doi:10.1186/s13059-024-03419-z.")\], a conditional randomization test (CRT) that identifies which genes in a cell’s expression profile are conditionally dependent on an external response of interest. VIVS learns (or reuses) a deep generative model of gene expression as a calibrated “knockoff” sampler, then tests whether an importance-score network can predict the response `Y` from the *true* expression better than from *knockoff* draws, yielding FDR-controlled p-values per gene (and, via a hierarchical extension, per gene cluster at several resolutions).

Here, `Y` is a niche-composition vector we compute directly from spatial coordinates (the cell-type composition of each cell’s spatial neighborhood), and the knockoff sampler is a plain [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") model trained on the raw counts — VIVS works with any generative model whose module is a `scvi.module.VAE` subclass (see [VIVS](https://docs.scvi-tools.org/en/stable/user_guide/models/vivs.html) for the full compatibility table), not just spatially-aware ones.

    import os
    import tempfile

    import numpy as np
    import pandas as pd
    import scanpy as sc
    import scvi
    from scvi.external import VIVS
    from scvi.external.vivs import plot_hier_importance
    from sklearn.neighbors import NearestNeighbors

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.0.post1

## Data loading

In this tutorial we load a human breast cancer section, generated with [10X Xenium](https://www.nature.com/articles/s41467-023-43458-x). The cell segmentation originally performed on this data resulted in many erroneously assigned transcripts and therefore re-segmented the cells using the [ProSeg](https://www.biorxiv.org/content/10.1101/2024.04.25.591218v1) algorithm, which is a scalable algorithm for transcriptome-informed segmentation.

    save_dir = tempfile.TemporaryDirectory()

    adata_path = os.path.join(save_dir.name, "adata_for_tuto_s1.h5ad")
    adata = sc.read(
        adata_path,
        backup_url="https://exampledata.scverse.org/scvi-tools/adata_for_tuto_s1.h5ad",
    )
    adata

    AnnData object with n_obs × n_vars = 117305 × 313
        obs: 'sample', 'x', 'y', 'z', 'observed_x', 'observed_y', 'observed_z', 'fov', 'n_counts', 'index', 'cell_type'
        var: 'mt'
        uns: '_scvi_manager_uuid', '_scvi_uuid', 'log1p', 'pca'
        obsm: 'X_pca', 'X_scANVI', 'spatial'
        varm: 'PCs'
        layers: 'counts', 'counts_log1p', 'counts_wo_bg', 'min_max_scaled', 'min_max_scaled_raw', None (.X)

## Compute the niche composition

VIVS needs a response `Y` to test gene expression against — here, for every cell, the cell-type composition of its `k`-nearest spatial neighbors (\\k=20\\), restricted to neighbors on the same slide (`sample`), since spatial coordinates aren’t comparable across independent sections. This is a plain k-NN + one-hot-average computation, with no dependency on any particular generative model.

    def compute_niche_composition(
        adata,
        k_nn: int = 20,
        sample_key: str = "sample",
        labels_key: str = "cell_type",
        cell_coordinates_key: str = "spatial",
        niche_composition_key: str = "niche_composition",
    ) -> None:
        """Compute, for every cell, the cell-type composition of its k-nearest spatial neighbors."""
        cell_types = adata.obs[labels_key].astype("category")
        one_hot = pd.get_dummies(cell_types).values.astype(np.float32)
        niche_composition = np.zeros((adata.n_obs, one_hot.shape[1]), dtype=np.float32)

        for sample in adata.obs[sample_key].unique():
            mask = (adata.obs[sample_key] == sample).values
            coords = adata.obsm[cell_coordinates_key][mask]
            n_neighbors = min(k_nn + 1, mask.sum())
            _, indices = NearestNeighbors(n_neighbors=n_neighbors).fit(coords).kneighbors(coords)
            # indices[:, 0] is always the cell itself; average over the remaining neighbors
            niche_composition[mask] = one_hot[mask][indices[:, 1:]].mean(axis=1)

        adata.obsm[niche_composition_key] = niche_composition

    compute_niche_composition(adata, k_nn=20)

## Train a plain SCVI model

We register the `adata` and train a plain [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") model to convergence. Its trained module will be reused below as VIVS’s knockoff sampler, so VIVS itself will skip fitting its own generative VAE (phase 1) and go directly to testing `niche_composition` dependence (phase 2).

    scvi.model.SCVI.setup_anndata(
        adata,
        layer="counts",  # adata layer that contains the raw counts
        batch_key="sample",  # column in adata.obs that contains the batch covariate
    )

    scvi_model = scvi.model.SCVI(adata)
    scvi_model.train(
        max_epochs=200,
        early_stopping=True,
        check_val_every_n_epoch=1,
        batch_size=512,
        plan_kwargs={
            "lr": 5e-4,
        },
    )

## Test niche-composition dependence with VIVS

We register the same `adata` for VIVS, with `y_obsm_key="niche_composition"` as the response `Y` whose dependence on gene expression `X` we want to test. Passing `x_model=scvi_model` tells VIVS to reuse the already-trained SCVI module (frozen) as its knockoff sampler, instead of fitting a new generative VAE — VIVS’s `.train()` call then only fits the importance-score network for `Y | X`.

    VIVS.setup_anndata(
        adata,
        y_obsm_key="niche_composition",  # cell-type composition of each cell's spatial neighborhood
        layer="counts",  # same raw-count layer used to train SCVI
        batch_key="sample",  # column in adata.obs that contains the batch covariate
    )

    vivs_model = VIVS(adata, x_model=scvi_model)
    vivs_model.train(max_epochs=200)

    INFO     Generating sequential column names

## Hierarchical gene importance

`get_hier_importance` clusters genes by decoder-scale correlation at several resolutions, then re-runs the conditional randomization test with group-level knockoff substitution at each resolution, giving FDR-controlled p-values both for individual genes and for coarser gene clusters. Passing `n_clusters_list=[50, 100, 200]` tests three resolutions in addition to the finest (per-gene) one.

    res = vivs_model.get_hier_importance(
        n_clusters_list=[50, 100, 200], batch_size=8192, n_mc_samples=100
    )
    res

![](data:image/svg+xml;base64,PHN2ZyBzdHlsZT0icG9zaXRpb246IGFic29sdXRlOyB3aWR0aDogMDsgaGVpZ2h0OiAwOyBvdmVyZmxvdzogaGlkZGVuIj4KPGRlZnM+CjxzeW1ib2wgaWQ9Imljb24tZGF0YWJhc2UiIHZpZXdib3g9IjAgMCAzMiAzMiI+CjxwYXRoIGQ9Ik0xNiAwYy04LjgzNyAwLTE2IDIuMjM5LTE2IDV2NGMwIDIuNzYxIDcuMTYzIDUgMTYgNXMxNi0yLjIzOSAxNi01di00YzAtMi43NjEtNy4xNjMtNS0xNi01eiI+PC9wYXRoPgo8cGF0aCBkPSJNMTYgMTdjLTguODM3IDAtMTYtMi4yMzktMTYtNXY2YzAgMi43NjEgNy4xNjMgNSAxNiA1czE2LTIuMjM5IDE2LTV2LTZjMCAyLjc2MS03LjE2MyA1LTE2IDV6Ij48L3BhdGg+CjxwYXRoIGQ9Ik0xNiAyNmMtOC44MzcgMC0xNi0yLjIzOS0xNi01djZjMCAyLjc2MSA3LjE2MyA1IDE2IDVzMTYtMi4yMzkgMTYtNXYtNmMwIDIuNzYxLTcuMTYzIDUtMTYgNXoiPjwvcGF0aD4KPC9zeW1ib2w+CjxzeW1ib2wgaWQ9Imljb24tZmlsZS10ZXh0MiIgdmlld2JveD0iMCAwIDMyIDMyIj4KPHBhdGggZD0iTTI4LjY4MSA3LjE1OWMtMC42OTQtMC45NDctMS42NjItMi4wNTMtMi43MjQtMy4xMTZzLTIuMTY5LTIuMDMwLTMuMTE2LTIuNzI0Yy0xLjYxMi0xLjE4Mi0yLjM5My0xLjMxOS0yLjg0MS0xLjMxOWgtMTUuNWMtMS4zNzggMC0yLjUgMS4xMjEtMi41IDIuNXYyN2MwIDEuMzc4IDEuMTIyIDIuNSAyLjUgMi41aDIzYzEuMzc4IDAgMi41LTEuMTIyIDIuNS0yLjV2LTE5LjVjMC0wLjQ0OC0wLjEzNy0xLjIzLTEuMzE5LTIuODQxek0yNC41NDMgNS40NTdjMC45NTkgMC45NTkgMS43MTIgMS44MjUgMi4yNjggMi41NDNoLTQuODExdi00LjgxMWMwLjcxOCAwLjU1NiAxLjU4NCAxLjMwOSAyLjU0MyAyLjI2OHpNMjggMjkuNWMwIDAuMjcxLTAuMjI5IDAuNS0wLjUgMC41aC0yM2MtMC4yNzEgMC0wLjUtMC4yMjktMC41LTAuNXYtMjdjMC0wLjI3MSAwLjIyOS0wLjUgMC41LTAuNSAwIDAgMTUuNDk5LTAgMTUuNSAwdjdjMCAwLjU1MiAwLjQ0OCAxIDEgMWg3djE5LjV6Ij48L3BhdGg+CjxwYXRoIGQ9Ik0yMyAyNmgtMTRjLTAuNTUyIDAtMS0wLjQ0OC0xLTFzMC40NDgtMSAxLTFoMTRjMC41NTIgMCAxIDAuNDQ4IDEgMXMtMC40NDggMS0xIDF6Ij48L3BhdGg+CjxwYXRoIGQ9Ik0yMyAyMmgtMTRjLTAuNTUyIDAtMS0wLjQ0OC0xLTFzMC40NDgtMSAxLTFoMTRjMC41NTIgMCAxIDAuNDQ4IDEgMXMtMC40NDggMS0xIDF6Ij48L3BhdGg+CjxwYXRoIGQ9Ik0yMyAxOGgtMTRjLTAuNTUyIDAtMS0wLjQ0OC0xLTFzMC40NDgtMSAxLTFoMTRjMC41NTIgMCAxIDAuNDQ4IDEgMXMtMC40NDggMS0xIDF6Ij48L3BhdGg+Cjwvc3ltYm9sPgo8L2RlZnM+Cjwvc3ZnPg==)

``` xr-text-repr-fallback
<xarray.Dataset> Size: 368kB
Dimensions:             (gene_name: 313, feature: 18, resolution: 4)
Coordinates:
  * gene_name           (gene_name) object 3kB 'NCAM1' 'KLRF1' ... 'ADAM9'
  * feature             (feature) int64 144B 0 1 2 3 4 5 6 ... 12 13 14 15 16 17
  * resolution          (resolution) int64 32B 50 100 200 313
    resolution_idx      (resolution) int64 32B 0 1 2 3
Data variables:
    pval                (resolution, gene_name, feature) float64 180kB 0.1782...
    padj                (resolution, gene_name, feature) float64 180kB 0.3564...
    cluster_assignment  (resolution, gene_name) int32 5kB 0 0 0 1 ... 85 284 3
```

xarray.Dataset

- Dimensions:
  - gene_name: 313
  - feature: 18
  - resolution: 4
- Coordinates: (4)
  - gene_name(gene_name)object'NCAM1' 'KLRF1' ... 'TCIM' 'ADAM9'<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array(['NCAM1', 'KLRF1', 'GNLY', ..., 'CTTN', 'TCIM', 'ADAM9'],
              shape=(313,), dtype=object)

  - feature(feature)int640 1 2 3 4 5 6 ... 12 13 14 15 16 17<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16, 17])

  - resolution(resolution)int6450 100 200 313<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([ 50, 100, 200, 313])

  - resolution_idx(resolution)int640 1 2 3<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([0, 1, 2, 3])
- Data variables: (3)
  - pval(resolution, gene_name, feature)float640.1782 0.0396 0.0198 ... 1.0 1.0<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([[[0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                ...,
                [0.56435644, 0.02970297, 0.01980198, ..., 0.00990099,
                 0.00990099, 0.99009901],
                [0.56435644, 0.02970297, 0.01980198, ..., 0.00990099,
                 0.00990099, 0.99009901],
                [0.04950495, 0.6039604 , 0.11881188, ..., 0.00990099,
                 0.00990099, 1.        ]],

               [[0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.17821782, 0.03960396, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
        ...
                [0.67326733, 0.63366337, 0.42574257, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.14851485, 0.14851485, 0.01980198, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.04950495, 0.61386139, 0.10891089, ..., 0.00990099,
                 0.00990099, 1.        ]],

               [[0.11881188, 0.11881188, 0.06930693, ..., 1.        ,
                 1.        , 1.        ],
                [0.15841584, 0.24752475, 0.77227723, ..., 1.        ,
                 1.        , 1.        ],
                [0.86138614, 0.06930693, 0.04950495, ..., 1.        ,
                 1.        , 1.        ],
                ...,
                [0.64356436, 0.65346535, 0.44554455, ..., 1.        ,
                 1.        , 1.        ],
                [0.14851485, 0.14851485, 0.01980198, ..., 1.        ,
                 1.        , 1.        ],
                [0.04950495, 0.61386139, 0.10891089, ..., 1.        ,
                 1.        , 1.        ]]], shape=(4, 313, 18))

  - padj(resolution, gene_name, feature)float640.3564 0.0861 0.05501 ... 1.0 1.0<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([[[0.35643564, 0.08609557, 0.0550055 , ..., 0.01031353,
                 0.00990099, 1.        ],
                [0.35643564, 0.08609557, 0.0550055 , ..., 0.01031353,
                 0.00990099, 1.        ],
                [0.35643564, 0.08609557, 0.0550055 , ..., 0.01031353,
                 0.00990099, 1.        ],
                ...,
                [0.6718529 , 0.07425743, 0.0550055 , ..., 0.01031353,
                 0.00990099, 1.        ],
                [0.6718529 , 0.07425743, 0.0550055 , ..., 0.01031353,
                 0.00990099, 1.        ],
                [0.13751375, 0.66724064, 0.19163207, ..., 0.01031353,
                 0.00990099, 1.        ]],

               [[0.38743005, 0.110011  , 0.07920792, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.38743005, 0.110011  , 0.07920792, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.38743005, 0.110011  , 0.07920792, ..., 0.00990099,
                 0.00990099, 1.        ],
        ...
                [0.81537566, 0.80721448, 0.62609202, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.45696877, 0.35786711, 0.12775471, ..., 0.00990099,
                 0.00990099, 1.        ],
                [0.29120559, 0.79722258, 0.32032615, ..., 0.00990099,
                 0.00990099, 1.        ]],

               [[0.4427157 , 0.37563756, 0.33373953, ..., 1.        ,
                 1.        , 1.        ],
                [0.49093226, 0.5300938 , 0.8789919 , ..., 1.        ,
                 1.        , 1.        ],
                [0.96364972, 0.30129263, 0.3038245 , ..., 1.        ,
                 1.        , 1.        ],
                ...,
                [0.85354086, 0.82807552, 0.68027047, ..., 1.        ,
                 1.        , 1.        ],
                [0.4842203 , 0.42259226, 0.23838538, ..., 1.        ,
                 1.        , 1.        ],
                [0.3368489 , 0.80392725, 0.39638499, ..., 1.        ,
                 1.        , 1.        ]]], shape=(4, 313, 18))

  - cluster_assignment(resolution, gene_name)int320 0 0 1 1 1 ... 256 93 111 85 284 3<img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWZpbGUtdGV4dDIiPjx1c2UgeGxpbms6aHJlZj0iI2ljb24tZmlsZS10ZXh0MiI+PC91c2U+PC9zdmc+" class="icon xr-icon-file-text2" /><img src="data:image/svg+xml;base64,PHN2ZyBjbGFzcz0iaWNvbiB4ci1pY29uLWRhdGFiYXNlIj48dXNlIHhsaW5rOmhyZWY9IiNpY29uLWRhdGFiYXNlIj48L3VzZT48L3N2Zz4=" class="icon xr-icon-database" />

    <!-- -->

        array([[  0,   0,   0, ...,  48,  48,  49],
               [  0,   0,   0, ...,  97,  97,  99],
               [  0,   0,   0, ..., 196, 197, 199],
               [207, 163, 134, ...,  85, 284,   3]], shape=(4, 313), dtype=int32)

## Visualizing results

`plot_hier_importance` renders the multi-resolution results as a significance dendrogram: genes/clusters found significant (BH-adjusted p-value below `significance_threshold`) at the coarsest resolution are shown, colored by significance, across all tested resolutions.

    plot_hier_importance(res, theme_kwargs={"figure_size": (15, 3)})

[![../../../\_images/7b3ac16d5627c007049a6a89e80e07f01ce0419435e0df90a1e09b8a58b35776.png](https://docs.scvi-tools.org/en/stable/_images/7b3ac16d5627c007049a6a89e80e07f01ce0419435e0df90a1e09b8a58b35776.png)](https://docs.scvi-tools.org/en/stable/_images/7b3ac16d5627c007049a6a89e80e07f01ce0419435e0df90a1e09b8a58b35776.png)

    # p-values on the held-out validation split (the default -- see `get_importance`'s docstring)
    vivs_model_res = vivs_model.get_importance(indices=vivs_model.validation_indices, n_mc_samples=200)
    pvalues = vivs_model_res["pvalues"][:, 0]

    INFO     Generating sequential column names

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.hist(pvalues, bins=20, range=(0, 1), density=True, alpha=0.8)
    ax.axhline(1.0, color="black", linestyle="--", linewidth=1)
    ax.set_xlabel("p-value")
    ax.set_ylabel("density")
    ax.set_title("VIVS model: p-value histogram")
    ax.legend()
    fig.tight_layout()
    fig

![../../../\_images/e8ae5535d5f216631c48533276f13d60f031553e0180c6c365f9e306284ddbe0.png](https://docs.scvi-tools.org/en/stable/_images/e8ae5535d5f216631c48533276f13d60f031553e0180c6c365f9e306284ddbe0.png)

## Interpretation and next steps

A gene (or gene cluster) called significant at a given resolution means the CRT rejected the null hypothesis that gene expression is conditionally independent of the niche composition `Y`, at the chosen FDR level, when knockoffs are drawn from SCVI’s generative model — i.e. that gene’s expression carries information about the surrounding niche beyond what is already explained by every other gene. Coarser resolutions (larger gene clusters) aggregate evidence across correlated genes and tend to have more power to detect weaker, distributed niche effects, while the finest (per-gene) resolution pinpoints individual genes.

For a per-cell rather than per-dataset view of which cells drive a given gene’s (or gene cluster’s) importance score, see [`get_cell_scores()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VIVS.html#scvi.external.VIVS.get_cell_scores "scvi.external.VIVS.get_cell_scores"), which returns unsummed, per-cell importance scores for a chosen set of genes and responses.

## Sanity check: is VIVS calibrated on this data?

Ground truth is unknown for `niche_composition` on real data, so the significant genes found above cannot be directly checked against a known answer. To still validate that VIVS’s p-values are calibrated *on this dataset* (same cell count, same expression noise, same batch structure), we build a **semi-synthetic response**: a nonlinear function of a handful of “true” genes’ own expression, plus Gaussian noise. Genes not among these “true” genes are, by construction, conditionally independent of the response given the rest of the transcriptome — so under a well-calibrated CRT, their p-values (computed on the held-out validation split) should look ~`Uniform(0, 1)`, while the true genes’ p-values should be very small.

This reuses the already-trained `scvi_model` as the knockoff sampler (as above), so only a new importance-score net needs to be fit.

    N_TRUE_GENES = 5
    rng = np.random.default_rng(0)

    true_gene_idx = rng.choice(adata.n_vars, size=N_TRUE_GENES, replace=False)
    x_true = adata.layers["counts_log1p"][:, true_gene_idx]
    if hasattr(x_true, "todense"):
        x_true = np.asarray(x_true.todense())
    x_true = x_true - x_true.mean(0, keepdims=True)

    # nonlinear (quadratic) combination of the true genes, corrupted by Gaussian noise
    y_synthetic = (x_true**2).sum(1, keepdims=True)
    y_synthetic = y_synthetic + rng.normal(scale=y_synthetic.std() * 0.5, size=y_synthetic.shape)
    adata.obsm["synthetic_niche"] = y_synthetic.astype(np.float32)

    print("true genes:", adata.var_names[true_gene_idx].tolist())

    true genes: ['MPO', 'KIT', 'CTSG', 'DNAAF1', 'SLAMF1']

    VIVS.setup_anndata(
        adata,
        y_obsm_key="synthetic_niche",
        layer="counts",
        batch_key="sample",
    )

    calibration_model = VIVS(adata, x_model=scvi_model)
    calibration_model.train(max_epochs=200)

    INFO     Generating sequential column names

    # p-values on the held-out validation split (the default -- see `get_importance`'s docstring)
    calib_res = calibration_model.get_importance(
        indices=calibration_model.validation_indices, n_mc_samples=200
    )
    pvalues = calib_res["pvalues"][:, 0]

    is_true_gene = np.isin(np.arange(adata.n_vars), true_gene_idx)
    null_pvalues = pvalues[~is_true_gene]
    print(f"null p-values: mean={null_pvalues.mean():.3f} (should be close to 0.5 if calibrated)")
    print("true-gene p-values:", pvalues[is_true_gene])

    null p-values: mean=0.528 (should be close to 0.5 if calibrated)
    true-gene p-values: [0.00497512 0.00497512 0.00497512 0.00497512 0.00497512]

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.hist(null_pvalues, bins=20, range=(0, 1), density=True, alpha=0.8)
    ax.axhline(1.0, color="black", linestyle="--", linewidth=1, label="Uniform(0, 1)")
    ax.set_xlabel("p-value")
    ax.set_ylabel("density")
    ax.set_title("VIVS calibration: null-gene p-value histogram")
    ax.legend()
    fig.tight_layout()
    fig

![../../../\_images/13e0b460080654dcdd867caf62bc2d5634ec59582fa7cbe533215eef7ba9b5b6.png](https://docs.scvi-tools.org/en/stable/_images/13e0b460080654dcdd867caf62bc2d5634ec59582fa7cbe533215eef7ba9b5b6.png)
