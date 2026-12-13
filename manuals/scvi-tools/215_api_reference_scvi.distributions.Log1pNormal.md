# scvi.distributions.Log1pNormal

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Log1pNormal.html

# scvi.distributions.Log1pNormal

class scvi.distributions.Log1pNormal(*mu*, *sigma*, *scale=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L21-L135)
Bases: [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Log1p-Normal distribution.

Distribution where log(X + 1) follows a Normal distribution. This allows modeling data with zeros, as the support is \[0, ∞).

In the (`mu`, `sigma`) parameterization, samples from the log1p-normal are generated as follows:

1.  \\z \sim \textrm{Normal}(\mu, \sigma)\\

2.  \\x = \exp(z) - 1\\

The probability density function is:

\\f(x; \mu, \sigma) = \frac{1}{(x+1) \sigma \sqrt{2\pi}} \exp\left(-\frac{(\ln(x+1) - \mu)^2}{2\sigma^2}\right)\\

Parameters:
**mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the normal distribution in log1p space.

**sigma** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Standard deviation of the normal distribution in log1p space.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Normalized mean expression of the distribution. This optional parameter is not used in any computations but allows storing normalization expression levels.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints.

## Attributes table

|                                                                                                                       |                               |
|-----------------------------------------------------------------------------------------------------------------------|-------------------------------|
| [`arg_constraints`](#scvi.distributions.Log1pNormal.arg_constraints "scvi.distributions.Log1pNormal.arg_constraints") |                               |
| [`mean`](#scvi.distributions.Log1pNormal.mean "scvi.distributions.Log1pNormal.mean")                                  | Mean of the distribution.     |
| [`support`](#scvi.distributions.Log1pNormal.support "scvi.distributions.Log1pNormal.support")                         |                               |
| [`variance`](#scvi.distributions.Log1pNormal.variance "scvi.distributions.Log1pNormal.variance")                      | Variance of the distribution. |

## Methods table

|                                                                                                                         |                                            |
|-------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| [`get_normalized`](#scvi.distributions.Log1pNormal.get_normalized "scvi.distributions.Log1pNormal.get_normalized")(key) | Get normalized values.                     |
| [`log_prob`](#scvi.distributions.Log1pNormal.log_prob "scvi.distributions.Log1pNormal.log_prob")(value)                 | Log probability with log1p transformation. |
| [`sample`](#scvi.distributions.Log1pNormal.sample "scvi.distributions.Log1pNormal.sample")(\[sample_shape\])            | Sample from the distribution.              |

## Attributes

Log1pNormal.arg_constraints = {'mu': Optional(Real()), 'scale': Optional(GreaterThanEq(lower_bound=0)), 'sigma': Optional(GreaterThan(lower_bound=0))}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L56-L60)

<!-- -->

Log1pNormal.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L74-L78)
Mean of the distribution.

<!-- -->

Log1pNormal.support = GreaterThanEq(lower_bound=0.0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L61-L61)

<!-- -->

Log1pNormal.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L80-L85)
Variance of the distribution.

## Methods

Log1pNormal.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L128-L135)
Get normalized values.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

Log1pNormal.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L101-L126)
Log probability with log1p transformation.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

Log1pNormal.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_lognormal.py#L87-L99)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
