# Model hyperparameter tuning with scVI

> Source: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/use_cases/autotune_scvi.html

# Model hyperparameter tuning with scVI

Warning

`scvi.autotune` development is still in progress. The API is subject to change.

Finding an effective set of model hyperparameters (e.g. learning rate, number of hidden layers, etc.) is an important component in training a model as its performance can be highly dependent on these non-trainable parameters. Manually tuning a model often involves picking a set of hyperparameters to search over and then evaluating different configurations over a validation set for a desired metric. This process can be time consuming and can require some prior intuition about a model and dataset pair, which is not always feasible.

In this tutorial, we show how to use `scvi`’s [`autotune`](https://docs.scvi-tools.org/en/latest/api/user.html#model-hyperparameter-autotuning) module, which allows us to automatically find a good set of model hyperparameters using [Ray Tune](https://docs.ray.io/en/latest/tune/index.html). We will use `SCVI` and a subsample of the [heart cell atlas](https://www.heartcellatlas.org/#DataSources) for the task of batch correction, but the principles outlined here can be applied to any model and dataset. In particular, we will go through the following steps:

1.  Installing required packages

2.  Loading and preprocessing the dataset

3.  Defining the tuner and discovering hyperparameters

4.  Running the tuner

5.  Comparing latent spaces

6.  Optional: Monitoring progress with Tensorboard

7.  Optional: Tuning over integration metrics with `scib-metrics`

## Installing required packages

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

    import ray
    import scanpy as sc
    import scvi
    import seaborn as sns
    import torch
    from ray import tune
    from scvi import autotune

    os.environ["JAX_PLATFORMS"] = "cpu"
    os.environ["TUNE_DISABLE_STRICT_METRIC_CHECKING"] = "1"

    scvi.settings.seed = 0
    print("Last run with scvi-tools version:", scvi.__version__)

    Last run with scvi-tools version: 1.5.2

Note

You can modify `save_dir` below to change where the data files for this tutorial are saved.

    sc.set_figure_params(figsize=(6, 6), frameon=False)
    sns.set_theme()
    torch.set_float32_matmul_precision("high")
    save_dir = tempfile.TemporaryDirectory()
    scvi.settings.logging_dir = save_dir.name

    %config InlineBackend.print_figure_kwargs={"facecolor": "w"}
    %config InlineBackend.figure_format="retina"

## Loading and preprocessing the dataset

    adata = scvi.data.heart_cell_atlas_subsampled(save_path=save_dir.name)
    adata.layers["counts"] = adata.X.copy()  # preserve counts
    sc.pp.filter_genes(adata, min_counts=3)
    adata

    INFO     Downloading file at /tmp/tmpjlh6o4wk/hca_subsampled_20k.h5ad

    AnnData object with n_obs × n_vars = 18641 × 26469
        obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
        var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts'
        uns: 'cell_type_colors'
        layers: None (.X), 'counts'

The only preprocessing step we will perform in this case will be to subsample the dataset for 2000 highly variable genes using `scanpy` for faster model training.

    adata.layers["counts"] = adata.X.copy()  # preserve counts
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    adata.raw = adata  # freeze the state in `.raw`

    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=1200,
        subset=True,
        layer="counts",
        flavor="seurat_v3",
        batch_key="cell_source",
    )
    adata

    AnnData object with n_obs × n_vars = 18641 × 1200
        obs: 'NRP', 'age_group', 'cell_source', 'cell_type', 'donor', 'gender', 'n_counts', 'n_genes', 'percent_mito', 'percent_ribo', 'region', 'sample', 'scrublet_score', 'source', 'type', 'version', 'cell_states', 'Used'
        var: 'gene_ids-Harvard-Nuclei', 'feature_types-Harvard-Nuclei', 'gene_ids-Sanger-Nuclei', 'feature_types-Sanger-Nuclei', 'gene_ids-Sanger-Cells', 'feature_types-Sanger-Cells', 'gene_ids-Sanger-CD45', 'feature_types-Sanger-CD45', 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'highly_variable_nbatches', 'variances_norm'
        uns: 'cell_type_colors', 'log1p', 'hvg'
        layers: None (.X), 'counts'

## Defining the tuner and discovering hyperparameters

The first part of our workflow is the same as the standard `scvi-tools` workflow: we start with our desired model class, and we register our dataset with it using `setup_anndata`. All datasets must be registered prior to hyperparameter tuning. It important that batch_key and labels_key will be explicitly defined to use it scib-autotune (later on).

    model_cls = scvi.model.SCVI
    model_cls.setup_anndata(
        adata,
        layer="counts",
        labels_key="cell_type",
        batch_key="cell_source",
        categorical_covariate_keys=["donor"],
        continuous_covariate_keys=["percent_mito", "percent_ribo"],
    )

Our main entry point to the `autotune` module is the `ModelTuner` class, a wrapper around [`ray.tune.Tuner`](https://docs.ray.io/en/latest/tune/api_docs/execution.html#tuner) with additional functionality specific to `scvi-tools`. We can define a new `ModelTuner` by providing it with our model class.

`ModelTuner` will register all tunable hyperparameters in `SCVI` and all of them are accessible to tune starting version 1.2.0.

## Running the tuner

Now that we know what hyperparameters are available to us, we can define a search space using the [search space API](https://docs.ray.io/en/latest/tune/api/search_space.html) in `ray.tune`. For this tutorial, we choose a simple search space with two model hyperparameters and one training plan hyperparameter. These can all be combined into a single dictionary that we pass into the `fit` method.

    search_space = {
        "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
        "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
    }

There are a couple more arguments we should be aware of before fitting the tuner:

- `num_samples`: The total number of hyperparameter sets to sample from \`\`. This is the total number of models that will be trained.

  For example, if we set `num_samples=2`, based on the above search space, we might sample two models with the following hyperparameter configurations:

      model1 = {
          "n_hidden": 64,
          "n_layers": 1,
          "lr": 0.001,
      }
      model2 = {
          "n_hidden": 64,
          "n_layers": 3,
          "lr": 0.0001,
      }

- `max_epochs`: The maximum number of epochs to train each model for.

  Note: This does not mean that each model will be trained for `max_epochs`. Depending on the scheduler used, some trials are likely to be stopped early.

- `resources`: A dictionary of maximum resources to allocate for the whole experiment. This allows us to run concurrent trials on limited hardware.

Now, we can call `fit` on the tuner to start the hyperparameter sweep. This will return a `TuneAnalysis` dataclass, which will contain the best set of hyperparameters, as well as other information.

    ray.init(log_to_driver=False)

    results = autotune.run_autotune(
        model_cls,
        data=adata,
        mode="min",
        metrics="validation_loss",
        search_space=search_space,
        num_samples=5,
        resources={"cpu": 10, "gpu": 1},
        ignore_reinit_error=True,
    )

    INFO     Running autotune experiment scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7.

### Tune Status

|               |                     |
|---------------|---------------------|
| Current time: | 2026-12-07 08:38:39 |
| Running for:  | 00:03:38.06         |
| Memory:       | 143.6/377.2 GiB     |

### System Info

Using AsyncHyperBand: num_stopped=5
Bracket: Iter 64.000: -284.3884735107422 \| Iter 32.000: -282.0208282470703 \| Iter 16.000: -283.1697998046875 \| Iter 8.000: -287.6591491699219 \| Iter 4.000: -295.3075714111328 \| Iter 2.000: -311.5969696044922 \| Iter 1.000: -358.7673034667969
Logical resource usage: 10.0/64 CPUs, 1.0/1 GPUs (0.0/1.0 accelerator_type:RTX-6000)

### Trial Status

| Trial name           | status     | loc             | model_params/n_hidde n | model_params/n_layer s | train_params/max_epo chs | train_params/plan_kw args/lr | iter | total time (s) | validation_loss |
|----------------------|------------|-----------------|-----------------------:|-----------------------:|-------------------------:|-----------------------------:|-----:|---------------:|----------------:|
| \_trainable_738e03c7 | TERMINATED | 172.18.0.2:3288 |                    128 |                      1 |                      100 |                  0.000582248 |  100 |        45.7324 |         285.853 |
| \_trainable_ab6b565a | TERMINATED | 172.18.0.2:3401 |                    256 |                      3 |                      100 |                   0.00253497 |   64 |        35.9479 |         284.448 |
| \_trainable_dbaa014e | TERMINATED | 172.18.0.2:3475 |                    128 |                      2 |                      100 |                   0.00146047 |  100 |        50.1998 |         285.185 |
| \_trainable_c41c7dd3 | TERMINATED | 172.18.0.2:3549 |                     64 |                      2 |                      100 |                  0.000402269 |    1 |        1.51778 |         499.254 |
| \_trainable_7943760b | TERMINATED | 172.18.0.2:3618 |                    256 |                      3 |                      100 |                   0.00314606 |   64 |        35.3996 |         284.847 |

### Trial Progress

| Trial name           | checkpoint_dir_name | date                | done | hostname     | iterations_since_restore | node_ip    |  pid | time_since_restore | time_this_iter_s | time_total_s |  timestamp | training_iteration | trial_id | validation_loss |
|----------------------|---------------------|---------------------|------|--------------|-------------------------:|------------|-----:|-------------------:|-----------------:|-------------:|-----------:|-------------------:|----------|----------------:|
| \_trainable_738e03c7 |                     | 2026-12-07_08-35-56 | True | c32364ce61a8 |                      100 | 172.18.0.2 | 3288 |            45.7324 |         0.444836 |      45.7324 | 1796632556 |                100 | 738e03c7 |         285.853 |
| \_trainable_7943760b |                     | 2026-12-07_08-38-39 | True | c32364ce61a8 |                       64 | 172.18.0.2 | 3618 |            35.3996 |         0.518331 |      35.3996 | 1796632719 |                 64 | 7943760b |         284.847 |
| \_trainable_ab6b565a |                     | 2026-12-07_08-36-43 | True | c32364ce61a8 |                       64 | 172.18.0.2 | 3401 |            35.9479 |         0.576699 |      35.9479 | 1796632603 |                 64 | ab6b565a |         284.448 |
| \_trainable_c41c7dd3 |                     | 2026-12-07_08-37-54 | True | c32364ce61a8 |                        1 | 172.18.0.2 | 3549 |            1.51778 |          1.51778 |      1.51778 | 1796632674 |                  1 | c41c7dd3 |         499.254 |
| \_trainable_dbaa014e |                     | 2026-12-07_08-37-43 | True | c32364ce61a8 |                      100 | 172.18.0.2 | 3475 |            50.1998 |         0.484958 |      50.1998 | 1796632663 |                100 | dbaa014e |         285.185 |

    print(results.result_grid)

    ResultGrid<[
      Result(
        metrics={'validation_loss': 285.8534851074219},
        path='/tmp/tmpjlh6o4wk/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/_trainable_738e03c7_1_n_hidden=128,n_layers=1,max_epochs=100,lr=0.0006_2026-12-07_08-35-01',
        filesystem='local',
        checkpoint=None
      ),
      Result(
        metrics={'validation_loss': 284.44769287109375},
        path='/tmp/tmpjlh6o4wk/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/_trainable_ab6b565a_2_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0025_2026-12-07_08-35-10',
        filesystem='local',
        checkpoint=None
      ),
      Result(
        metrics={'validation_loss': 285.184814453125},
        path='/tmp/tmpjlh6o4wk/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/_trainable_dbaa014e_3_n_hidden=128,n_layers=2,max_epochs=100,lr=0.0015_2026-12-07_08-36-06',
        filesystem='local',
        checkpoint=None
      ),
      Result(
        metrics={'validation_loss': 499.2536315917969},
        path='/tmp/tmpjlh6o4wk/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/_trainable_c41c7dd3_4_n_hidden=64,n_layers=2,max_epochs=100,lr=0.0004_2026-12-07_08-36-52',
        filesystem='local',
        checkpoint=None
      ),
      Result(
        metrics={'validation_loss': 284.8472900390625},
        path='/tmp/tmpjlh6o4wk/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/scvi_8120d5f9-a00b-4f16-a230-6e659a29bff7/_trainable_7943760b_5_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0031_2026-12-07_08-37-52',
        filesystem='local',
        checkpoint=None
      )
    ]>

## Monitoring progress with Tensorboard

Ray by default plots the metrics and results into tensorboard. It can be accessed usually under http://localhost:6006/ once the optimization is done

## Tuning over integration metrics with `scib-metrics`

Starting SCVI-Tools v1.3 we are now able to hyperparameter tune for optimal scib-metrics of any choice. This is currently works only for SCVI and SCANVI models.

The idea in performing this is very much the same as before, we just need to select a metric that can be optimize from the pool of metrics that scib-metrics holds as seen in the following list: “Silhouette label”, “Silhouette batch/BRAS”, “Isolated labels”, “Leiden NMI”, “Leiden ARI”, “KMeans NMI”, “KMeans ARI”, “cLISI”, “iLISI”, “KBET”, “Graph connectivity”, “PCR comparison”, “Batch correction”, “Bio conservation”, “Total” The last 3 are the aggegative metrics that are average of the relevant group.

Those metrics are the columns names of the output result table of scib metrics. For all metrics, higher means better and range \[0..1\]. For more information about those metrics see the [scib-metric docs](https://scib-metrics.readthedocs.io/en/stable/)

Note that usually in order to compare bio conservation metrics we need to apply a semi supervised model. Also note that in order to save run time we select a random number of cells to calculate the scib metrics. The default is 100 but it can be changed with the parameter scib_subsample_rows, like in the following example: Here we apply the hyper parameter tuning for the same model in the previous example, while optimizing for global batch correction metric, see [here](https://scib.readthedocs.io/en/latest/api/scib.metrics.ilisi_graph.html))

    search_space_scib = {
        "model_params": {"n_hidden": tune.choice([64, 128, 256]), "n_layers": tune.choice([1, 2, 3])},
        "train_params": {"max_epochs": 100, "plan_kwargs": {"lr": tune.loguniform(1e-4, 1e-2)}},
    }

    results_scib = autotune.run_autotune(
        model_cls,
        data=adata,
        metrics="Batch correction",
        mode="max",
        search_space=search_space_scib,
        num_samples=2,
        seed=0,
        scheduler="asha",
        searcher="hyperopt",
        resources={"cpu": 20, "gpu": 0},
        scib_subsample_rows=10000,
        ignore_reinit_error=True,
        solver="randomized",
    )

    INFO     Running autotune experiment scvi_96ab31af-faff-4b20-9688-f9be9276d926.

### Tune Status

|               |                     |
|---------------|---------------------|
| Current time: | 2026-12-07 08:41:48 |
| Running for:  | 00:03:09.29         |
| Memory:       | 144.8/377.2 GiB     |

### System Info

Using AsyncHyperBand: num_stopped=0
Bracket: Iter 64.000: None \| Iter 32.000: None \| Iter 16.000: None \| Iter 8.000: None \| Iter 4.000: None \| Iter 2.000: None \| Iter 1.000: 0.5766162276268005
Logical resource usage: 20.0/64 CPUs, 0/1 GPUs (0.0/1.0 accelerator_type:RTX-6000)

### Trial Status

| Trial name           | status     | loc             | model_params/n_hidde n | model_params/n_layer s | train_params/max_epo chs | train_params/plan_kw args/lr | iter | total time (s) | Batch correction |
|----------------------|------------|-----------------|-----------------------:|-----------------------:|-------------------------:|-----------------------------:|-----:|---------------:|-----------------:|
| \_trainable_1252e949 | TERMINATED | 172.18.0.2:3728 |                    128 |                      1 |                      100 |                  0.000582248 |    1 |        160.717 |         0.524605 |
| \_trainable_61b78c9c | TERMINATED | 172.18.0.2:3840 |                    256 |                      3 |                      100 |                   0.00253497 |    1 |        170.708 |         0.628627 |

### Trial Progress

| Trial name           | Batch correction | checkpoint_dir_name | date                | done | experiment_tag                                     | hostname     | iterations_since_restore | node_ip    |  pid | time_since_restore | time_this_iter_s | time_total_s |  timestamp | training_iteration | trial_id |
|----------------------|-----------------:|---------------------|---------------------|------|----------------------------------------------------|--------------|-------------------------:|------------|-----:|-------------------:|-----------------:|-------------:|-----------:|-------------------:|----------|
| \_trainable_1252e949 |         0.524605 |                     | 2026-12-07_08-41-29 | True | 1_n_hidden=128,n_layers=1,max_epochs=100,lr=0.0006 | c32364ce61a8 |                        1 | 172.18.0.2 | 3728 |            160.717 |          160.717 |      160.717 | 1796632889 |                  1 | 1252e949 |
| \_trainable_61b78c9c |         0.628627 |                     | 2026-12-07_08-41-48 | True | 2_n_hidden=256,n_layers=3,max_epochs=100,lr=0.0025 | c32364ce61a8 |                        1 | 172.18.0.2 | 3840 |            170.708 |          170.708 |      170.708 | 1796632908 |                  1 | 61b78c9c |

The second run ended with a higher score. We can visualize the different UMAPs to see that indeed the 2nd choice gives a better integration for cell source than the other:

    model1 = scvi.model.SCVI(adata, n_hidden=128, n_layers=1)
    model1.train(max_epochs=100, plan_kwargs={"lr": 0.0005})
    adata.obsm["X_scVI1"] = model1.get_latent_representation()

    sc.pp.neighbors(adata, use_rep="X_scVI1")
    sc.tl.umap(adata, min_dist=0.3)
    sc.pl.umap(
        adata,
        color=["cell_type"],
        frameon=False,
    )
    sc.pl.umap(
        adata,
        color=["cell_source"],
        ncols=2,
        frameon=False,
    )

[![../../../\_images/bb48c2b08631347e46ef8f4e3f9c93cfdf2a0efa7d5d89a508615114ce1d68bc.png](https://docs.scvi-tools.org/en/stable/_images/bb48c2b08631347e46ef8f4e3f9c93cfdf2a0efa7d5d89a508615114ce1d68bc.png)](https://docs.scvi-tools.org/en/stable/_images/bb48c2b08631347e46ef8f4e3f9c93cfdf2a0efa7d5d89a508615114ce1d68bc.png) [![../../../\_images/caa954af874bcc7cc30557df239dc98a80fc67ac792d4473763baaa4e70ccece.png](https://docs.scvi-tools.org/en/stable/_images/caa954af874bcc7cc30557df239dc98a80fc67ac792d4473763baaa4e70ccece.png)](https://docs.scvi-tools.org/en/stable/_images/caa954af874bcc7cc30557df239dc98a80fc67ac792d4473763baaa4e70ccece.png)

    model2 = scvi.model.SCVI(adata, n_hidden=256, n_layers=3)
    model2.train(max_epochs=100, plan_kwargs={"lr": 0.0025})
    adata.obsm["X_scVI2"] = model2.get_latent_representation()

    sc.pp.neighbors(adata, use_rep="X_scVI2")
    sc.tl.umap(adata, min_dist=0.3)
    sc.pl.umap(
        adata,
        color=["cell_type"],
        frameon=False,
    )
    sc.pl.umap(
        adata,
        color=["cell_source"],
        ncols=2,
        frameon=False,
    )

[![../../../\_images/c6e5f86d4b8693bbe4276e806fc4da0258a0647c223a69912a4bd84a9e55ba49.png](https://docs.scvi-tools.org/en/stable/_images/c6e5f86d4b8693bbe4276e806fc4da0258a0647c223a69912a4bd84a9e55ba49.png)](https://docs.scvi-tools.org/en/stable/_images/c6e5f86d4b8693bbe4276e806fc4da0258a0647c223a69912a4bd84a9e55ba49.png) [![../../../\_images/950bd88a4940425142d2d301be73edff40297e0de9f4998097c3c537dd272f8e.png](https://docs.scvi-tools.org/en/stable/_images/950bd88a4940425142d2d301be73edff40297e0de9f4998097c3c537dd272f8e.png)](https://docs.scvi-tools.org/en/stable/_images/950bd88a4940425142d2d301be73edff40297e0de9f4998097c3c537dd272f8e.png)

    # Manual Check:
    from scib_metrics.benchmark import Benchmarker

    bm = Benchmarker(
        adata,
        batch_key="cell_source",
        label_key="cell_type",
        embedding_obsm_keys=["X_pca", "X_scVI1", "X_scVI2"],
        n_jobs=-1,
    )
    bm.benchmark()

    bm.plot_results_table(min_max_scale=False)

[![../../../\_images/dfdf7b1e809e51d270a4858f6db400d9d360cf1dd06b73ed050ea36a6bd367a5.png](https://docs.scvi-tools.org/en/stable/_images/dfdf7b1e809e51d270a4858f6db400d9d360cf1dd06b73ed050ea36a6bd367a5.png)](https://docs.scvi-tools.org/en/stable/_images/dfdf7b1e809e51d270a4858f6db400d9d360cf1dd06b73ed050ea36a6bd367a5.png)

    <plottable.table.Table at 0x72faf80e4050>
