# scvi.train.ScibCallback

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ScibCallback.html

# scvi.train.ScibCallback

class scvi.train.ScibCallback[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L264-L281)
Bases: [`Callback`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.callbacks.Callback#lightning.pytorch.callbacks.Callback "(in PyTorch Lightning v2.6.6)")

A callback to initialize the Scib-Metrics autotune module.

## Attributes table

## Methods table

|                                                                                                                                   |                                       |
|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [`on_train_end`](#scvi.train.ScibCallback.on_train_end "scvi.train.ScibCallback.on_train_end")(trainer, pl_module)                | Called when the train ends.           |
| [`on_validation_end`](#scvi.train.ScibCallback.on_validation_end "scvi.train.ScibCallback.on_validation_end")(trainer, pl_module) | Called when the validation loop ends. |

## Attributes

## Methods

ScibCallback.on_train_end(*trainer*, *pl_module*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L277-L278)
Called when the train ends.

<!-- -->

ScibCallback.on_validation_end(*trainer*, *pl_module*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_callbacks.py#L280-L281)
Called when the validation loop ends.
