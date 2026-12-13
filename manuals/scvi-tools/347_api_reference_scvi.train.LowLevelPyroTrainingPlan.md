# scvi.train.LowLevelPyroTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlan.html

# scvi.train.LowLevelPyroTrainingPlan

class scvi.train.LowLevelPyroTrainingPlan(*pyro_module*, *loss_fn=None*, *optim=None*, *optim_kwargs=None*, *n_steps_kl_warmup=None*, *n_epochs_kl_warmup=400*, *scale_elbo=1.0*, *max_kl_weight=1.0*, *min_kl_weight=1e-06*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1311-L1447)
Bases: [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")

Lightning module task to train Pyro scvi-tools modules.

Parameters:
**pyro_module** [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")
An instance of [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base.PyroBaseModuleClass"). This object should have callable `model` and `guide` attributes or methods.

**loss_fn** [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pyro loss. Should be a subclass of [`ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.elbo.ELBO "(in Pyro)"). If `None`, defaults to [`Trace_ELBO`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.trace_elbo.Trace_ELBO "(in Pyro)").

**optim** [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.adam.Adam_class.html#torch.optim.adam.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A Pytorch optimizer class, e.g., [`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))"). If `None`, defaults to [`torch.optim.Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**optim_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for optimizer. If `None`, defaults to `dict(lr=1e-3)`.

**n_steps_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when `n_epochs_kl_warmup` is set to None.

**n_epochs_kl_warmup** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `400`)
Number of epochs to scale weight on KL divergences from 0 to 1. Overrides `n_steps_kl_warmup` when both are not `None`.

**scale_elbo** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Scale ELBO using [`scale()`](https://docs.pyro.ai/en/stable/poutine.html#pyro.poutine.handlers.scale "(in Pyro)"). Potentially useful for avoiding numerical inaccuracy when working with very large ELBO.

## Attributes table

|                                                                                                                              |                                                  |
|------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| [`kl_weight`](#scvi.train.LowLevelPyroTrainingPlan.kl_weight "scvi.train.LowLevelPyroTrainingPlan.kl_weight")                | Scaling factor on KL divergence during training. |
| [`n_obs_training`](#scvi.train.LowLevelPyroTrainingPlan.n_obs_training "scvi.train.LowLevelPyroTrainingPlan.n_obs_training") | Number of training examples.                     |
| [`training`](#scvi.train.LowLevelPyroTrainingPlan.training "scvi.train.LowLevelPyroTrainingPlan.training")                   |                                                  |

## Methods table

|                                                                                                                                                  |                                            |
|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| [`configure_optimizers`](#scvi.train.LowLevelPyroTrainingPlan.configure_optimizers "scvi.train.LowLevelPyroTrainingPlan.configure_optimizers")() | Configure optimizers for the model.        |
| [`forward`](#scvi.train.LowLevelPyroTrainingPlan.forward "scvi.train.LowLevelPyroTrainingPlan.forward")(\*args, \*\*kwargs)                      | Passthrough to the model's forward method. |
| [`on_train_epoch_end`](#scvi.train.LowLevelPyroTrainingPlan.on_train_epoch_end "scvi.train.LowLevelPyroTrainingPlan.on_train_epoch_end")()       | Training epoch end for Pyro training.      |
| [`training_step`](#scvi.train.LowLevelPyroTrainingPlan.training_step "scvi.train.LowLevelPyroTrainingPlan.training_step")(batch, batch_idx)      | Training step for Pyro training.           |

## Attributes

LowLevelPyroTrainingPlan.kl_weight[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1417-L1427)
Scaling factor on KL divergence during training.

<!-- -->

LowLevelPyroTrainingPlan.n_obs_training[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1429-L1447)
Number of training examples.

If not `None`, updates the `n_obs` attr of the Pyro module’s `model` and `guide`, if they exist.

<!-- -->

LowLevelPyroTrainingPlan.training

## Methods

LowLevelPyroTrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1409-L1411)
Configure optimizers for the model.

<!-- -->

LowLevelPyroTrainingPlan.forward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1413-L1415)
Passthrough to the model’s forward method.

<!-- -->

LowLevelPyroTrainingPlan.on_train_epoch_end()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1397-L1407)
Training epoch end for Pyro training.

<!-- -->

LowLevelPyroTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1378-L1395)
Training step for Pyro training.
