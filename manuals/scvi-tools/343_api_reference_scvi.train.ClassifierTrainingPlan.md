# scvi.train.ClassifierTrainingPlan

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ClassifierTrainingPlan.html

# scvi.train.ClassifierTrainingPlan

class scvi.train.ClassifierTrainingPlan(*classifier*, *\**, *lr=0.001*, *weight_decay=1e-06*, *eps=0.01*, *optimizer='Adam'*, *data_key='X'*, *labels_key='labels'*, *loss=\<class 'torch.nn.modules.loss.CrossEntropyLoss'\>*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1562-L1640)
Bases: [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")

Lightning module task to train a simple MLP classifier.

Parameters:
**classifier** [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")
A model instance from [`Classifier`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html#scvi.module.Classifier "scvi.module.Classifier").

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
Learning rate used for optimization.

**weight_decay** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1e-06`)
Weight decay used in optimization.

**eps** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)
eps used for optimization.

**optimizer** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'Adam'`, `'AdamW'`\] (default: `'Adam'`)
One of “Adam” ([`Adam`](https://docs.pytorch.org/docs/master/generated/torch.optim.Adam.html#torch.optim.Adam "(in PyTorch main (2.13.0a0+git7e49a76 ))")), “AdamW” ([`AdamW`](https://docs.pytorch.org/docs/master/generated/torch.optim.AdamW.html#torch.optim.AdamW "(in PyTorch main (2.13.0a0+git7e49a76 ))")).

**data_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X'`)
Key for classifier input in tensor dict minibatch

**labels_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'labels'`)
Key for classifier label in tensor dict minibatch

**loss** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") (default: `<class 'torch.nn.modules.loss.CrossEntropyLoss'>`)
PyTorch loss to use

## Attributes table

|                                                                                                        |     |
|--------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.train.ClassifierTrainingPlan.training "scvi.train.ClassifierTrainingPlan.training") |     |

## Methods table

|                                                                                                                                               |                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`configure_optimizers`](#scvi.train.ClassifierTrainingPlan.configure_optimizers "scvi.train.ClassifierTrainingPlan.configure_optimizers")()  | Configure optimizers for classifier training. |
| [`forward`](#scvi.train.ClassifierTrainingPlan.forward "scvi.train.ClassifierTrainingPlan.forward")(\*args, \*\*kwargs)                       | Passthrough to the module's forward function. |
| [`training_step`](#scvi.train.ClassifierTrainingPlan.training_step "scvi.train.ClassifierTrainingPlan.training_step")(batch, batch_idx)       | Training step for classifier training.        |
| [`validation_step`](#scvi.train.ClassifierTrainingPlan.validation_step "scvi.train.ClassifierTrainingPlan.validation_step")(batch, batch_idx) | Validation step for classifier training.      |

## Attributes

ClassifierTrainingPlan.training

## Methods

ClassifierTrainingPlan.configure_optimizers()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1629-L1640)
Configure optimizers for classifier training.

<!-- -->

ClassifierTrainingPlan.forward(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1610-L1612)
Passthrough to the module’s forward function.

<!-- -->

ClassifierTrainingPlan.training_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1614-L1619)
Training step for classifier training.

<!-- -->

ClassifierTrainingPlan.validation_step(*batch*, *batch_idx*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainingplans.py#L1621-L1627)
Validation step for classifier training.
