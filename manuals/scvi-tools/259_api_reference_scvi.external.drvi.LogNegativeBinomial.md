# scvi.external.drvi.LogNegativeBinomial

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.LogNegativeBinomial.html

# scvi.external.drvi.LogNegativeBinomial

class scvi.external.drvi.LogNegativeBinomial(*log_m*, *log_r*, *log_scale=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L13-L133)
Bases: [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Negative binomial distribution parameterized in log space.

A negative binomial whose mean and dispersion are supplied as `log_m` (\\\log\mu\\) and `log_r` (\\\log\theta\\). The log-probability is the standard negative-binomial log-probability, but rewritten so that it is evaluated directly from the log-parameters via [`softplus()`](https://docs.pytorch.org/docs/master/generated/torch.nn.functional.softplus.html#torch.nn.functional.softplus "(in PyTorch main (2.13.0a0+git7e49a76 ))") — this avoids ever materializing \\\mu\\ or \\\theta\\ and is numerically stable for very small/large means. This is DRVI’s “pnb” likelihood and is what enables the additive (log-space) split decoder.

Mathematically equivalent to [`scvi.distributions.NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial") with `mu = exp(log_m)`, `theta = exp(log_r)`.

Parameters:
**log_m** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Log of the mean \\\log\mu\\.

**log_r** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Log of the inverse-dispersion \\\log\theta\\ (`theta = exp(log_r)`).

**log_scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional log of the library-size-independent normalized mean, exposed as `scale` for [`RNASeqMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin") (e.g. `log_softmax` of the decoder output).

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints.

## Attributes table

|                                                                                                                                       |                                           |
|---------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`arg_constraints`](#scvi.external.drvi.LogNegativeBinomial.arg_constraints "scvi.external.drvi.LogNegativeBinomial.arg_constraints") |                                           |
| [`mean`](#scvi.external.drvi.LogNegativeBinomial.mean "scvi.external.drvi.LogNegativeBinomial.mean")                                  | Returns the mean of the distribution.     |
| [`mu`](#scvi.external.drvi.LogNegativeBinomial.mu "scvi.external.drvi.LogNegativeBinomial.mu")                                        |                                           |
| [`scale`](#scvi.external.drvi.LogNegativeBinomial.scale "scvi.external.drvi.LogNegativeBinomial.scale")                               |                                           |
| [`support`](#scvi.external.drvi.LogNegativeBinomial.support "scvi.external.drvi.LogNegativeBinomial.support")                         |                                           |
| [`theta`](#scvi.external.drvi.LogNegativeBinomial.theta "scvi.external.drvi.LogNegativeBinomial.theta")                               |                                           |
| [`variance`](#scvi.external.drvi.LogNegativeBinomial.variance "scvi.external.drvi.LogNegativeBinomial.variance")                      | Returns the variance of the distribution. |

## Methods table

|                                                                                                                                         |                                                                      |
|-----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| [`get_normalized`](#scvi.external.drvi.LogNegativeBinomial.get_normalized "scvi.external.drvi.LogNegativeBinomial.get_normalized")(key) | Return a named mean-space parameter (RNASeqMixin contract).          |
| [`log_prob`](#scvi.external.drvi.LogNegativeBinomial.log_prob "scvi.external.drvi.LogNegativeBinomial.log_prob")(value)                 | Negative-binomial log-probability evaluated from the log-parameters. |
| [`sample`](#scvi.external.drvi.LogNegativeBinomial.sample "scvi.external.drvi.LogNegativeBinomial.sample")(\[sample_shape\])            | Sample via the Gamma-Poisson mixture (same as a negative binomial).  |

## Attributes

LogNegativeBinomial.arg_constraints = {'log_m': Real(), 'log_r': Real()}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L39-L42)

<!-- -->

LogNegativeBinomial.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L82-L84)

<!-- -->

LogNegativeBinomial.mu[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L64-L72)

<!-- -->

LogNegativeBinomial.scale[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L78-L80)

<!-- -->

LogNegativeBinomial.support = IntegerGreaterThan(lower_bound=0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L43-L43)

<!-- -->

LogNegativeBinomial.theta[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L74-L76)

<!-- -->

LogNegativeBinomial.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L86-L88)

## Methods

LogNegativeBinomial.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L90-L98)
Return a named mean-space parameter (RNASeqMixin contract).

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

LogNegativeBinomial.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L100-L111)
Negative-binomial log-probability evaluated from the log-parameters.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

LogNegativeBinomial.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_distributions.py#L113-L124)
Sample via the Gamma-Poisson mixture (same as a negative binomial).

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
