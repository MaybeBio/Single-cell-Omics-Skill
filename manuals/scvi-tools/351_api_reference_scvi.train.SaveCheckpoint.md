# scvi.train.SaveCheckpoint

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html

# scvi.train.SaveCheckpoint

class scvi.train.SaveCheckpoint(*dirpath=None*, *filename=None*, *monitor='validation_loss'*, *load_best_on_end=False*, *check_nan_gradients=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L26-L209)
Bases: [`ModelCheckpoint`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.ModelCheckpoint#lightning.pytorch.callbacks.ModelCheckpoint "(in PyTorch Lightning v2.6.6)")

Saves model checkpoints based on a monitored metric.

Inherits from [`ModelCheckpoint`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.ModelCheckpoint#lightning.pytorch.callbacks.ModelCheckpoint "(in PyTorch Lightning v2.6.6)") and modifies the default behavior to save the full model state instead of just the state dict. This is necessary for compatibility with [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass").

The best model save and best model score based on `monitor` can be accessed post-training with the `best_model_path` and `best_model_score` attributes, respectively.

Known issues:

- Does not set `train_indices`, `validation_indices`, and `test_indices` for checkpoints.

- Does not set `history` for checkpoints. This can be accessed in the final model, however.

- Unsupported arguments: `save_weights_only` and `save_last`.

Parameters:
**dirpath** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Base directory to save the model checkpoints. If `None`, defaults to a subdirectory in [`logging_dir`](https://docs.scvi-tools.org/en/stable/api/reference/scvi._settings.ScviConfig.html#scvi._settings.ScviConfig.logging_dir "scvi._settings.ScviConfig.logging_dir") formatted with the current date, time, and monitor.

**filename** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Name for the checkpoint directories, which can contain formatting options for auto filling. If `None`, defaults to `{epoch}-{step}-{monitor}`.

**monitor** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'validation_loss'`)
Metric to monitor for checkpointing.

**load_best_on_end** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, loads the best model state into the model at the end of training.

**check_nan_gradients** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, will use the on exception callback to store the best model in case of training exception caused by NaN’s in gradients or loss calculations.

**\*\*kwargs**
Additional keyword arguments passed into the constructor for [`ModelCheckpoint`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.ModelCheckpoint#lightning.pytorch.callbacks.ModelCheckpoint "(in PyTorch Lightning v2.6.6)").

## Attributes table

## Methods table

|                                                                                                                                               |                                                                                      |
|-----------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| [`on_exception`](#scvi.train.SaveCheckpoint.on_exception "scvi.train.SaveCheckpoint.on_exception")(trainer, pl_module, exception)             | Save the model in case of unexpected exceptions, like Nan in loss or gradients       |
| [`on_save_checkpoint`](#scvi.train.SaveCheckpoint.on_save_checkpoint "scvi.train.SaveCheckpoint.on_save_checkpoint")(trainer, \*args)         | Saves the model state on Lightning checkpoint saves.                                 |
| [`on_train_batch_end`](#scvi.train.SaveCheckpoint.on_train_batch_end "scvi.train.SaveCheckpoint.on_train_batch_end")(trainer, pl_module, ...) | Save checkpoint on train batch end if we meet the criteria for `every_n_train_steps` |
| [`on_train_end`](#scvi.train.SaveCheckpoint.on_train_end "scvi.train.SaveCheckpoint.on_train_end")(trainer, pl_module)                        | Loads the best model state into the model at the end of training.                    |

## Attributes

## Methods

SaveCheckpoint.on_exception(*trainer*, *pl_module*, *exception*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L171-L202)
Save the model in case of unexpected exceptions, like Nan in loss or gradients

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

SaveCheckpoint.on_save_checkpoint(*trainer*, *\*args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L103-L118)
Saves the model state on Lightning checkpoint saves.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

SaveCheckpoint.on_train_batch_end(*trainer*, *pl_module*, *outputs*, *batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L165-L169)
Save checkpoint on train batch end if we meet the criteria for `every_n_train_steps`

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

SaveCheckpoint.on_train_end(*trainer*, *pl_module*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L149-L163)
Loads the best model state into the model at the end of training.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
