# scvi.external.decipher._trainingplan.DecipherTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.decipher._trainingplan.DecipherTrainingPlan.html

# scvi.external.decipher.\_trainingplan.DecipherTrainingPlan

class scvi.external.decipher.\_trainingplan.DecipherTrainingPlan(*pyro_module*, *loss_fn=None*, *optim=None*, *optim_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L10-L143)
Bases: [`PyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html#scvi.train.PyroTrainingPlan "scvi.train._trainingplans.PyroTrainingPlan")

Lightning module task to train the Decipher Pyro module.

Parameters:
**pyro_module** [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")
An instance of [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base.PyroBaseModuleClass"). This object should have callable `model` and `guide` attributes or methods.

**loss_fn** [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pyro loss. Should be a subclass of [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)"). If `None`, defaults to [`Trace_ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.trace_elbo.Trace_ELBO "(in Pyro)").

**optim** [`PyroOptim`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.optim.PyroOptim "(in Pyro)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pyro optimizer instance, e.g., [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)"). If `None`, defaults to [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)") optimizer with a learning rate of `1e-3`.

**optim_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for **default** optimiser [`Adam()`](https://docs.pyro.ai/en/stable/optimization.html#pyro.optim.pytorch_optimizers.Adam "(in Pyro)").

## Attributes table

|                                                                                                                                                        |     |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.training "scvi.external.decipher._trainingplan.DecipherTrainingPlan.training") |     |

## Methods table

|                                                                                                                                                                                                             |                                                                 |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| [`backward`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.backward "scvi.external.decipher._trainingplan.DecipherTrainingPlan.backward")(\*args, \*\*kwargs)                                  | No-op, as Pyro computes the gradients inside the training step. |
| [`configure_optimizers`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.configure_optimizers "scvi.external.decipher._trainingplan.DecipherTrainingPlan.configure_optimizers")()                | Shim optimizer for PyTorch Lightning.                           |
| [`on_train_epoch_end`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_train_epoch_end "scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_train_epoch_end")()                      | Training epoch end for Pyro training.                           |
| [`on_validation_epoch_end`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_validation_epoch_end "scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_validation_epoch_end")()       | Validation epoch end for Pyro training.                         |
| [`on_validation_model_train`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_validation_model_train "scvi.external.decipher._trainingplan.DecipherTrainingPlan.on_validation_model_train")() | Prepare the model for validation by switching to train mode.    |
| [`optimizer_step`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.optimizer_step "scvi.external.decipher._trainingplan.DecipherTrainingPlan.optimizer_step")(\*args, \*\*kwargs)                | No-op, as the Pyro optimizer steps inside the training step.    |
| [`training_step`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.training_step "scvi.external.decipher._trainingplan.DecipherTrainingPlan.training_step")(batch, batch_idx)                     | Training step for Pyro training.                                |
| [`validation_step`](#scvi.external.decipher._trainingplan.DecipherTrainingPlan.validation_step "scvi.external.decipher._trainingplan.DecipherTrainingPlan.validation_step")(batch, batch_idx)               | Validation step for Pyro training.                              |

## Attributes

DecipherTrainingPlan.training

## Methods

DecipherTrainingPlan.backward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L142-L143)
No-op, as Pyro computes the gradients inside the training step.

<!-- -->

DecipherTrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L127-L137)
Shim optimizer for PyTorch Lightning.

PyTorch Lightning wants to take steps on an optimizer returned by this function in order to increment the global step count. See PyTorch Lighinting optimizer manual loop.

Here we provide a shim optimizer that we can take steps on at minimal computational cost in order to keep Lightning happy :).

<!-- -->

DecipherTrainingPlan.on_train_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L85-L95)
Training epoch end for Pyro training.

<!-- -->

DecipherTrainingPlan.on_validation_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L111-L125)
Validation epoch end for Pyro training.

<!-- -->

DecipherTrainingPlan.on_validation_model_train()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L59-L68)
Prepare the model for validation by switching to train mode.

<!-- -->

DecipherTrainingPlan.optimizer_step(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L139-L140)
No-op, as the Pyro optimizer steps inside the training step.

<!-- -->

DecipherTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L70-L83)
Training step for Pyro training.

<!-- -->

DecipherTrainingPlan.validation_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_trainingplan.py#L97-L109)
Validation step for Pyro training.
