# scvi.train.SemiSupervisedTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html

# scvi.train.SemiSupervisedTrainingPlan

class scvi.train.SemiSupervisedTrainingPlan(*module*, *n_classes*, *\**, *classification_ratio=50*, *lr=0.001*, *weight_decay=1e-06*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *compile=False*, *compile_kwargs=None*, *\*\*loss_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L826-L1046)
Bases: [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train._trainingplans.TrainingPlan")

Lightning module task for SemiSupervised Training.

Parameters:
**module** [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")
A module instance from class `BaseModuleClass`.

**n_classes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The number of classes in the labeled dataset.

**classification_ratio** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
Weight of the classification_loss in loss function

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
Learning rate used for optimization [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**weight_decay** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1e-06`)
Weight decay used in [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**n_steps_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when `n_epochs_kl_warmup` is set to None.

**n_epochs_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `400`)
Number of epochs to scale weight on KL divergences from 0 to 1. Overrides `n_steps_kl_warmup` when both are not `None`.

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

**\*\*loss_kwargs**
Keyword args to pass to the loss method of the `module`. `kl_weight` should not be passed here and is handled automatically.

## Attributes table

|                                                                                                                |     |
|----------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.train.SemiSupervisedTrainingPlan.training "scvi.train.SemiSupervisedTrainingPlan.training") |     |

## Methods table

|                                                                                                                                                                               |                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`compute_and_log_metrics`](#scvi.train.SemiSupervisedTrainingPlan.compute_and_log_metrics "scvi.train.SemiSupervisedTrainingPlan.compute_and_log_metrics")(loss_output, ...) | Computes and logs metrics.                    |
| [`log_with_mode`](#scvi.train.SemiSupervisedTrainingPlan.log_with_mode "scvi.train.SemiSupervisedTrainingPlan.log_with_mode")(key, value, mode, \*\*kwargs)                   | Log with mode.                                |
| [`training_step`](#scvi.train.SemiSupervisedTrainingPlan.training_step "scvi.train.SemiSupervisedTrainingPlan.training_step")(batch, batch_idx)                               | Training step for semi-supervised training.   |
| [`validation_step`](#scvi.train.SemiSupervisedTrainingPlan.validation_step "scvi.train.SemiSupervisedTrainingPlan.validation_step")(batch, batch_idx)                         | Validation step for semi-supervised training. |

## Attributes

SemiSupervisedTrainingPlan.training

## Methods

SemiSupervisedTrainingPlan.compute_and_log_metrics(*loss_output*, *metrics*, *mode*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L924-L988)
Computes and logs metrics.

<!-- -->

SemiSupervisedTrainingPlan.log_with_mode(*key*, *value*, *mode*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L919-L922)
Log with mode.

<!-- -->

SemiSupervisedTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L990-L1022)
Training step for semi-supervised training.

<!-- -->

SemiSupervisedTrainingPlan.validation_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1024-L1046)
Validation step for semi-supervised training.
