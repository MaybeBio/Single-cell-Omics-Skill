# scvi.model.base.PyroModelGuideWarmup

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroModelGuideWarmup.html

# scvi.model.base.PyroModelGuideWarmup

class scvi.model.base.PyroModelGuideWarmup(*dataloader*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_pyromixin.py#L60-L83)
A callback to warmup a Pyro guide and model.

This helps initialize all the relevant parameters by running one minibatch through the Pyro model. This warmup occurs on the CPU.

## Attributes table

|                                                                                                                 |                                           |
|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`state_key`](#scvi.model.base.PyroModelGuideWarmup.state_key "scvi.model.base.PyroModelGuideWarmup.state_key") | Identifier for the state of the callback. |

## Methods table

|                                                                                                                                                                                        |                                                                                                     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| [`load_state_dict`](#scvi.model.base.PyroModelGuideWarmup.load_state_dict "scvi.model.base.PyroModelGuideWarmup.load_state_dict")(state_dict)                                          | Called when loading a checkpoint, implement to reload callback state given callback's `state_dict`. |
| [`on_after_backward`](#scvi.model.base.PyroModelGuideWarmup.on_after_backward "scvi.model.base.PyroModelGuideWarmup.on_after_backward")(trainer, pl_module)                            | Called after `loss.backward()` and before optimizers are stepped.                                   |
| [`on_before_backward`](#scvi.model.base.PyroModelGuideWarmup.on_before_backward "scvi.model.base.PyroModelGuideWarmup.on_before_backward")(trainer, pl_module, loss)                   | Called before `loss.backward()`.                                                                    |
| [`on_before_optimizer_step`](#scvi.model.base.PyroModelGuideWarmup.on_before_optimizer_step "scvi.model.base.PyroModelGuideWarmup.on_before_optimizer_step")(trainer, pl_module, ...)  | Called before `optimizer.step()`.                                                                   |
| [`on_before_zero_grad`](#scvi.model.base.PyroModelGuideWarmup.on_before_zero_grad "scvi.model.base.PyroModelGuideWarmup.on_before_zero_grad")(trainer, pl_module, ...)                 | Called before `optimizer.zero_grad()`.                                                              |
| [`on_exception`](#scvi.model.base.PyroModelGuideWarmup.on_exception "scvi.model.base.PyroModelGuideWarmup.on_exception")(trainer, pl_module, exception)                                | Called when any trainer execution is interrupted by an exception.                                   |
| [`on_fit_end`](#scvi.model.base.PyroModelGuideWarmup.on_fit_end "scvi.model.base.PyroModelGuideWarmup.on_fit_end")(trainer, pl_module)                                                 | Called when fit ends.                                                                               |
| [`on_fit_start`](#scvi.model.base.PyroModelGuideWarmup.on_fit_start "scvi.model.base.PyroModelGuideWarmup.on_fit_start")(trainer, pl_module)                                           | Called when fit begins.                                                                             |
| [`on_load_checkpoint`](#scvi.model.base.PyroModelGuideWarmup.on_load_checkpoint "scvi.model.base.PyroModelGuideWarmup.on_load_checkpoint")(trainer, pl_module, ...)                    | Called when loading a model checkpoint, use to reload state.                                        |
| [`on_predict_batch_end`](#scvi.model.base.PyroModelGuideWarmup.on_predict_batch_end "scvi.model.base.PyroModelGuideWarmup.on_predict_batch_end")(trainer, pl_module, ...)              | Called when the predict batch ends.                                                                 |
| [`on_predict_batch_start`](#scvi.model.base.PyroModelGuideWarmup.on_predict_batch_start "scvi.model.base.PyroModelGuideWarmup.on_predict_batch_start")(trainer, pl_module, ...)        | Called when the predict batch begins.                                                               |
| [`on_predict_end`](#scvi.model.base.PyroModelGuideWarmup.on_predict_end "scvi.model.base.PyroModelGuideWarmup.on_predict_end")(trainer, pl_module)                                     | Called when predict ends.                                                                           |
| [`on_predict_epoch_end`](#scvi.model.base.PyroModelGuideWarmup.on_predict_epoch_end "scvi.model.base.PyroModelGuideWarmup.on_predict_epoch_end")(trainer, pl_module)                   | Called when the predict epoch ends.                                                                 |
| [`on_predict_epoch_start`](#scvi.model.base.PyroModelGuideWarmup.on_predict_epoch_start "scvi.model.base.PyroModelGuideWarmup.on_predict_epoch_start")(trainer, pl_module)             | Called when the predict epoch begins.                                                               |
| [`on_predict_start`](#scvi.model.base.PyroModelGuideWarmup.on_predict_start "scvi.model.base.PyroModelGuideWarmup.on_predict_start")(trainer, pl_module)                               | Called when the predict begins.                                                                     |
| [`on_sanity_check_end`](#scvi.model.base.PyroModelGuideWarmup.on_sanity_check_end "scvi.model.base.PyroModelGuideWarmup.on_sanity_check_end")(trainer, pl_module)                      | Called when the validation sanity check ends.                                                       |
| [`on_sanity_check_start`](#scvi.model.base.PyroModelGuideWarmup.on_sanity_check_start "scvi.model.base.PyroModelGuideWarmup.on_sanity_check_start")(trainer, pl_module)                | Called when the validation sanity check starts.                                                     |
| [`on_save_checkpoint`](#scvi.model.base.PyroModelGuideWarmup.on_save_checkpoint "scvi.model.base.PyroModelGuideWarmup.on_save_checkpoint")(trainer, pl_module, ...)                    | Called when saving a checkpoint to give you a chance to store anything else you might want to save. |
| [`on_test_batch_end`](#scvi.model.base.PyroModelGuideWarmup.on_test_batch_end "scvi.model.base.PyroModelGuideWarmup.on_test_batch_end")(trainer, pl_module, ...\[, ...\])              | Called when the test batch ends.                                                                    |
| [`on_test_batch_start`](#scvi.model.base.PyroModelGuideWarmup.on_test_batch_start "scvi.model.base.PyroModelGuideWarmup.on_test_batch_start")(trainer, pl_module, ...)                 | Called when the test batch begins.                                                                  |
| [`on_test_end`](#scvi.model.base.PyroModelGuideWarmup.on_test_end "scvi.model.base.PyroModelGuideWarmup.on_test_end")(trainer, pl_module)                                              | Called when the test ends.                                                                          |
| [`on_test_epoch_end`](#scvi.model.base.PyroModelGuideWarmup.on_test_epoch_end "scvi.model.base.PyroModelGuideWarmup.on_test_epoch_end")(trainer, pl_module)                            | Called when the test epoch ends.                                                                    |
| [`on_test_epoch_start`](#scvi.model.base.PyroModelGuideWarmup.on_test_epoch_start "scvi.model.base.PyroModelGuideWarmup.on_test_epoch_start")(trainer, pl_module)                      | Called when the test epoch begins.                                                                  |
| [`on_test_start`](#scvi.model.base.PyroModelGuideWarmup.on_test_start "scvi.model.base.PyroModelGuideWarmup.on_test_start")(trainer, pl_module)                                        | Called when the test begins.                                                                        |
| [`on_train_batch_end`](#scvi.model.base.PyroModelGuideWarmup.on_train_batch_end "scvi.model.base.PyroModelGuideWarmup.on_train_batch_end")(trainer, pl_module, ...)                    | Called when the train batch ends.                                                                   |
| [`on_train_batch_start`](#scvi.model.base.PyroModelGuideWarmup.on_train_batch_start "scvi.model.base.PyroModelGuideWarmup.on_train_batch_start")(trainer, pl_module, ...)              | Called when the train batch begins.                                                                 |
| [`on_train_end`](#scvi.model.base.PyroModelGuideWarmup.on_train_end "scvi.model.base.PyroModelGuideWarmup.on_train_end")(trainer, pl_module)                                           | Called when the train ends.                                                                         |
| [`on_train_epoch_end`](#scvi.model.base.PyroModelGuideWarmup.on_train_epoch_end "scvi.model.base.PyroModelGuideWarmup.on_train_epoch_end")(trainer, pl_module)                         | Called when the train epoch ends.                                                                   |
| [`on_train_epoch_start`](#scvi.model.base.PyroModelGuideWarmup.on_train_epoch_start "scvi.model.base.PyroModelGuideWarmup.on_train_epoch_start")(trainer, pl_module)                   | Called when the train epoch begins.                                                                 |
| [`on_train_start`](#scvi.model.base.PyroModelGuideWarmup.on_train_start "scvi.model.base.PyroModelGuideWarmup.on_train_start")(trainer, pl_module)                                     | Called when the train begins.                                                                       |
| [`on_validation_batch_end`](#scvi.model.base.PyroModelGuideWarmup.on_validation_batch_end "scvi.model.base.PyroModelGuideWarmup.on_validation_batch_end")(trainer, pl_module, ...)     | Called when the validation batch ends.                                                              |
| [`on_validation_batch_start`](#scvi.model.base.PyroModelGuideWarmup.on_validation_batch_start "scvi.model.base.PyroModelGuideWarmup.on_validation_batch_start")(trainer, ...\[, ...\]) | Called when the validation batch begins.                                                            |
| [`on_validation_end`](#scvi.model.base.PyroModelGuideWarmup.on_validation_end "scvi.model.base.PyroModelGuideWarmup.on_validation_end")(trainer, pl_module)                            | Called when the validation loop ends.                                                               |
| [`on_validation_epoch_end`](#scvi.model.base.PyroModelGuideWarmup.on_validation_epoch_end "scvi.model.base.PyroModelGuideWarmup.on_validation_epoch_end")(trainer, pl_module)          | Called when the val epoch ends.                                                                     |
| [`on_validation_epoch_start`](#scvi.model.base.PyroModelGuideWarmup.on_validation_epoch_start "scvi.model.base.PyroModelGuideWarmup.on_validation_epoch_start")(trainer, pl_module)    | Called when the val epoch begins.                                                                   |
| [`on_validation_start`](#scvi.model.base.PyroModelGuideWarmup.on_validation_start "scvi.model.base.PyroModelGuideWarmup.on_validation_start")(trainer, pl_module)                      | Called when the validation loop begins.                                                             |
| [`setup`](#scvi.model.base.PyroModelGuideWarmup.setup "scvi.model.base.PyroModelGuideWarmup.setup")(trainer, pl_module\[, stage\])                                                     | Way to warmup Pyro Model and Guide in an automated way.                                             |
| [`state_dict`](#scvi.model.base.PyroModelGuideWarmup.state_dict "scvi.model.base.PyroModelGuideWarmup.state_dict")()                                                                   | Called when saving a checkpoint, implement to generate callback's `state_dict`.                     |
| [`teardown`](#scvi.model.base.PyroModelGuideWarmup.teardown "scvi.model.base.PyroModelGuideWarmup.teardown")(trainer, pl_module, stage)                                                | Called when fit, validate, test, predict, or tune ends.                                             |

## Attributes

PyroModelGuideWarmup.state_key
Identifier for the state of the callback.

Used to store and retrieve a callback’s state from the checkpoint dictionary by `checkpoint["callbacks"][state_key]`. Implementations of a callback need to provide a unique state key if 1) the callback has state and 2) it is desired to maintain the state of multiple instances of that callback.

## Methods

PyroModelGuideWarmup.load_state_dict(*state_dict*)
Called when loading a checkpoint, implement to reload callback state given callback’s `state_dict`.

Parameters:
**state_dict** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
the callback state returned by `state_dict`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_after_backward(*trainer*, *pl_module*)
Called after `loss.backward()` and before optimizers are stepped.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_before_backward(*trainer*, *pl_module*, *loss*)
Called before `loss.backward()`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_before_optimizer_step(*trainer*, *pl_module*, *optimizer*)
Called before `optimizer.step()`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_before_zero_grad(*trainer*, *pl_module*, *optimizer*)
Called before `optimizer.zero_grad()`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_exception(*trainer*, *pl_module*, *exception*)
Called when any trainer execution is interrupted by an exception.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_fit_end(*trainer*, *pl_module*)
Called when fit ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_fit_start(*trainer*, *pl_module*)
Called when fit begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_load_checkpoint(*trainer*, *pl_module*, *checkpoint*)
Called when loading a model checkpoint, use to reload state.

Parameters:
**trainer** [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)")
the current [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)") instance.

**pl_module** [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")
the current [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)") instance.

**checkpoint** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
the full checkpoint dictionary that got loaded by the Trainer.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_batch_end(*trainer*, *pl_module*, *outputs*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the predict batch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_batch_start(*trainer*, *pl_module*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the predict batch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_end(*trainer*, *pl_module*)
Called when predict ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_epoch_end(*trainer*, *pl_module*)
Called when the predict epoch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_epoch_start(*trainer*, *pl_module*)
Called when the predict epoch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_predict_start(*trainer*, *pl_module*)
Called when the predict begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_sanity_check_end(*trainer*, *pl_module*)
Called when the validation sanity check ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_sanity_check_start(*trainer*, *pl_module*)
Called when the validation sanity check starts.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_save_checkpoint(*trainer*, *pl_module*, *checkpoint*)
Called when saving a checkpoint to give you a chance to store anything else you might want to save.

Parameters:
**trainer** [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)")
the current [`Trainer`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.trainer.trainer.Trainer#lightning.pytorch.trainer.trainer.Trainer "(in PyTorch Lightning v2.6.6)") instance.

**pl_module** [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")
the current [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)") instance.

**checkpoint** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
the checkpoint dictionary that will be saved.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_batch_end(*trainer*, *pl_module*, *outputs*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the test batch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_batch_start(*trainer*, *pl_module*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the test batch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_end(*trainer*, *pl_module*)
Called when the test ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_epoch_end(*trainer*, *pl_module*)
Called when the test epoch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_epoch_start(*trainer*, *pl_module*)
Called when the test epoch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_test_start(*trainer*, *pl_module*)
Called when the test begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_batch_end(*trainer*, *pl_module*, *outputs*, *batch*, *batch_idx*)
Called when the train batch ends.

Note

The value `outputs["loss"]` here will be the normalized value w.r.t `accumulate_grad_batches` of the loss returned from `training_step`.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_batch_start(*trainer*, *pl_module*, *batch*, *batch_idx*)
Called when the train batch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_end(*trainer*, *pl_module*)
Called when the train ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_epoch_end(*trainer*, *pl_module*)
Called when the train epoch ends.

To access all batch outputs at the end of the epoch, you can cache step outputs as an attribute of the [`lightning.pytorch.core.LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)") and access them in this hook:

    class MyLightningModule(L.LightningModule):
        def __init__(self):
            super().__init__()
            self.training_step_outputs = []

        def training_step(self):
            loss = ...
            self.training_step_outputs.append(loss)
            return loss

    class MyCallback(L.Callback):
        def on_train_epoch_end(self, trainer, pl_module):
            # do something with all training_step outputs, for example:
            epoch_mean = torch.stack(pl_module.training_step_outputs).mean()
            pl_module.log("training_epoch_mean", epoch_mean)
            # free up the memory
            pl_module.training_step_outputs.clear()

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_epoch_start(*trainer*, *pl_module*)
Called when the train epoch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_train_start(*trainer*, *pl_module*)
Called when the train begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_batch_end(*trainer*, *pl_module*, *outputs*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the validation batch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_batch_start(*trainer*, *pl_module*, *batch*, *batch_idx*, *dataloader_idx=0*)
Called when the validation batch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_end(*trainer*, *pl_module*)
Called when the validation loop ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_epoch_end(*trainer*, *pl_module*)
Called when the val epoch ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_epoch_start(*trainer*, *pl_module*)
Called when the val epoch begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.on_validation_start(*trainer*, *pl_module*)
Called when the validation loop begins.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PyroModelGuideWarmup.setup(*trainer*, *pl_module*, *stage=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_pyromixin.py#L71-L83)
Way to warmup Pyro Model and Guide in an automated way.

Setup occurs before any device movement, so params are initialized on CPU.

<!-- -->

PyroModelGuideWarmup.state_dict()
Called when saving a checkpoint, implement to generate callback’s `state_dict`.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

Returns:
A dictionary containing callback state.

<!-- -->

PyroModelGuideWarmup.teardown(*trainer*, *pl_module*, *stage*)
Called when fit, validate, test, predict, or tune ends.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
