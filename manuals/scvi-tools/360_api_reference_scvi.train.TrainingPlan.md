# scvi.train.TrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html

# scvi.train.TrainingPlan

class scvi.train.TrainingPlan(*module*, *\**, *optimizer='Adam'*, *optimizer_creator=None*, *fused_optimizer=False*, *lr=0.001*, *update_only_decoder=False*, *weight_decay=1e-06*, *eps=0.01*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *lr_min=0*, *max_kl_weight=1.0*, *min_kl_weight=0.0*, *compile=False*, *compile_kwargs=None*, *on_step=False*, *on_epoch=True*, *\*\*loss_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L95-L578)
Bases: [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")

Lightning module task to train scvi-tools modules.

The training plan is a PyTorch Lightning Module that is initialized with a scvi-tools module object. It configures the optimizers, defines the training step and validation step, and computes metrics to be recorded during training. The training step and validation step are functions that take data, run it through the model, and return the loss, which will then be used to optimize the model parameters in the Trainer. Overall, custom training plans can be used to develop complex inference schemes on top of modules.

The following developer tutorial will familiarize you more with training plans and how to use them: [Constructing a high-level model](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/model_user_guide.html).

Parameters:
**module** [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")
A module instance from class `BaseModuleClass`.

**optimizer** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'Adam'`, `'AdamW'`, `'Custom'`\] (default: `'Adam'`)
One of “Adam” ([`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))")), “AdamW” ([`AdamW`](https://docs.pytorch.org/docs/master/generated/torch.optim.AdamW.html#torch.optim.AdamW "(in PyTorch main (2.13.0a0+git7e49a76 ))")), or “Custom”, which requires a custom optimizer creator callable to be passed via `optimizer_creator`.

**optimizer_creator** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\], [`Optimizer`](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A callable taking in parameters and returning a [`Optimizer`](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))"). This allows using any PyTorch optimizer with custom hyperparameters.

**fused_optimizer** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use the fused implementation of the optimizer when the backend supports it, falling back to the standard one when it does not. The fused path issues far fewer kernels per step, which matters most on `mps`.

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
Learning rate used for optimization when `optimizer_creator` is None.

**weight_decay** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1e-06`)
Weight decay used in optimization, when `optimizer_creator` is None.

**eps** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)
eps used for optimization, when `optimizer_creator` is None.

**n_steps_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Number of training steps (minibatches) to scale weight on KL divergences from `min_kl_weight` to `max_kl_weight`. Only activated when `n_epochs_kl_warmup` is set to None.

**n_epochs_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `400`)
Number of epochs to scale weight on KL divergences from `min_kl_weight` to `max_kl_weight`. Overrides `n_steps_kl_warmup` when both are not `None`.

**reduce_lr_on_plateau** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to monitor validation loss and reduce learning rate when validation set `lr_scheduler_metric` plateaus.

**lr_factor** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.6`)
Factor to reduce the learning rate.

**lr_patience** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)
Number of epochs with no improvement after which the learning rate will be reduced.

**lr_threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Threshold for measuring the new optimum.

**lr_scheduler_metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'elbo_validation'`, `'reconstruction_loss_validation'`, `'kl_local_validation'`\] (default: `'elbo_validation'`)
Which metric to track for learning rate reduction.

**lr_min** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)
Minimum learning rate allowed.

**max_kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Maximum scaling factor on KL divergence during training.

**min_kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Minimum scaling factor on KL divergence during training.

**compile** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to compile the model using torch.compile.

**on_step** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `False`)
`None` auto-logs for training_step but not validation/test_step. The default value is determined by the hook.

**on_epoch** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `True`)
`None` auto-logs for val/test step but not `training_step`. The default value is determined by the hook.

**\*\*loss_kwargs**
Keyword args to pass to the loss method of the `module`. `kl_weight` should not be passed here and is handled automatically.

## Attributes table

|                                                                                                            |                                                 |
|------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`kl_weight`](#scvi.train.TrainingPlan.kl_weight "scvi.train.TrainingPlan.kl_weight")                      | Scaling factor on KL divergence during training |
| [`n_obs_training`](#scvi.train.TrainingPlan.n_obs_training "scvi.train.TrainingPlan.n_obs_training")       | Number of observations in the training set.     |
| [`n_obs_validation`](#scvi.train.TrainingPlan.n_obs_validation "scvi.train.TrainingPlan.n_obs_validation") | Number of observations in the validation set.   |
| [`use_sync_dist`](#scvi.train.TrainingPlan.use_sync_dist "scvi.train.TrainingPlan.use_sync_dist")          |                                                 |
| [`training`](#scvi.train.TrainingPlan.training "scvi.train.TrainingPlan.training")                         |                                                 |

## Methods table

|                                                                                                                                                   |                                                                                  |
|---------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| [`compute_and_log_metrics`](#scvi.train.TrainingPlan.compute_and_log_metrics "scvi.train.TrainingPlan.compute_and_log_metrics")(loss_output, ...) | Computes and logs metrics.                                                       |
| [`configure_optimizers`](#scvi.train.TrainingPlan.configure_optimizers "scvi.train.TrainingPlan.configure_optimizers")()                          | Configure optimizers for the model.                                              |
| [`forward`](#scvi.train.TrainingPlan.forward "scvi.train.TrainingPlan.forward")(\*args, \*\*kwargs)                                               | Passthrough to the module's forward method.                                      |
| [`get_optimizer_creator`](#scvi.train.TrainingPlan.get_optimizer_creator "scvi.train.TrainingPlan.get_optimizer_creator")()                       | Get the optimizer creator for the model.                                         |
| [`initialize_train_metrics`](#scvi.train.TrainingPlan.initialize_train_metrics "scvi.train.TrainingPlan.initialize_train_metrics")()              | Initialize the train-related metrics.                                            |
| [`initialize_val_metrics`](#scvi.train.TrainingPlan.initialize_val_metrics "scvi.train.TrainingPlan.initialize_val_metrics")()                    | Initialize val-related metrics.                                                  |
| [`on_train_end`](#scvi.train.TrainingPlan.on_train_end "scvi.train.TrainingPlan.on_train_end")()                                                  | Undo the process-wide dynamo state that `compile=True` turned on.                |
| [`prepare_scib_autotune`](#scvi.train.TrainingPlan.prepare_scib_autotune "scvi.train.TrainingPlan.prepare_scib_autotune")(loss_outputs, stage)    | Collect the per-cell outputs of the current epoch for the scib-metrics autotune. |
| [`training_step`](#scvi.train.TrainingPlan.training_step "scvi.train.TrainingPlan.training_step")(batch, batch_idx)                               | Training step for the model.                                                     |
| [`validation_step`](#scvi.train.TrainingPlan.validation_step "scvi.train.TrainingPlan.validation_step")(batch, batch_idx)                         | Validation step for the model.                                                   |

## Attributes

TrainingPlan.kl_weight[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L567-L578)
Scaling factor on KL divergence during training

<!-- -->

TrainingPlan.n_obs_training[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L293-L310)
Number of observations in the training set.

This will update the loss kwargs for loss rescaling.

Notes

This can get set after initialization

<!-- -->

TrainingPlan.n_obs_validation[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L312-L327)
Number of observations in the validation set.

This will update the loss kwargs for loss rescaling.

Notes

This can get set after initialization

<!-- -->

TrainingPlan.use_sync_dist[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L289-L291)

<!-- -->

TrainingPlan.training

## Methods

TrainingPlan.compute_and_log_metrics(*loss_output*, *metrics*, *mode*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L337-L409)
Computes and logs metrics.

Parameters:
**loss_output** [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")
LossOutput object from scvi-tools module

**metrics** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`ElboMetric`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train._metrics.ElboMetric.html#scvi.train._metrics.ElboMetric "scvi.train._metrics.ElboMetric")\]
Dictionary of metrics to update

**mode** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Postfix string to add to the metric name of extra metrics

<!-- -->

TrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L543-L565)
Configure optimizers for the model.

<!-- -->

TrainingPlan.forward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L329-L335)
Passthrough to the module’s forward method.

<!-- -->

TrainingPlan.get_optimizer_creator()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L530-L541)
Get the optimizer creator for the model.

<!-- -->

TrainingPlan.initialize_train_metrics()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L267-L276)
Initialize the train-related metrics.

<!-- -->

TrainingPlan.initialize_val_metrics()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L278-L287)
Initialize val-related metrics.

<!-- -->

TrainingPlan.on_train_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L444-L456)
Undo the process-wide dynamo state that `compile=True` turned on.

<!-- -->

TrainingPlan.prepare_scib_autotune(*loss_outputs*, *stage*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L411-L442)
Collect the per-cell outputs of the current epoch for the scib-metrics autotune.

Only used by the scib-metrics autotune reporter. It costs time and memory, so it runs only when a scib callback is attached to the trainer.

<!-- -->

TrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L458-L485)
Training step for the model.

<!-- -->

TrainingPlan.validation_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L487-L504)
Validation step for the model.
