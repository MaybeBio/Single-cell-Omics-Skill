# scvi.train.LoudEarlyStopping

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LoudEarlyStopping.html

# scvi.train.LoudEarlyStopping

class scvi.train.LoudEarlyStopping(*\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L224-L261)
Bases: [`EarlyStopping`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.EarlyStopping#lightning.pytorch.callbacks.EarlyStopping "(in PyTorch Lightning v2.6.6)")

Loud early stopping callback.

Wrapper of [`EarlyStopping`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.EarlyStopping#lightning.pytorch.callbacks.EarlyStopping "(in PyTorch Lightning v2.6.6)") callback that prints the reason for stopping on teardown. When the early stopping condition is met, the reason is saved to the callback instance, then printed on teardown. By printing on teardown, we do not interfere with the progress bar callback.

## Attributes table

## Methods table

|                                                                                                                                 |                                            |
|---------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| [`teardown`](#scvi.train.LoudEarlyStopping.teardown "scvi.train.LoudEarlyStopping.teardown")(\_trainer, \_pl_module\[, stage\]) | Print the reason for stopping on teardown. |

## Attributes

## Methods

LoudEarlyStopping.teardown(*\_trainer*, *\_pl_module*, *stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L253-L261)
Print the reason for stopping on teardown.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
