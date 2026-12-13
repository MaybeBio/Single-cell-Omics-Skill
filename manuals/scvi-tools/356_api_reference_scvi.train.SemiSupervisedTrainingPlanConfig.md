# scvi.train.SemiSupervisedTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlanConfig.html

# scvi.train.SemiSupervisedTrainingPlanConfig

class scvi.train.SemiSupervisedTrainingPlanConfig(*classification_ratio=50*, *lr=0.001*, *weight_decay=1e-06*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *compile=False*, *compile_kwargs=None*, *loss_kwargs=dict()*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L166-L204)
Config for [`SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan").

## Attributes table

|                                                                                                                                                                |     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`classification_ratio`](#scvi.train.SemiSupervisedTrainingPlanConfig.classification_ratio "scvi.train.SemiSupervisedTrainingPlanConfig.classification_ratio") |     |
| [`compile`](#scvi.train.SemiSupervisedTrainingPlanConfig.compile "scvi.train.SemiSupervisedTrainingPlanConfig.compile")                                        |     |
| [`compile_kwargs`](#scvi.train.SemiSupervisedTrainingPlanConfig.compile_kwargs "scvi.train.SemiSupervisedTrainingPlanConfig.compile_kwargs")                   |     |
| [`lr`](#scvi.train.SemiSupervisedTrainingPlanConfig.lr "scvi.train.SemiSupervisedTrainingPlanConfig.lr")                                                       |     |
| [`lr_factor`](#scvi.train.SemiSupervisedTrainingPlanConfig.lr_factor "scvi.train.SemiSupervisedTrainingPlanConfig.lr_factor")                                  |     |
| [`lr_patience`](#scvi.train.SemiSupervisedTrainingPlanConfig.lr_patience "scvi.train.SemiSupervisedTrainingPlanConfig.lr_patience")                            |     |
| [`lr_scheduler_metric`](#scvi.train.SemiSupervisedTrainingPlanConfig.lr_scheduler_metric "scvi.train.SemiSupervisedTrainingPlanConfig.lr_scheduler_metric")    |     |
| [`lr_threshold`](#scvi.train.SemiSupervisedTrainingPlanConfig.lr_threshold "scvi.train.SemiSupervisedTrainingPlanConfig.lr_threshold")                         |     |
| [`n_epochs_kl_warmup`](#scvi.train.SemiSupervisedTrainingPlanConfig.n_epochs_kl_warmup "scvi.train.SemiSupervisedTrainingPlanConfig.n_epochs_kl_warmup")       |     |
| [`n_steps_kl_warmup`](#scvi.train.SemiSupervisedTrainingPlanConfig.n_steps_kl_warmup "scvi.train.SemiSupervisedTrainingPlanConfig.n_steps_kl_warmup")          |     |
| [`reduce_lr_on_plateau`](#scvi.train.SemiSupervisedTrainingPlanConfig.reduce_lr_on_plateau "scvi.train.SemiSupervisedTrainingPlanConfig.reduce_lr_on_plateau") |     |
| [`weight_decay`](#scvi.train.SemiSupervisedTrainingPlanConfig.weight_decay "scvi.train.SemiSupervisedTrainingPlanConfig.weight_decay")                         |     |
| [`loss_kwargs`](#scvi.train.SemiSupervisedTrainingPlanConfig.loss_kwargs "scvi.train.SemiSupervisedTrainingPlanConfig.loss_kwargs")                            |     |

## Methods table

|                                                                                                                                 |     |
|---------------------------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.SemiSupervisedTrainingPlanConfig.to_kwargs "scvi.train.SemiSupervisedTrainingPlanConfig.to_kwargs")() |     |

## Attributes

SemiSupervisedTrainingPlanConfig.classification_ratio: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 50[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L170-L170)

<!-- -->

SemiSupervisedTrainingPlanConfig.compile: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L184-L184)

<!-- -->

SemiSupervisedTrainingPlanConfig.compile_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L185-L185)

<!-- -->

SemiSupervisedTrainingPlanConfig.lr: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.001[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L171-L171)

<!-- -->

SemiSupervisedTrainingPlanConfig.lr_factor: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.6[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L176-L176)

<!-- -->

SemiSupervisedTrainingPlanConfig.lr_patience: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 30[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L177-L177)

<!-- -->

SemiSupervisedTrainingPlanConfig.lr_scheduler_metric: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'\] = 'elbo_validation'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L179-L183)

<!-- -->

SemiSupervisedTrainingPlanConfig.lr_threshold: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L178-L178)

<!-- -->

SemiSupervisedTrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L174-L174)

<!-- -->

SemiSupervisedTrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L173-L173)

<!-- -->

SemiSupervisedTrainingPlanConfig.reduce_lr_on_plateau: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L175-L175)

<!-- -->

SemiSupervisedTrainingPlanConfig.weight_decay: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1e-06[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L172-L172)

<!-- -->

SemiSupervisedTrainingPlanConfig.loss_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

## Methods

SemiSupervisedTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L188-L204)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
