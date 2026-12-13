# scvi.module.base.PyroBaseModuleClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html

# scvi.module.base.PyroBaseModuleClass

class scvi.module.base.PyroBaseModuleClass(*on_load_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L307-L452)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Base module class for Pyro models.

In Pyro, `model` and `guide` should have the same signature. Out of convenience, the forward function of this class passes through to the forward of the `model`.

There are two ways this class can be equipped with a model and a guide. First, `model` and `guide` can be class attributes that are [`PyroModule`](https://docs.pyro.ai/en/stable/nn.html#pyro.nn.module.PyroModule "(in Pyro)") instances. The implemented `model` and `guide` class method can then return the (private) attributes. Second, `model` and `guide` methods can be written directly (see Pyro scANVI example) <https://pyro.ai/examples/scanvi.html>.

The `model` and `guide` may also be equipped with `n_obs` attributes, which can be set to `None` (e.g., `self.n_obs = None`). This attribute may be helpful in designating the size of observation-specific Pyro plates. The value will be updated automatically by [`PyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html#scvi.train.PyroTrainingPlan "scvi.train.PyroTrainingPlan"), provided that it is given the number of training examples upon initialization.

Parameters:
**on_load_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary containing keyword args to use in `self.on_load`.

## Attributes table

|                                                                                                                                               |                                                          |
|-----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| [`guide`](#scvi.module.base.PyroBaseModuleClass.guide "scvi.module.base.PyroBaseModuleClass.guide")                                           |                                                          |
| [`list_obs_plate_vars`](#scvi.module.base.PyroBaseModuleClass.list_obs_plate_vars "scvi.module.base.PyroBaseModuleClass.list_obs_plate_vars") | Model annotation for minibatch training with pyro plate. |
| [`model`](#scvi.module.base.PyroBaseModuleClass.model "scvi.module.base.PyroBaseModuleClass.model")                                           |                                                          |
| [`training`](#scvi.module.base.PyroBaseModuleClass.training "scvi.module.base.PyroBaseModuleClass.training")                                  |                                                          |

## Methods table

|                                                                                                                                                         |                                                                                                                                                                                                         |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`create_predictive`](#scvi.module.base.PyroBaseModuleClass.create_predictive "scvi.module.base.PyroBaseModuleClass.create_predictive")(\[model, ...\]) | Creates a [`Predictive`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.predictive.Predictive "(in Pyro)") object.                                                                      |
| [`forward`](#scvi.module.base.PyroBaseModuleClass.forward "scvi.module.base.PyroBaseModuleClass.forward")(\*args, \*\*kwargs)                           | Passthrough to a Pyro model.                                                                                                                                                                            |
| [`on_load`](#scvi.module.base.PyroBaseModuleClass.on_load "scvi.module.base.PyroBaseModuleClass.on_load")(model, \*\*kwargs)                            | Callback function run in [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load"). |

## Attributes

PyroBaseModuleClass.guide[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L355-L358)

<!-- -->

PyroBaseModuleClass.list_obs_plate_vars[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L360-L372)
Model annotation for minibatch training with pyro plate.

A dictionary with:

1.  “name” - the name of observation/minibatch plate;

2.  “in” - indexes of model args to provide to encoder network when using amortised inference;

3.  “sites” - dictionary with keys as names of variables that belong to the observation plate and values as the dimensions in the non-plate axis of each variable.

<!-- -->

PyroBaseModuleClass.model[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L350-L353)

<!-- -->

PyroBaseModuleClass.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

PyroBaseModuleClass.create_predictive(*model=None*, *posterior_samples=None*, *guide=None*, *num_samples=None*, *return_sites=()*, *parallel=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L401-L448)
Creates a [`Predictive`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.predictive.Predictive "(in Pyro)") object.

Parameters:
**model** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Python callable containing Pyro primitives. Defaults to `self.model`.

**posterior_samples** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary of samples from the posterior

**guide** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional guide to get posterior samples of sites not present in `posterior_samples`. Defaults to `self.guide`

**num_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of samples to draw from the predictive distribution. This argument has no effect if `posterior_samples` is non-empty, in which case, the leading dimension size of samples in `posterior_samples` is used.

**return_sites** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `()`)
Sites to return; by default, only sample sites not present in `posterior_samples` are returned.

**parallel** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
predict in parallel by wrapping the existing model in an outermost `plate` messenger. Note that this requires that the model has all batch dims correctly annotated via [`plate`](https://docs.pyro.ai/en/stable/primitives.html#pyro.primitives.plate "(in Pyro)").

Return type:
[`Predictive`](https://docs.pyro.ai/en/stable/inference_algos.html#pyro.infer.predictive.Predictive "(in Pyro)")

<!-- -->

PyroBaseModuleClass.forward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L450-L452)
Passthrough to a Pyro model.

<!-- -->

PyroBaseModuleClass.on_load(*model*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L374-L399)
Callback function run in [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load").
