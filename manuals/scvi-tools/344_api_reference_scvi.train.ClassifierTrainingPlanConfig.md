# scvi.train.ClassifierTrainingPlanConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ClassifierTrainingPlanConfig.html

# scvi.train.ClassifierTrainingPlanConfig

class scvi.train.ClassifierTrainingPlanConfig(*lr=0.001*, *weight_decay=1e-06*, *eps=0.01*, *optimizer='Adam'*, *data_key='X'*, *labels_key='labels'*, *loss=\<class 'torch.nn.modules.loss.CrossEntropyLoss'\>*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L302-L323)
Config for [`ClassifierTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ClassifierTrainingPlan.html#scvi.train.ClassifierTrainingPlan "scvi.train.ClassifierTrainingPlan").

## Attributes table

|                                                                                                                                |     |
|--------------------------------------------------------------------------------------------------------------------------------|-----|
| [`data_key`](#scvi.train.ClassifierTrainingPlanConfig.data_key "scvi.train.ClassifierTrainingPlanConfig.data_key")             |     |
| [`eps`](#scvi.train.ClassifierTrainingPlanConfig.eps "scvi.train.ClassifierTrainingPlanConfig.eps")                            |     |
| [`labels_key`](#scvi.train.ClassifierTrainingPlanConfig.labels_key "scvi.train.ClassifierTrainingPlanConfig.labels_key")       |     |
| [`lr`](#scvi.train.ClassifierTrainingPlanConfig.lr "scvi.train.ClassifierTrainingPlanConfig.lr")                               |     |
| [`optimizer`](#scvi.train.ClassifierTrainingPlanConfig.optimizer "scvi.train.ClassifierTrainingPlanConfig.optimizer")          |     |
| [`weight_decay`](#scvi.train.ClassifierTrainingPlanConfig.weight_decay "scvi.train.ClassifierTrainingPlanConfig.weight_decay") |     |

## Methods table

|                                                                                                                         |     |
|-------------------------------------------------------------------------------------------------------------------------|-----|
| [`to_kwargs`](#scvi.train.ClassifierTrainingPlanConfig.to_kwargs "scvi.train.ClassifierTrainingPlanConfig.to_kwargs")() |     |

## Attributes

ClassifierTrainingPlanConfig.data_key: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'X'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L310-L310)

<!-- -->

ClassifierTrainingPlanConfig.eps: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.01[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L308-L308)

<!-- -->

ClassifierTrainingPlanConfig.labels_key: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") = 'labels'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L311-L311)

<!-- -->

ClassifierTrainingPlanConfig.lr: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 0.001[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L306-L306)

<!-- -->

ClassifierTrainingPlanConfig.optimizer: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['Adam', 'AdamW'\] = 'Adam'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L309-L309)

<!-- -->

ClassifierTrainingPlanConfig.weight_decay: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") = 1e-06[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L307-L307)

## Methods

ClassifierTrainingPlanConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L314-L323)
Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
