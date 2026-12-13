# scvi.train.AdversarialTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlanConfig.html

# scvi.train.AdversarialTrainingPlanConfig

class scvi.train.AdversarialTrainingPlanConfig(*optimizer='Adam'*, *optimizer_creator=None*, *lr=0.001*, *weight_decay=1e-06*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *reduce_lr_on_plateau=False*, *lr_factor=0.6*, *lr_patience=30*, *lr_threshold=0.0*, *lr_scheduler_metric='elbo_validation'*, *lr_min=0.0*, *adversarial_classifier=False*, *scale_adversarial_loss='auto'*, *compile=False*, *compile_kwargs=None*, *loss_kwargs=dict()*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L117-L163)
Config for [`AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train.AdversarialTrainingPlan").

## Attributes table

|                                                                                                                                                                |     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`adversarial_classifier`](#scvi.train.AdversarialTrainingPlanConfig.adversarial_classifier "scvi.train.AdversarialTrainingPlanConfig.adversarial_classifier") |     |
| [`compile`](#scvi.train.AdversarialTrainingPlanConfig.compile "scvi.train.AdversarialTrainingPlanConfig.compile")                                              |     |
| [`compile_kwargs`](#scvi.train.AdversarialTrainingPlanConfig.compile_kwargs "scvi.train.AdversarialTrainingPlanConfig.compile_kwargs")                         |     |
| [`lr`](#scvi.train.AdversarialTrainingPlanConfig.lr "scvi.train.AdversarialTrainingPlanConfig.lr")                                                             |     |
| [`lr_factor`](#scvi.train.AdversarialTrainingPlanConfig.lr_factor "scvi.train.AdversarialTrainingPlanConfig.lr_factor")                                        |     |
| [`lr_min`](#scvi.train.AdversarialTrainingPlanConfig.lr_min "scvi.train.AdversarialTrainingPlanConfig.lr_min")                                                 |     |
| [`lr_patience`](#scvi.train.AdversarialTrainingPlanConfig.lr_patience "scvi.train.AdversarialTrainingPlanConfig.lr_patience")                                  |     |
| [`lr_scheduler_metric`](#scvi.train.AdversarialTrainingPlanConfig.lr_scheduler_metric "scvi.train.AdversarialTrainingPlanConfig.lr_scheduler_metric")          |     |
| [`lr_threshold`](#scvi.train.AdversarialTrainingPlanConfig.lr_threshold "scvi.train.AdversarialTrainingPlanConfig.lr_threshold")                               |     |
| [`n_epochs_kl_warmup`](#scvi.train.AdversarialTrainingPlanConfig.n_epochs_kl_warmup "scvi.train.AdversarialTrainingPlanConfig.n_epochs_kl_warmup")             |     |
| [`n_steps_kl_warmup`](#scvi.train.AdversarialTrainingPlanConfig.n_steps_kl_warmup "scvi.train.AdversarialTrainingPlanConfig.n_steps_kl_warmup")                |     |
| [`optimizer`](#scvi.train.AdversarialTrainingPlanConfig.optimizer "scvi.train.AdversarialTrainingPlanConfig.optimizer")                                        |     |
| [`optimizer_creator`](#scvi.train.AdversarialTrainingPlanConfig.optimizer_creator "scvi.train.AdversarialTrainingPlanConfig.optimizer_creator")                |     |
| [`reduce_lr_on_plateau`](#scvi.train.AdversarialTrainingPlanConfig.reduce_lr_on_plateau "scvi.train.AdversarialTrainingPlanConfig.reduce_lr_on_plateau")       |     |
| [`scale_adversarial_loss`](#scvi.train.AdversarialTrainingPlanConfig.scale_adversarial_loss "scvi.train.AdversarialTrainingPlanConfig.scale_adversarial_loss") |     |
| [`weight_decay`](#scvi.train.AdversarialTrainingPlanConfig.weight_decay "scvi.train.AdversarialTrainingPlanConfig.weight_decay")                               |     |
| [`loss_kwargs`](#scvi.train.AdversarialTrainingPlanConfig.loss_kwargs "scvi.train.AdversarialTrainingPlanConfig.loss_kwargs")                                  |     |

## Methods table

|                                                                                                                           |     |
|---------------------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.AdversarialTrainingPlanConfig.to_kwargs "scvi.train.AdversarialTrainingPlanConfig.to_kwargs")() |     |

## Attributes

AdversarialTrainingPlanConfig.adversarial_classifier: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L137-L137)

<!-- -->

AdversarialTrainingPlanConfig.compile: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L139-L139)

<!-- -->

AdversarialTrainingPlanConfig.compile_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L140-L140)

<!-- -->

AdversarialTrainingPlanConfig.lr: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.001[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L123-L123)

<!-- -->

AdversarialTrainingPlanConfig.lr_factor: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.6[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L128-L128)

<!-- -->

AdversarialTrainingPlanConfig.lr_min: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L136-L136)

<!-- -->

AdversarialTrainingPlanConfig.lr_patience: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 30[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L129-L129)

<!-- -->

AdversarialTrainingPlanConfig.lr_scheduler_metric: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'\] = 'elbo_validation'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L131-L135)

<!-- -->

AdversarialTrainingPlanConfig.lr_threshold: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L130-L130)

<!-- -->

AdversarialTrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L126-L126)

<!-- -->

AdversarialTrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L125-L125)

<!-- -->

AdversarialTrainingPlanConfig.optimizer: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['Adam', 'AdamW', 'Custom'\] = 'Adam'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L121-L121)

<!-- -->

AdversarialTrainingPlanConfig.optimizer_creator: [Callable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[Iterable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\], [Optimizer](https://docs.pytorch.org/docs/master/optim.html#torch.optim.Optimizer "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L122-L122)

<!-- -->

AdversarialTrainingPlanConfig.reduce_lr_on_plateau: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L127-L127)

<!-- -->

AdversarialTrainingPlanConfig.scale_adversarial_loss: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['auto'\] = 'auto'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L138-L138)

<!-- -->

AdversarialTrainingPlanConfig.weight_decay: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1e-06[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L124-L124)

<!-- -->

AdversarialTrainingPlanConfig.loss_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

## Methods

AdversarialTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L143-L163)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
