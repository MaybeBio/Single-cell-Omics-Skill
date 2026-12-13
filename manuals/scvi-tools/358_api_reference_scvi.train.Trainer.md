# scvi.train.Trainer

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html

# scvi.train.Trainer

class scvi.train.Trainer(*accelerator=None*, *devices=None*, *benchmark=True*, *check_val_every_n_epoch=None*, *max_epochs=400*, *default_root_dir=None*, *enable_checkpointing=False*, *checkpointing_monitor='validation_loss'*, *num_sanity_val_steps=0*, *enable_model_summary=False*, *early_stopping=False*, *early_stopping_monitor='elbo_validation'*, *early_stopping_min_delta=0.0*, *early_stopping_patience=45*, *early_stopping_warmup_epochs=0*, *early_stopping_mode='min'*, *enable_progress_bar=True*, *progress_bar_refresh_rate=1*, *simple_progress_bar=True*, *logger=None*, *log_every_n_steps=10*, *learning_rate_monitor=False*, *log_save_dir=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainer.py#L22-L228)
Bases: [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)")

Lightweight wrapper of Pytorch Lightning Trainer.

Appropriate defaults are set for scvi-tools models, as well as callbacks like EarlyStopping, with parameters accessible here.

Parameters:
**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Accelerator`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.accelerators.Accelerator#lightning.pytorch.accelerators.Accelerator "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

**devices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The devices to use. Can be set to a positive number (int or str), a sequence of device indices (list or str), the value `-1` to indicate all available devices should be used, or `"auto"` for automatic selection based on the chosen accelerator. Default: `"auto"`.

**benchmark** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If true enables cudnn.benchmark, which improves speed when inputs are fixed size

**check_val_every_n_epoch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Check val every n train epochs. By default, val is not checked, unless `early_stopping` is `True`.

**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `400`)
Stop training once this number of epochs is reached.

**default_root_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Default path for logs and weights when no logger/ckpt_callback passed. Defaults to `scvi.settings.logging_dir`. Can be remote file paths such as s3://mybucket/path or ‘hdfs://path/’

**enable_checkpointing** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, enables checkpointing with a default [`SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") callback if there is no user-defined [`SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") in `callbacks`.

**checkpointing_monitor** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'validation_loss'`)
If `enable_checkpointing` is `True`, specifies the metric to monitor for checkpointing.

**num_sanity_val_steps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Sanity check runs n validation batches before starting the training routine. Set it to -1 to run all batches in all validation dataloaders.

**enable_model_summary** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to enable or disable the model summarization.

**early_stopping** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to perform early stopping with respect to the validation set. This automatically adds a [`EarlyStopping`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.EarlyStopping#lightning.pytorch.callbacks.EarlyStopping "(in PyTorch Lightning v2.6.6)") instance. A custom instance can be passed by using the callbacks argument and setting this to `False`.

**early_stopping_monitor** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'elbo_validation'`, `'reconstruction_loss_validation'`, `'kl_local_validation'`\] (default: `'elbo_validation'`)
Metric logged during validation set epoch. The available metrics will depend on the training plan class used. We list the most common options here in the typing.

**early_stopping_min_delta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Minimum change in the monitored quantity to qualify as an improvement, i.e. an absolute change of less than min_delta, will count as no improvement.

**early_stopping_patience** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `45`)
Number of validation epochs with no improvement after which training will be stopped.

**early_stopping_warmup_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Wait for a certain number of warm-up epochs before the early stopping starts monitoring

**early_stopping_mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'min'`, `'max'`\] (default: `'min'`)
In ‘min’ mode, training will stop when the quantity monitored has stopped decreasing and in ‘max’ mode it will stop when the quantity monitored has stopped increasing.

**enable_progress_bar** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to enable or disable the progress bar.

**progress_bar_refresh_rate** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
How often to refresh the progress bar (in steps). Value 0 disables the progress bar.

**simple_progress_bar** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Use custom scvi-tools simple progress bar (per epoch rather than per batch). When `False`, uses the default PyTorch Lightning progress bar, unless `enable_progress_bar` is `False`.

**logger** [`Logger`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.loggers.logger#lightning.pytorch.loggers.logger.Logger "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `None`)
A valid pytorch lightning logger. Defaults to a simple dictionary logger. If `True`, defaults to the default pytorch lightning logger.

**log_every_n_steps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
How often to log within steps. This does not affect epoch-level logging.

**log_save_dir** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Path to save the lightning logger as pkl file (Optional)

**\*\*kwargs**
Other keyword args for [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)")

## Attributes table

## Methods table

|                                                                               |                |
|-------------------------------------------------------------------------------|----------------|
| [`fit`](#scvi.train.Trainer.fit "scvi.train.Trainer.fit")(\*args, \*\*kwargs) | Fit the model. |

## Attributes

## Methods

Trainer.fit(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainer.py#L196-L228)
Fit the model.
