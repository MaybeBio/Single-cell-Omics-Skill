# scvi.train.TrainerConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainerConfig.html

# scvi.train.TrainerConfig

class scvi.train.TrainerConfig(*accelerator=None*, *devices=None*, *benchmark=True*, *check_val_every_n_epoch=None*, *max_epochs=400*, *default_root_dir=None*, *enable_checkpointing=False*, *checkpointing_monitor='validation_loss'*, *num_sanity_val_steps=0*, *enable_model_summary=False*, *early_stopping=False*, *early_stopping_monitor='elbo_validation'*, *early_stopping_min_delta=0.0*, *early_stopping_patience=45*, *early_stopping_warmup_epochs=0*, *early_stopping_mode='min'*, *enable_progress_bar=True*, *progress_bar_refresh_rate=1*, *simple_progress_bar=True*, *logger=None*, *log_every_n_steps=10*, *learning_rate_monitor=False*, *log_save_dir=None*, *extra_kwargs=dict()*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L326-L388)
Config for [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer").

## Attributes table

|                                                                                                                                                  |     |
|--------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`accelerator`](#scvi.train.TrainerConfig.accelerator "scvi.train.TrainerConfig.accelerator")                                                    |     |
| [`benchmark`](#scvi.train.TrainerConfig.benchmark "scvi.train.TrainerConfig.benchmark")                                                          |     |
| [`check_val_every_n_epoch`](#scvi.train.TrainerConfig.check_val_every_n_epoch "scvi.train.TrainerConfig.check_val_every_n_epoch")                |     |
| [`checkpointing_monitor`](#scvi.train.TrainerConfig.checkpointing_monitor "scvi.train.TrainerConfig.checkpointing_monitor")                      |     |
| [`default_root_dir`](#scvi.train.TrainerConfig.default_root_dir "scvi.train.TrainerConfig.default_root_dir")                                     |     |
| [`devices`](#scvi.train.TrainerConfig.devices "scvi.train.TrainerConfig.devices")                                                                |     |
| [`early_stopping`](#scvi.train.TrainerConfig.early_stopping "scvi.train.TrainerConfig.early_stopping")                                           |     |
| [`early_stopping_min_delta`](#scvi.train.TrainerConfig.early_stopping_min_delta "scvi.train.TrainerConfig.early_stopping_min_delta")             |     |
| [`early_stopping_mode`](#scvi.train.TrainerConfig.early_stopping_mode "scvi.train.TrainerConfig.early_stopping_mode")                            |     |
| [`early_stopping_monitor`](#scvi.train.TrainerConfig.early_stopping_monitor "scvi.train.TrainerConfig.early_stopping_monitor")                   |     |
| [`early_stopping_patience`](#scvi.train.TrainerConfig.early_stopping_patience "scvi.train.TrainerConfig.early_stopping_patience")                |     |
| [`early_stopping_warmup_epochs`](#scvi.train.TrainerConfig.early_stopping_warmup_epochs "scvi.train.TrainerConfig.early_stopping_warmup_epochs") |     |
| [`enable_checkpointing`](#scvi.train.TrainerConfig.enable_checkpointing "scvi.train.TrainerConfig.enable_checkpointing")                         |     |
| [`enable_model_summary`](#scvi.train.TrainerConfig.enable_model_summary "scvi.train.TrainerConfig.enable_model_summary")                         |     |
| [`enable_progress_bar`](#scvi.train.TrainerConfig.enable_progress_bar "scvi.train.TrainerConfig.enable_progress_bar")                            |     |
| [`learning_rate_monitor`](#scvi.train.TrainerConfig.learning_rate_monitor "scvi.train.TrainerConfig.learning_rate_monitor")                      |     |
| [`log_every_n_steps`](#scvi.train.TrainerConfig.log_every_n_steps "scvi.train.TrainerConfig.log_every_n_steps")                                  |     |
| [`log_save_dir`](#scvi.train.TrainerConfig.log_save_dir "scvi.train.TrainerConfig.log_save_dir")                                                 |     |
| [`logger`](#scvi.train.TrainerConfig.logger "scvi.train.TrainerConfig.logger")                                                                   |     |
| [`max_epochs`](#scvi.train.TrainerConfig.max_epochs "scvi.train.TrainerConfig.max_epochs")                                                       |     |
| [`num_sanity_val_steps`](#scvi.train.TrainerConfig.num_sanity_val_steps "scvi.train.TrainerConfig.num_sanity_val_steps")                         |     |
| [`progress_bar_refresh_rate`](#scvi.train.TrainerConfig.progress_bar_refresh_rate "scvi.train.TrainerConfig.progress_bar_refresh_rate")          |     |
| [`simple_progress_bar`](#scvi.train.TrainerConfig.simple_progress_bar "scvi.train.TrainerConfig.simple_progress_bar")                            |     |
| [`extra_kwargs`](#scvi.train.TrainerConfig.extra_kwargs "scvi.train.TrainerConfig.extra_kwargs")                                                 |     |

## Methods table

|                                                                                           |     |
|-------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.TrainerConfig.to_kwargs "scvi.train.TrainerConfig.to_kwargs")() |     |

## Attributes

TrainerConfig.accelerator: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [Accelerator](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.accelerators.Accelerator#lightning.pytorch.accelerators.Accelerator "(in PyTorch Lightning v2.6.6)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L330-L330)

<!-- -->

TrainerConfig.benchmark: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L332-L332)

<!-- -->

TrainerConfig.check_val_every_n_epoch: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L333-L333)

<!-- -->

TrainerConfig.checkpointing_monitor: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'validation_loss'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L337-L337)

<!-- -->

TrainerConfig.default_root_dir: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L335-L335)

<!-- -->

TrainerConfig.devices: [list](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L331-L331)

<!-- -->

TrainerConfig.early_stopping: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L340-L340)

<!-- -->

TrainerConfig.early_stopping_min_delta: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L346-L346)

<!-- -->

TrainerConfig.early_stopping_mode: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['min', 'max'\] = 'min'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L349-L349)

<!-- -->

TrainerConfig.early_stopping_monitor: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'\] = 'elbo_validation'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L341-L345)

<!-- -->

TrainerConfig.early_stopping_patience: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 45[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L347-L347)

<!-- -->

TrainerConfig.early_stopping_warmup_epochs: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L348-L348)

<!-- -->

TrainerConfig.enable_checkpointing: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L336-L336)

<!-- -->

TrainerConfig.enable_model_summary: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L339-L339)

<!-- -->

TrainerConfig.enable_progress_bar: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L350-L350)

<!-- -->

TrainerConfig.learning_rate_monitor: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L355-L355)

<!-- -->

TrainerConfig.log_every_n_steps: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 10[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L354-L354)

<!-- -->

TrainerConfig.log_save_dir: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L356-L356)

<!-- -->

TrainerConfig.logger: [Logger](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.loggers.logger#lightning.pytorch.loggers.logger.Logger "(in PyTorch Lightning v2.6.6)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") \| [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L353-L353)

<!-- -->

TrainerConfig.max_epochs: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 400[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L334-L334)

<!-- -->

TrainerConfig.num_sanity_val_steps: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 0[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L338-L338)

<!-- -->

TrainerConfig.progress_bar_refresh_rate: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 1[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L351-L351)

<!-- -->

TrainerConfig.simple_progress_bar: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L352-L352)

<!-- -->

TrainerConfig.extra_kwargs: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Any](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

## Methods

TrainerConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L359-L388)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
