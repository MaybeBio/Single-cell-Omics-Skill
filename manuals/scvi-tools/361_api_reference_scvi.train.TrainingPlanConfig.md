# scvi.train.TrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlanConfig.html

# scvi.train.TrainingPlanConfig

class scvi.train.TrainingPlanConfig(*optimizer='Adam'*, *optimizer_creator=None*, *lr=0.001*, *update_only_decoder=False*, *weight_decay=1e-06*, *eps=0.01*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *lr_min=0.0*, *max_kl_weight=1.0*, *min_kl_weight=0.0*, *compile=False*, *compile_kwargs=None*, *on_step=False*, *on_epoch=True*, *loss_kwargs=dict()*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L60-L114)
Config for [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan").

## Attributes table

|                                                                                                                                    |     |
|------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`compile`](#scvi.train.TrainingPlanConfig.compile "scvi.train.TrainingPlanConfig.compile")                                        |     |
| [`compile_kwargs`](#scvi.train.TrainingPlanConfig.compile_kwargs "scvi.train.TrainingPlanConfig.compile_kwargs")                   |     |
| [`eps`](#scvi.train.TrainingPlanConfig.eps "scvi.train.TrainingPlanConfig.eps")                                                    |     |
| [`lr`](#scvi.train.TrainingPlanConfig.lr "scvi.train.TrainingPlanConfig.lr")                                                       |     |
| [`lr_factor`](#scvi.train.TrainingPlanConfig.lr_factor "scvi.train.TrainingPlanConfig.lr_factor")                                  |     |
| [`lr_min`](#scvi.train.TrainingPlanConfig.lr_min "scvi.train.TrainingPlanConfig.lr_min")                                           |     |
| [`lr_patience`](#scvi.train.TrainingPlanConfig.lr_patience "scvi.train.TrainingPlanConfig.lr_patience")                            |     |
| [`lr_scheduler_metric`](#scvi.train.TrainingPlanConfig.lr_scheduler_metric "scvi.train.TrainingPlanConfig.lr_scheduler_metric")    |     |
| [`lr_threshold`](#scvi.train.TrainingPlanConfig.lr_threshold "scvi.train.TrainingPlanConfig.lr_threshold")                         |     |
| [`max_kl_weight`](#scvi.train.TrainingPlanConfig.max_kl_weight "scvi.train.TrainingPlanConfig.max_kl_weight")                      |     |
| [`min_kl_weight`](#scvi.train.TrainingPlanConfig.min_kl_weight "scvi.train.TrainingPlanConfig.min_kl_weight")                      |     |
| [`n_epochs_kl_warmup`](#scvi.train.TrainingPlanConfig.n_epochs_kl_warmup "scvi.train.TrainingPlanConfig.n_epochs_kl_warmup")       |     |
| [`n_steps_kl_warmup`](#scvi.train.TrainingPlanConfig.n_steps_kl_warmup "scvi.train.TrainingPlanConfig.n_steps_kl_warmup")          |     |
| [`on_epoch`](#scvi.train.TrainingPlanConfig.on_epoch "scvi.train.TrainingPlanConfig.on_epoch")                                     |     |
| [`on_step`](#scvi.train.TrainingPlanConfig.on_step "scvi.train.TrainingPlanConfig.on_step")                                        |     |
| [`optimizer`](#scvi.train.TrainingPlanConfig.optimizer "scvi.train.TrainingPlanConfig.optimizer")                                  |     |
| [`optimizer_creator`](#scvi.train.TrainingPlanConfig.optimizer_creator "scvi.train.TrainingPlanConfig.optimizer_creator")          |     |
| [`reduce_lr_on_plateau`](#scvi.train.TrainingPlanConfig.reduce_lr_on_plateau "scvi.train.TrainingPlanConfig.reduce_lr_on_plateau") |     |
| [`update_only_decoder`](#scvi.train.TrainingPlanConfig.update_only_decoder "scvi.train.TrainingPlanConfig.update_only_decoder")    |     |
| [`weight_decay`](#scvi.train.TrainingPlanConfig.weight_decay "scvi.train.TrainingPlanConfig.weight_decay")                         |     |
| [`loss_kwargs`](#scvi.train.TrainingPlanConfig.loss_kwargs "scvi.train.TrainingPlanConfig.loss_kwargs")                            |     |

## Methods table

|                                                                                                     |     |
|-----------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.TrainingPlanConfig.to_kwargs "scvi.train.TrainingPlanConfig.to_kwargs")() |     |

## Attributes

TrainingPlanConfig.compile: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L84-L84)

<!-- -->

TrainingPlanConfig.compile_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L85-L85)

<!-- -->

TrainingPlanConfig.eps: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.01[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L69-L69)

<!-- -->

TrainingPlanConfig.lr: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.001[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L66-L66)

<!-- -->

TrainingPlanConfig.lr_factor: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.6[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L73-L73)

<!-- -->

TrainingPlanConfig.lr_min: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L81-L81)

<!-- -->

TrainingPlanConfig.lr_patience: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 30[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L74-L74)

<!-- -->

TrainingPlanConfig.lr_scheduler_metric: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'\] = 'elbo_validation'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L76-L80)

<!-- -->

TrainingPlanConfig.lr_threshold: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L75-L75)

<!-- -->

TrainingPlanConfig.max_kl_weight: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L82-L82)

<!-- -->

TrainingPlanConfig.min_kl_weight: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L83-L83)

<!-- -->

TrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L71-L71)

<!-- -->

TrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L70-L70)

<!-- -->

TrainingPlanConfig.on_epoch: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L87-L87)

<!-- -->

TrainingPlanConfig.on_step: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L86-L86)

<!-- -->

TrainingPlanConfig.optimizer: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['Adam', 'AdamW', 'Custom'\] = 'Adam'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L64-L64)

<!-- -->

TrainingPlanConfig.optimizer_creator: [Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\], [Optimizer](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L65-L65)

<!-- -->

TrainingPlanConfig.reduce_lr_on_plateau: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L72-L72)

<!-- -->

TrainingPlanConfig.update_only_decoder: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L67-L67)

<!-- -->

TrainingPlanConfig.weight_decay: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1e-06[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L68-L68)

<!-- -->

TrainingPlanConfig.loss_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

## Methods

TrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L90-L114)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
