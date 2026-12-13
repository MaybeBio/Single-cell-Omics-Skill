# scvi.train.PyroTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlanConfig.html

# scvi.train.PyroTrainingPlanConfig

class scvi.train.PyroTrainingPlanConfig(*loss_fn=None*, *optim=None*, *optim_kwargs=None*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *scale_elbo=1.0*, *blocked=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L278-L299)
Config for [`PyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html#scvi.train.PyroTrainingPlan "scvi.train.PyroTrainingPlan").

## Attributes table

|                                                                                                                                      |     |
|--------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`blocked`](#scvi.train.PyroTrainingPlanConfig.blocked "scvi.train.PyroTrainingPlanConfig.blocked")                                  |     |
| [`loss_fn`](#scvi.train.PyroTrainingPlanConfig.loss_fn "scvi.train.PyroTrainingPlanConfig.loss_fn")                                  |     |
| [`n_epochs_kl_warmup`](#scvi.train.PyroTrainingPlanConfig.n_epochs_kl_warmup "scvi.train.PyroTrainingPlanConfig.n_epochs_kl_warmup") |     |
| [`n_steps_kl_warmup`](#scvi.train.PyroTrainingPlanConfig.n_steps_kl_warmup "scvi.train.PyroTrainingPlanConfig.n_steps_kl_warmup")    |     |
| [`optim`](#scvi.train.PyroTrainingPlanConfig.optim "scvi.train.PyroTrainingPlanConfig.optim")                                        |     |
| [`optim_kwargs`](#scvi.train.PyroTrainingPlanConfig.optim_kwargs "scvi.train.PyroTrainingPlanConfig.optim_kwargs")                   |     |
| [`scale_elbo`](#scvi.train.PyroTrainingPlanConfig.scale_elbo "scvi.train.PyroTrainingPlanConfig.scale_elbo")                         |     |

## Methods table

|                                                                                                             |     |
|-------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.PyroTrainingPlanConfig.to_kwargs "scvi.train.PyroTrainingPlanConfig.to_kwargs")() |     |

## Attributes

PyroTrainingPlanConfig.blocked: [list](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L288-L288)

<!-- -->

PyroTrainingPlanConfig.loss_fn: [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L282-L282)

<!-- -->

PyroTrainingPlanConfig.n_epochs_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L286-L286)

<!-- -->

PyroTrainingPlanConfig.n_steps_kl_warmup: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L285-L285)

<!-- -->

PyroTrainingPlanConfig.optim: [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L283-L283)

<!-- -->

PyroTrainingPlanConfig.optim_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L284-L284)

<!-- -->

PyroTrainingPlanConfig.scale_elbo: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L287-L287)

## Methods

PyroTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L290-L299)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
