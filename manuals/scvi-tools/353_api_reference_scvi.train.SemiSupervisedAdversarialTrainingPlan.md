# scvi.train.SemiSupervisedAdversarialTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedAdversarialTrainingPlan.html

# scvi.train.SemiSupervisedAdversarialTrainingPlan

class scvi.train.SemiSupervisedAdversarialTrainingPlan(*module*, *n_classes*, *\**, *key_adversarial='batch'*, *optimizer='Adam'*, *optimizer_creator=None*, *classification_ratio=50*, *lr=0.001*, *weight_decay=1e-06*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *lr_min=0*, *adversarial_classifier=False*, *scale_adversarial_loss='auto'*, *\*\*loss_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1049-L1308)
Bases: [`SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train._trainingplans.SemiSupervisedTrainingPlan")

Lightning module task for SemiSupervised Training with Adversarial Loss.

Parameters:
**module** [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")
A module instance from class `BaseModuleClass`.

**optimizer** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'Adam'`, `'AdamW'`, `'Custom'`\] (default: `'Adam'`)
One of “Adam” ([`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))")), “AdamW” ([`AdamW`](https://docs.pytorch.org/docs/master/generated/torch.optim.AdamW.html#torch.optim.AdamW "(in PyTorch main (2.13.0a0+git7e49a76 ))")), or “Custom”, which requires a custom optimizer creator callable to be passed via `optimizer_creator`.

**optimizer_creator** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\], [`Optimizer`](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A callable taking in parameters and returning a [`Optimizer`](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))"). This allows using any PyTorch optimizer with custom hyperparameters.

**n_classes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The number of classes in the labeled dataset.

**classification_ratio** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
Weight of the classification_loss in loss function

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
Learning rate used for optimization [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**weight_decay** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1e-06`)
Weight decay used in [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**eps**
eps used for optimization, when `optimizer_creator` is None.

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

**lr_min** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)
Minimum learning rate allowed

**adversarial_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`Classifier`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html#scvi.module.Classifier "scvi.module._classifier.Classifier") (default: `False`)
Whether to use adversarial classifier in the latent space

**scale_adversarial_loss** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`\] (default: `'auto'`)
Scaling factor on the adversarial components of the loss. By default, adversarial loss is scaled from 1 to 0 following the opposite of kl warmup.

**\*\*loss_kwargs**
Keyword args to pass to the loss method of the `module`. `kl_weight` should not be passed here and is handled automatically.

## Attributes table

|                                                                                                                                      |     |
|--------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.training "scvi.train.SemiSupervisedAdversarialTrainingPlan.training") |     |

## Methods table

|                                                                                                                                                                                                               |                                                |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| [`configure_optimizers`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.configure_optimizers "scvi.train.SemiSupervisedAdversarialTrainingPlan.configure_optimizers")()                                    | Configure optimizers for adversarial training. |
| [`loss_adversarial_classifier`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.loss_adversarial_classifier "scvi.train.SemiSupervisedAdversarialTrainingPlan.loss_adversarial_classifier")(z, batch_index) | Loss for adversarial classifier.               |
| [`on_train_epoch_end`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.on_train_epoch_end "scvi.train.SemiSupervisedAdversarialTrainingPlan.on_train_epoch_end")()                                          | Update the learning rate via scheduler steps.  |
| [`on_validation_epoch_end`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.on_validation_epoch_end "scvi.train.SemiSupervisedAdversarialTrainingPlan.on_validation_epoch_end")()                           | Update the learning rate via scheduler steps.  |
| [`training_step`](#scvi.train.SemiSupervisedAdversarialTrainingPlan.training_step "scvi.train.SemiSupervisedAdversarialTrainingPlan.training_step")(batch, batch_idx)                                         | Training step for semi-supervised training.    |

## Attributes

SemiSupervisedAdversarialTrainingPlan.training

## Methods

SemiSupervisedAdversarialTrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1269-L1308)
Configure optimizers for adversarial training.

<!-- -->

SemiSupervisedAdversarialTrainingPlan.loss_adversarial_classifier(*z*, *batch_index*, *predict_true_class=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1177-L1177)
Loss for adversarial classifier.

<!-- -->

SemiSupervisedAdversarialTrainingPlan.on_train_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1253-L1259)
Update the learning rate via scheduler steps.

<!-- -->

SemiSupervisedAdversarialTrainingPlan.on_validation_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1261-L1267)
Update the learning rate via scheduler steps.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

SemiSupervisedAdversarialTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1179-L1251)
Training step for semi-supervised training.
