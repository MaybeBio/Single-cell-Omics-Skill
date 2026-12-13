# scvi.train.LowLevelPyroTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlanConfig.html

# scvi.train.LowLevelPyroTrainingPlanConfig

class scvi.train.LowLevelPyroTrainingPlanConfig(*loss_fn=None*, *optim=None*, *optim_kwargs=None*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *scale_elbo=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L256-L275)
Config for [`LowLevelPyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlan.html#scvi.train.LowLevelPyroTrainingPlan "scvi.train.LowLevelPyroTrainingPlan").

## Attributes table

|                                                                                                                                                      |     |
|------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`loss_fn`](#scvi.train.LowLevelPyroTrainingPlanConfig.loss_fn "scvi.train.LowLevelPyroTrainingPlanConfig.loss_fn")                                  |     |
| [`n_epochs_kl_warmup`](#scvi.train.LowLevelPyroTrainingPlanConfig.n_epochs_kl_warmup "scvi.train.LowLevelPyroTrainingPlanConfig.n_epochs_kl_warmup") |     |
| [`n_steps_kl_warmup`](#scvi.train.LowLevelPyroTrainingPlanConfig.n_steps_kl_warmup "scvi.train.LowLevelPyroTrainingPlanConfig.n_steps_kl_warmup")    |     |
| [`optim`](#scvi.train.LowLevelPyroTrainingPlanConfig.optim "scvi.train.LowLevelPyroTrainingPlanConfig.optim")                                        |     |
| [`optim_kwargs`](#scvi.train.LowLevelPyroTrainingPlanConfig.optim_kwargs "scvi.train.LowLevelPyroTrainingPlanConfig.optim_kwargs")                   |     |
| [`scale_elbo`](#scvi.train.LowLevelPyroTrainingPlanConfig.scale_elbo "scvi.train.LowLevelPyroTrainingPlanConfig.scale_elbo")                         |     |

## Methods table

|                                                                                                                             |     |
|-----------------------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.LowLevelPyroTrainingPlanConfig.to_kwargs "scvi.train.LowLevelPyroTrainingPlanConfig.to_kwargs")() |     |

## Attributes

LowLevelPyroTrainingPlanConfig.loss_fn: [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L260-L260)

<!-- -->

LowLevelPyroTrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L264-L264)

<!-- -->

LowLevelPyroTrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L263-L263)

<!-- -->

LowLevelPyroTrainingPlanConfig.optim: [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L261-L261)

<!-- -->

LowLevelPyroTrainingPlanConfig.optim_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L262-L262)

<!-- -->

LowLevelPyroTrainingPlanConfig.scale_elbo: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L265-L265)

## Methods

LowLevelPyroTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L267-L275)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
