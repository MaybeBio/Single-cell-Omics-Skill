# scvi.train.TrainRunner

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainRunner.html

# scvi.train.TrainRunner

class scvi.train.TrainRunner(*model*, *training_plan*, *data_splitter*, *max_epochs*, *accelerator='auto'*, *devices='auto'*, *trainer_config=None*, *\*\*trainer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_trainrunner.py#L42-L269)
Bases:

TrainRunner calls Trainer.fit() and handles pre and post training procedures.

Parameters:
**model** [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
model to train

**training_plan** [`LightningModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningModule#lightning.pytorch.core.LightningModule "(in PyTorch Lightning v2.6.6)")
initialized TrainingPlan

**data_splitter** [`SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders._data_splitting.SemiSupervisedDataSplitter") \| [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders._data_splitting.DataSplitter")
initialized [`SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders.SemiSupervisedDataSplitter") or [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter")

**max_epochs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
max_epochs to train for

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

**devices** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The devices to use. Can be set to a positive number (int or str), a sequence of device indices (list or str), the value -1 to indicate all available devices should be used, or “auto” for automatic selection based on the chosen accelerator.

**trainer_config** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`KwargsConfig`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.KwargsConfig.html#scvi.train.KwargsConfig "scvi.train._config.KwargsConfig") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Configuration for [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer"). Values here are merged with `trainer_kwargs`; explicitly passed `trainer_kwargs` take precedence.

**trainer_kwargs**
Extra kwargs for [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer")

Examples

    >>> # The following code should be within a subclass of BaseModelClass
    >>> data_splitter = DataSplitter(self.adata)
    >>> training_plan = TrainingPlan(self.module, len(data_splitter.train_idx))
    >>> runner = TrainRunner(
    >>>     self,
    >>>     training_plan=trianing_plan,
    >>>     data_splitter=data_splitter,
    >>>     max_epochs=max_epochs)
    >>> runner()

## Methods table

## Methods
