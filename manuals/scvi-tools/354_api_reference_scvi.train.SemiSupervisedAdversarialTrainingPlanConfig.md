# scvi.train.SemiSupervisedAdversarialTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.html

# scvi.train.SemiSupervisedAdversarialTrainingPlanConfig

class scvi.train.SemiSupervisedAdversarialTrainingPlanConfig(*key_adversarial='batch'*, *optimizer='Adam'*, *optimizer_creator=None*, *classification_ratio=50*, *lr=0.001*, *weight_decay=1e-06*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *lr_min=0.0*, *adversarial_classifier=False*, *scale_adversarial_loss='auto'*, *loss_kwargs=dict()*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L207-L253)
Config for [`SemiSupervisedAdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedAdversarialTrainingPlan.html#scvi.train.SemiSupervisedAdversarialTrainingPlan "scvi.train.SemiSupervisedAdversarialTrainingPlan").

## Attributes table

|                                                                                                                                                                                            |     |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`adversarial_classifier`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.adversarial_classifier "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.adversarial_classifier") |     |
| [`classification_ratio`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.classification_ratio "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.classification_ratio")       |     |
| [`key_adversarial`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.key_adversarial "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.key_adversarial")                      |     |
| [`lr`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr")                                                             |     |
| [`lr_factor`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_factor "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_factor")                                        |     |
| [`lr_min`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_min "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_min")                                                 |     |
| [`lr_patience`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_patience "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_patience")                                  |     |
| [`lr_scheduler_metric`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_scheduler_metric "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_scheduler_metric")          |     |
| [`lr_threshold`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_threshold "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.lr_threshold")                               |     |
| [`n_epochs_kl_warmup`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.n_epochs_kl_warmup "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.n_epochs_kl_warmup")             |     |
| [`n_steps_kl_warmup`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.n_steps_kl_warmup "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.n_steps_kl_warmup")                |     |
| [`optimizer`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.optimizer "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.optimizer")                                        |     |
| [`optimizer_creator`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.optimizer_creator "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.optimizer_creator")                |     |
| [`reduce_lr_on_plateau`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.reduce_lr_on_plateau "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.reduce_lr_on_plateau")       |     |
| [`scale_adversarial_loss`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.scale_adversarial_loss "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.scale_adversarial_loss") |     |
| [`weight_decay`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.weight_decay "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.weight_decay")                               |     |
| [`loss_kwargs`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.loss_kwargs "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.loss_kwargs")                                  |     |

## Methods table

|                                                                                                                                                       |     |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.to_kwargs "scvi.train.SemiSupervisedAdversarialTrainingPlanConfig.to_kwargs")() |     |

## Attributes

SemiSupervisedAdversarialTrainingPlanConfig.adversarial_classifier: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L229-L229)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.classification_ratio: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 50[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L214-L214)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.key_adversarial: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'batch'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L211-L211)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.001[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L215-L215)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr_factor: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.6[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L220-L220)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr_min: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L228-L228)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr_patience: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 30[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L221-L221)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr_scheduler_metric: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'\] = 'elbo_validation'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L223-L227)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.lr_threshold: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L222-L222)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L218-L218)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L217-L217)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.optimizer: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['Adam', 'AdamW', 'Custom'\] = 'Adam'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L212-L212)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.optimizer_creator: [Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\], [Optimizer](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L213-L213)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.reduce_lr_on_plateau: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L219-L219)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.scale_adversarial_loss: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['auto'\] = 'auto'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L230-L230)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.weight_decay: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1e-06[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L216-L216)

<!-- -->

SemiSupervisedAdversarialTrainingPlanConfig.loss_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

## Methods

SemiSupervisedAdversarialTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L233-L253)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
