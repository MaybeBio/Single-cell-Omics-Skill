# scvi._settings.ScviConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi._settings.ScviConfig.html

# scvi.\_settings.ScviConfig

class scvi.\_settings.ScviConfig(*verbosity=20*, *progress_bar_style='tqdm'*, *batch_size=128*, *seed=None*, *logging_dir='./scvi_log/'*, *dl_num_workers=0*, *dl_persistent_workers=False*, *warnings_stacklevel=2*, *mlflow_set_tracking_uri=''*, *mlflow_set_experiment='mlflow_experiment'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L18-L228)
Config manager for scvi-tools.

Examples

To set the seed

    >>> scvi.settings.seed = 1

To set the batch size for functions like `SCVI.get_latent_representation`

    >>> scvi.settings.batch_size = 1024

To set the progress bar style, choose one of “rich”, “tqdm”

    >>> scvi.settings.progress_bar_style = "rich"

To set the verbosity

    >>> import logging
    >>> scvi.settings.verbosity = logging.INFO

To set the number of threads, PyTorch will use

    >>> scvi.settings.num_threads = 2

## Attributes table

|                                                                                                                                     |                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`batch_size`](#scvi._settings.ScviConfig.batch_size "scvi._settings.ScviConfig.batch_size")                                        | Minibatch size for loading data into the model.                               |
| [`dl_num_workers`](#scvi._settings.ScviConfig.dl_num_workers "scvi._settings.ScviConfig.dl_num_workers")                            | Number of workers for PyTorch data loaders (Default is 0).                    |
| [`dl_persistent_workers`](#scvi._settings.ScviConfig.dl_persistent_workers "scvi._settings.ScviConfig.dl_persistent_workers")       | Whether to use persistent_workers in PyTorch data loaders (Default is False). |
| [`logging_dir`](#scvi._settings.ScviConfig.logging_dir "scvi._settings.ScviConfig.logging_dir")                                     | Directory for training logs (default `'./scvi_log/'`).                        |
| [`mlflow_set_experiment`](#scvi._settings.ScviConfig.mlflow_set_experiment "scvi._settings.ScviConfig.mlflow_set_experiment")       | Setting the MLFlow experiment name                                            |
| [`mlflow_set_tracking_uri`](#scvi._settings.ScviConfig.mlflow_set_tracking_uri "scvi._settings.ScviConfig.mlflow_set_tracking_uri") | Setting the MLFlow tracking URI.                                              |
| [`num_threads`](#scvi._settings.ScviConfig.num_threads "scvi._settings.ScviConfig.num_threads")                                     | Number of threads PyTorch will use.                                           |
| [`progress_bar_style`](#scvi._settings.ScviConfig.progress_bar_style "scvi._settings.ScviConfig.progress_bar_style")                | Library to use for progress bar.                                              |
| [`seed`](#scvi._settings.ScviConfig.seed "scvi._settings.ScviConfig.seed")                                                          | Random seed for torch and numpy.                                              |
| [`verbosity`](#scvi._settings.ScviConfig.verbosity "scvi._settings.ScviConfig.verbosity")                                           | Verbosity level (default `logging.INFO`).                                     |
| [`warnings_stacklevel`](#scvi._settings.ScviConfig.warnings_stacklevel "scvi._settings.ScviConfig.warnings_stacklevel")             | Stacklevel for warnings.                                                      |

## Methods table

|                                                                                                                                 |                                                     |
|---------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`reset_logging_handler`](#scvi._settings.ScviConfig.reset_logging_handler "scvi._settings.ScviConfig.reset_logging_handler")() | Resets "scvi" log handler to a basic RichHandler(). |

## Attributes

ScviConfig.batch_size[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L73-L89)
Minibatch size for loading data into the model.

This is only used after a model is trained. Trainers have specific `batch_size` parameters.

<!-- -->

ScviConfig.dl_num_workers[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L91-L99)
Number of workers for PyTorch data loaders (Default is 0).

<!-- -->

ScviConfig.dl_persistent_workers[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L101-L109)
Whether to use persistent_workers in PyTorch data loaders (Default is False).

<!-- -->

ScviConfig.logging_dir[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L111-L118)
Directory for training logs (default `'./scvi_log/'`).

<!-- -->

ScviConfig.mlflow_set_experiment[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L220-L228)
Setting the MLFlow experiment name

<!-- -->

ScviConfig.mlflow_set_tracking_uri[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L210-L218)
Setting the MLFlow tracking URI. Setting it will cause to also use it

<!-- -->

ScviConfig.num_threads[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L120-L129)
Number of threads PyTorch will use.

<!-- -->

ScviConfig.progress_bar_style[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L131-L139)
Library to use for progress bar.

<!-- -->

ScviConfig.seed[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L141-L155)
Random seed for torch and numpy.

<!-- -->

ScviConfig.verbosity[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L157-L187)
Verbosity level (default `logging.INFO`).

<!-- -->

ScviConfig.warnings_stacklevel[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L189-L197)
Stacklevel for warnings.

## Methods

ScviConfig.reset_logging_handler()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/_settings.py#L199-L208)
Resets “scvi” log handler to a basic RichHandler().

This is useful if piping outputs to a file.
