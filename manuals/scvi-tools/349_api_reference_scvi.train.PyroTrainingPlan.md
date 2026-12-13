# scvi.train.PyroTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html

# scvi.train.PyroTrainingPlan

class scvi.train.PyroTrainingPlan(*pyro_module*, *loss_fn=None*, *optim=None*, *optim_kwargs=None*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *scale_elbo=1.0*, *blocked=None*, *max_kl_weight=1.0*, *min_kl_weight=1e-06*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1450-L1559)
Bases: [`LowLevelPyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlan.html#scvi.train.LowLevelPyroTrainingPlan "scvi.train._trainingplans.LowLevelPyroTrainingPlan")

Lightning module task to train Pyro scvi-tools modules.

Parameters:
**pyro_module** [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")
An instance of [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base.PyroBaseModuleClass"). This object should have callable `model` and `guide` attributes or methods.

**loss_fn** [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pyro loss. Should be a subclass of [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)"). If `None`, defaults to [`Trace_ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.trace_elbo.Trace_ELBO "(in Pyro)").

**optim** [`PyroOptim`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.optim.PyroOptim "(in Pyro)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pyro optimizer instance, e.g., [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)"). If `None`, defaults to [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)") optimizer with a learning rate of `1e-3`.

**optim_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for **default** optimiser [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)").

**n_steps_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when `n_epochs_kl_warmup` is set to None.

**n_epochs_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `400`)
Number of epochs to scale weight on KL divergences from 0 to 1. Overrides `n_steps_kl_warmup` when both are not `None`.

**scale_elbo** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Scale ELBO using [`scale()`](https://docs.pyro.ai/en/stable/poutine.html#pyro.poutine.handlers.scale "(in Pyro)"). Potentially useful for avoiding numerical inaccuracy when working with very large ELBO.

**blocked** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of Pyro parameters to block during training. If `None`, defaults to train all parameters.

**min_kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1e-06`)
Minimum KL weight during warmup. Defaults to `1e-6`.

**max_kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Maximum KL weight during warmup. Defaults to `1.0`.

## Attributes table

|                                                                                            |     |
|--------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.train.PyroTrainingPlan.training "scvi.train.PyroTrainingPlan.training") |     |

## Methods table

|                                                                                                                                  |                                                                 |
|----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| [`backward`](#scvi.train.PyroTrainingPlan.backward "scvi.train.PyroTrainingPlan.backward")(\*args, \*\*kwargs)                   | No-op, as Pyro computes the gradients inside the training step. |
| [`configure_optimizers`](#scvi.train.PyroTrainingPlan.configure_optimizers "scvi.train.PyroTrainingPlan.configure_optimizers")() | Shim optimizer for PyTorch Lightning.                           |
| [`optimizer_step`](#scvi.train.PyroTrainingPlan.optimizer_step "scvi.train.PyroTrainingPlan.optimizer_step")(\*args, \*\*kwargs) | No-op, as the Pyro optimizer steps inside the training step.    |
| [`training_step`](#scvi.train.PyroTrainingPlan.training_step "scvi.train.PyroTrainingPlan.training_step")(batch, batch_idx)      | Training step for Pyro training.                                |

## Attributes

PyroTrainingPlan.training

## Methods

PyroTrainingPlan.backward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1558-L1559)
No-op, as Pyro computes the gradients inside the training step.

<!-- -->

PyroTrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1543-L1553)
Shim optimizer for PyTorch Lightning.

PyTorch Lightning wants to take steps on an optimizer returned by this function in order to increment the global step count. See PyTorch Lightning optimizer manual loop.

Here we provide a shim optimizer that we can take steps on at minimal computational cost in order to keep Lightning happy :).

<!-- -->

PyroTrainingPlan.optimizer_step(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1555-L1556)
No-op, as the Pyro optimizer steps inside the training step.

<!-- -->

PyroTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1525-L1541)
Training step for Pyro training.
