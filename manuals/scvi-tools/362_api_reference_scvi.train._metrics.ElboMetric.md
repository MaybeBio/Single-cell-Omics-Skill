# scvi.train._metrics.ElboMetric

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train._metrics.ElboMetric.html

# scvi.train.\_metrics.ElboMetric

class scvi.train.\_metrics.ElboMetric(*name*, *mode*, *interval*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L7-L91)
Bases: [`Metric`](https://lightning.ai/docs/torchmetrics/stable/api-reference/metric#torchmetrics.Metric "(in PyTorch-Metrics v1.9.0)")

Elbo metric aggregator for scvi-tools experiments.

Parameters:
**name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Name of metric, used as the prefix of the logged name.

**mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'train'`, `'validation'`\]
Train or validation, used as the suffix of the logged name.

**interval** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'batch'`\]
The interval over which the metric is computed. If “obs”, the metric value per observation is computed. If “batch”, the metric value per batch is computed.

**\*\*kwargs**
Keyword args for [`torchmetrics.Metric`](https://lightning.ai/docs/torchmetrics/stable/api-reference/metric#torchmetrics.Metric "(in PyTorch-Metrics v1.9.0)")

## Attributes table

|                                                                                                                             |     |
|-----------------------------------------------------------------------------------------------------------------------------|-----|
| [`full_state_update`](#scvi.train._metrics.ElboMetric.full_state_update "scvi.train._metrics.ElboMetric.full_state_update") |     |
| [`interval`](#scvi.train._metrics.ElboMetric.interval "scvi.train._metrics.ElboMetric.interval")                            |     |
| [`mode`](#scvi.train._metrics.ElboMetric.mode "scvi.train._metrics.ElboMetric.mode")                                        |     |
| [`name`](#scvi.train._metrics.ElboMetric.name "scvi.train._metrics.ElboMetric.name")                                        |     |
| [`training`](#scvi.train._metrics.ElboMetric.training "scvi.train._metrics.ElboMetric.training")                            |     |

## Methods table

|                                                                                                                                              |                                        |
|----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| [`compute`](#scvi.train._metrics.ElboMetric.compute "scvi.train._metrics.ElboMetric.compute")()                                              | Compute the metric value.              |
| [`get_intervals_recorded`](#scvi.train._metrics.ElboMetric.get_intervals_recorded "scvi.train._metrics.ElboMetric.get_intervals_recorded")() | Get intervals recorded.                |
| [`update`](#scvi.train._metrics.ElboMetric.update "scvi.train._metrics.ElboMetric.update")(\*\*kwargs)                                       | Updates this metric for one minibatch. |

## Attributes

ElboMetric.full_state_update: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L24-L24)

<!-- -->

ElboMetric.interval[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L56-L58)

<!-- -->

ElboMetric.mode[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L44-L46)

<!-- -->

ElboMetric.name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L48-L54)

<!-- -->

ElboMetric.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

ElboMetric.compute()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L89-L91)
Compute the metric value.

<!-- -->

ElboMetric.get_intervals_recorded()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L60-L66)
Get intervals recorded.

<!-- -->

ElboMetric.update(*\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_metrics.py#L68-L87)
Updates this metric for one minibatch.

Takes kwargs associated with all metrics being updated for a given minibatch. Filters for the relevant metric’s value and updates this metric.
