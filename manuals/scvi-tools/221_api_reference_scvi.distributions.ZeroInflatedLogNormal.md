# scvi.distributions.ZeroInflatedLogNormal

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedLogNormal.html

# scvi.distributions.ZeroInflatedLogNormal

class scvi.distributions.ZeroInflatedLogNormal(*mu*, *scale*, *zi_logits*, *normal_mu=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L138-L297)
Bases: [`LogNormal`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.log_normal.LogNormal "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Zero-inflated log-normal distribution.

A mixture distribution of a point mass at zero and a log-normal distribution. This is a mixed distribution with discrete support at zero and continuous support over (0, ∞).

In the (`mu`, `scale`, `zi_logits`) parameterization, samples are generated as follows:

1.  \\\pi = \textrm{sigmoid}(\texttt{zi\\logits})\\

2.  \\b \sim \textrm{Bernoulli}(\pi)\\

3.  If \\b = 1\\: \\x = 0\\

4.  If \\b = 0\\: \\z \sim \textrm{Normal}(\mu, \sigma)\\, \\x = \exp(z)\\

The probability mass/density function (mixed discrete-continuous) is:

\\\begin{split}p(x; \mu, \sigma, \pi) = \begin{cases} \pi & \text{if } x = 0 \\ (1 - \pi) \cdot f\_{LN}(x) & \text{if } x \> 0 \end{cases}\end{split}\\

where \\f\_{LN}(x; \mu, \sigma) = \frac{1}{x \sigma \sqrt{2\pi}} \exp\left(-\frac{(\ln x - \mu)^2}{2\sigma^2}\right)\\ is the log-normal density.

Note: The point mass at \\x = 0\\ has probability \\\pi\\, and the continuous log-normal component (for \\x \> 0\\) has probability \\(1-\pi)\\.

Parameters:
**mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the normal distribution in log space.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Standard deviation of the normal distribution in log space.

**zi_logits** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Logits scale of zero inflation probability.

**normal_mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Normalized mean expression of the distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints.

## Attributes table

|                                                                                                                                           |                                             |
|-------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`arg_constraints`](#scvi.distributions.ZeroInflatedLogNormal.arg_constraints "scvi.distributions.ZeroInflatedLogNormal.arg_constraints") |                                             |
| [`mean`](#scvi.distributions.ZeroInflatedLogNormal.mean "scvi.distributions.ZeroInflatedLogNormal.mean")                                  | Mean of the zero-inflated distribution.     |
| [`support`](#scvi.distributions.ZeroInflatedLogNormal.support "scvi.distributions.ZeroInflatedLogNormal.support")                         |                                             |
| [`variance`](#scvi.distributions.ZeroInflatedLogNormal.variance "scvi.distributions.ZeroInflatedLogNormal.variance")                      | Variance of the zero-inflated distribution. |
| [`zi_logits`](#scvi.distributions.ZeroInflatedLogNormal.zi_logits "scvi.distributions.ZeroInflatedLogNormal.zi_logits")                   | ZI logits.                                  |
| [`zi_probs`](#scvi.distributions.ZeroInflatedLogNormal.zi_probs "scvi.distributions.ZeroInflatedLogNormal.zi_probs")                      | ZI probabilities.                           |
| [`base_dist`](#scvi.distributions.ZeroInflatedLogNormal.base_dist "scvi.distributions.ZeroInflatedLogNormal.base_dist")                   |                                             |

## Methods table

|                                                                                                                                             |                               |
|---------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| [`get_normalized`](#scvi.distributions.ZeroInflatedLogNormal.get_normalized "scvi.distributions.ZeroInflatedLogNormal.get_normalized")(key) | Get normalized values.        |
| [`log_prob`](#scvi.distributions.ZeroInflatedLogNormal.log_prob "scvi.distributions.ZeroInflatedLogNormal.log_prob")(value)                 | Log probability.              |
| [`sample`](#scvi.distributions.ZeroInflatedLogNormal.sample "scvi.distributions.ZeroInflatedLogNormal.sample")(\[sample_shape\])            | Sample from the distribution. |

## Attributes

ZeroInflatedLogNormal.arg_constraints: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Constraint](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.constraints.Constraint "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] = {'loc': Optional(Real()), 'scale': Optional(GreaterThan(lower_bound=0)), 'zi_logits': Optional(Real())}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L182-L186)

<!-- -->

ZeroInflatedLogNormal.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L202-L207)
Mean of the zero-inflated distribution.

<!-- -->

ZeroInflatedLogNormal.support = GreaterThanEq(lower_bound=0.0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L187-L187)

<!-- -->

ZeroInflatedLogNormal.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L209-L215)
Variance of the zero-inflated distribution.

<!-- -->

ZeroInflatedLogNormal.zi_logits[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L217-L220)
ZI logits.

<!-- -->

ZeroInflatedLogNormal.zi_probs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L222-L225)
ZI probabilities.

<!-- -->

ZeroInflatedLogNormal.base_dist: [Normal](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.normal.Normal "(in PyTorch main (2.13.0a0+git7e49a76 ))")

## Methods

ZeroInflatedLogNormal.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L290-L297)
Get normalized values.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

ZeroInflatedLogNormal.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L239-L288)
Log probability.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

ZeroInflatedLogNormal.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L227-L237)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
