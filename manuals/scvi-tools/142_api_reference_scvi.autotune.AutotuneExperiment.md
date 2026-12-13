# scvi.autotune.AutotuneExperiment

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html

# scvi.autotune.AutotuneExperiment

class scvi.autotune.AutotuneExperiment(*model_cls*, *data*, *metrics*, *mode*, *search_space*, *num_samples*, *scheduler='asha'*, *searcher='hyperopt'*, *seed=None*, *resources=None*, *experiment_name=None*, *logging_dir=None*, *save_checkpoints=False*, *scheduler_kwargs=None*, *searcher_kwargs=None*, *scib_stage='train_end'*, *scib_subsample_rows=5000*, *scib_indices_list=None*, *n_jobs=1*, *solver='arpack'*, *mudata_file_name='mydata.h5mu'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L287-L824)
Track hyperparameter tuning experiments.

Parameters:
**model_cls** [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Model class on which to tune hyperparameters. Must implement a constructor and a `train` method.

**data** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") or [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") that has been set up with `model_cls` or a [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)").

**metrics** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
Either a single metric or a list of metrics to track during the experiment. If a list is provided, the primary metric will be the first element in the list.

**mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'min'`, `'max'`\]
Optimization mode for the primary metric. One of `"min"` or `"max"`.

**search_space** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'model_params'`, `'train_params'`\], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]\]\]
Dictionary of hyperparameter names and their respective search spaces. See the [API](https://docs.ray.io/en/latest/tune/api/search_space.html) for available search specifications. Must only contain the following top-level keys:

- `"model_params"`: parameters to pass to the model constructor.

- `"train_params"`: parameters to pass to the model’s `train` method.

Passed into [`Tuner`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.Tuner.html#ray.tune.Tuner "(in Ray)") as `param_space`.

**num_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Total number of hyperparameter configurations to sample from the search space. Passed into [`TuneConfig`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.TuneConfig.html#ray.tune.TuneConfig "(in Ray)").

**scheduler** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'asha'`, `'hyperband'`, `'median'`, `'fifo'`\] (default: `'asha'`)
Ray Tune scheduler to use. One of the following:

- `"asha"`: [`AsyncHyperBandScheduler`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.schedulers.AsyncHyperBandScheduler.html#ray.tune.schedulers.AsyncHyperBandScheduler "(in Ray)")

- `"hyperband"`: [`HyperBandScheduler`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.schedulers.HyperBandScheduler.html#ray.tune.schedulers.HyperBandScheduler "(in Ray)")

- `"median"`: [`MedianStoppingRule`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.schedulers.MedianStoppingRule.html#ray.tune.schedulers.MedianStoppingRule "(in Ray)")

- `"fifo"`: [`FIFOScheduler`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.schedulers.FIFOScheduler.html#ray.tune.schedulers.FIFOScheduler "(in Ray)")

Configured with reasonable defaults, which can be overridden with `scheduler_kwargs`.

**searcher** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'hyperopt'`, `'random'`\] (default: `'hyperopt'`)
Ray Tune search algorithm to use. One of the following:

- `"hyperopt"`: [`HyperOptSearch`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.search.hyperopt.HyperOptSearch.html#ray.tune.search.hyperopt.HyperOptSearch "(in Ray)")

- `"random"`: [`BasicVariantGenerator`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.search.basic_variant.BasicVariantGenerator.html#ray.tune.search.basic_variant.BasicVariantGenerator "(in Ray)")

Configured with reasonable defaults, which can be overridden with `searcher_kwargs`.

**seed** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Random seed to use for the experiment. Propagated to `scvi.settings.seed` and search algorithms. If not provided, defaults to `scvi.settings.seed`.

**resources** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'cpu'`, `'gpu'`, `'memory'`\], [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary of resources to allocate per trial in the experiment. Available keys include:

- `"cpu"`: number of CPU cores

- `"gpu"`: number of GPUs

- `"memory"`: amount of memory

Passed into [`with_resources()`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.with_resources.html#ray.tune.with_resources "(in Ray)").

**experiment_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name of the experiment, used for logging purposes. Defaults to a unique ID.

**logging_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Base directory to store experiment logs. Defaults to [`logging_dir`](https://docs.scvi-tools.org/en/stable/api/reference/scvi._settings.ScviConfig.html#scvi._settings.ScviConfig.logging_dir "scvi._settings.ScviConfig.logging_dir").

**save_checkpoints** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, checkpoints will be saved and reported to Ray. Default False.

**scheduler_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments to pass to the scheduler.

**searcher_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments to pass to the search algorithm.

**scib_stage** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'train_end'`)
Used when performing scib-metrics tune, select whether to perform on validation (default) or training end.

**scib_subsample_rows** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `5000`)
Used when performing scib-metrics tune, select the number of rows to subsample (100 default). This is important to save computation time

**scib_indices_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
If not empty will be used to select the indices to calc the scib metric on, otherwise will use the random indices selection in size of scib_subsample_rows

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of jobs to use for parallelization of neighbor search.

**solver** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'arpack'`)
SVD solver to use during PCA. It can help stability issues. Choose from: “arpack”, “randomized” or “auto”

**mudata_file_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'mydata.h5mu'`)
name of the mudata file. can be a full path, but will not create folders

Notes

Lifecycle: beta

See also

[`run_autotune()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.run_autotune.html#scvi.autotune.run_autotune "scvi.autotune.run_autotune")

## Attributes table

|                                                                                                                                             |                                                               |
|---------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| [`data`](#scvi.autotune.AutotuneExperiment.data "scvi.autotune.AutotuneExperiment.data")                                                    | Data on which to tune hyperparameters.                        |
| [`experiment_name`](#scvi.autotune.AutotuneExperiment.experiment_name "scvi.autotune.AutotuneExperiment.experiment_name")                   | Name of the experiment.                                       |
| [`id`](#scvi.autotune.AutotuneExperiment.id "scvi.autotune.AutotuneExperiment.id")                                                          | Unique identifier for the experiment.                         |
| [`logging_dir`](#scvi.autotune.AutotuneExperiment.logging_dir "scvi.autotune.AutotuneExperiment.logging_dir")                               | Base directory to store experiment logs.                      |
| [`metrics`](#scvi.autotune.AutotuneExperiment.metrics "scvi.autotune.AutotuneExperiment.metrics")                                           | Metrics to track during the experiment.                       |
| [`metrics_callback`](#scvi.autotune.AutotuneExperiment.metrics_callback "scvi.autotune.AutotuneExperiment.metrics_callback")                |                                                               |
| [`mode`](#scvi.autotune.AutotuneExperiment.mode "scvi.autotune.AutotuneExperiment.mode")                                                    | Optimization mode for the primary metric.                     |
| [`model_cls`](#scvi.autotune.AutotuneExperiment.model_cls "scvi.autotune.AutotuneExperiment.model_cls")                                     | Model class on which to tune hyperparameters.                 |
| [`num_samples`](#scvi.autotune.AutotuneExperiment.num_samples "scvi.autotune.AutotuneExperiment.num_samples")                               | Total number of hyperparameter configurations to sample.      |
| [`resources`](#scvi.autotune.AutotuneExperiment.resources "scvi.autotune.AutotuneExperiment.resources")                                     | Resources to allocate per trial in the experiment.            |
| [`result_grid`](#scvi.autotune.AutotuneExperiment.result_grid "scvi.autotune.AutotuneExperiment.result_grid")                               | Result grid for the experiment.                               |
| [`scheduler`](#scvi.autotune.AutotuneExperiment.scheduler "scvi.autotune.AutotuneExperiment.scheduler")                                     | Ray Tune scheduler to use.                                    |
| [`scheduler_kwargs`](#scvi.autotune.AutotuneExperiment.scheduler_kwargs "scvi.autotune.AutotuneExperiment.scheduler_kwargs")                | Additional keyword arguments to pass to the scheduler.        |
| [`scib_metrics_callback`](#scvi.autotune.AutotuneExperiment.scib_metrics_callback "scvi.autotune.AutotuneExperiment.scib_metrics_callback") |                                                               |
| [`search_space`](#scvi.autotune.AutotuneExperiment.search_space "scvi.autotune.AutotuneExperiment.search_space")                            | Search space for hyperparameters.                             |
| [`searcher`](#scvi.autotune.AutotuneExperiment.searcher "scvi.autotune.AutotuneExperiment.searcher")                                        | Ray Tune search algorithm to use.                             |
| [`searcher_kwargs`](#scvi.autotune.AutotuneExperiment.searcher_kwargs "scvi.autotune.AutotuneExperiment.searcher_kwargs")                   | Additional keyword arguments to pass to the search algorithm. |
| [`seed`](#scvi.autotune.AutotuneExperiment.seed "scvi.autotune.AutotuneExperiment.seed")                                                    | Random seed to use for the experiment.                        |
| [`setup_method_args`](#scvi.autotune.AutotuneExperiment.setup_method_args "scvi.autotune.AutotuneExperiment.setup_method_args")             | Keyword arguments for the setup method.                       |
| [`setup_method_name`](#scvi.autotune.AutotuneExperiment.setup_method_name "scvi.autotune.AutotuneExperiment.setup_method_name")             | Either `"setup_anndata"` or `"setup_mudata"`.                 |

## Methods table

|                                                                                                                        |                                                                                                                                       |
|------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| [`get_logger`](#scvi.autotune.AutotuneExperiment.get_logger "scvi.autotune.AutotuneExperiment.get_logger")(trial_name) | Configure TensorBoard logger for a trial in this experiment.                                                                          |
| [`get_tuner`](#scvi.autotune.AutotuneExperiment.get_tuner "scvi.autotune.AutotuneExperiment.get_tuner")()              | Configure a [`Tuner`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.Tuner.html#ray.tune.Tuner "(in Ray)") from this experiment. |

## Attributes

AutotuneExperiment.data[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L462-L480)
Data on which to tune hyperparameters.

<!-- -->

AutotuneExperiment.experiment_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L707-L724)
Name of the experiment.

<!-- -->

AutotuneExperiment.id[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L442-L449)
Unique identifier for the experiment.

<!-- -->

AutotuneExperiment.logging_dir[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L726-L741)
Base directory to store experiment logs.

<!-- -->

AutotuneExperiment.metrics[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L496-L515)
Metrics to track during the experiment.

<!-- -->

AutotuneExperiment.metrics_callback[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L743-L758)

<!-- -->

AutotuneExperiment.mode[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L517-L530)
Optimization mode for the primary metric.

<!-- -->

AutotuneExperiment.model_cls[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L451-L460)
Model class on which to tune hyperparameters.

<!-- -->

AutotuneExperiment.num_samples[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L556-L569)
Total number of hyperparameter configurations to sample.

<!-- -->

AutotuneExperiment.resources[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L692-L705)
Resources to allocate per trial in the experiment.

<!-- -->

AutotuneExperiment.result_grid[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L782-L793)
Result grid for the experiment.

<!-- -->

AutotuneExperiment.scheduler[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L571-L610)
Ray Tune scheduler to use.

<!-- -->

AutotuneExperiment.scheduler_kwargs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L612-L625)
Additional keyword arguments to pass to the scheduler.

<!-- -->

AutotuneExperiment.scib_metrics_callback[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L760-L780)

<!-- -->

AutotuneExperiment.search_space[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L532-L554)
Search space for hyperparameters.

<!-- -->

AutotuneExperiment.searcher[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L627-L658)
Ray Tune search algorithm to use.

<!-- -->

AutotuneExperiment.searcher_kwargs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L660-L673)
Additional keyword arguments to pass to the search algorithm.

<!-- -->

AutotuneExperiment.seed[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L675-L690)
Random seed to use for the experiment.

<!-- -->

AutotuneExperiment.setup_method_args[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L489-L494)
Keyword arguments for the setup method.

<!-- -->

AutotuneExperiment.setup_method_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L482-L487)
Either `"setup_anndata"` or `"setup_mudata"`.

## Methods

AutotuneExperiment.get_logger(*trial_name*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L822-L824)
Configure TensorBoard logger for a trial in this experiment.

Return type:
[`TensorBoardLogger`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.loggers.tensorboard#lightning.pytorch.loggers.tensorboard.TensorBoardLogger "(in PyTorch Lightning v2.6.6)")

<!-- -->

AutotuneExperiment.get_tuner()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/autotune/_experiment.py#L798-L820)
Configure a [`Tuner`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.Tuner.html#ray.tune.Tuner "(in Ray)") from this experiment.

Return type:
[`Tuner`](https://docs.ray.io/en/latest/tune/api/doc/ray.tune.Tuner.html#ray.tune.Tuner "(in Ray)")
