# scvi.distributions.NegativeBinomial

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html

# scvi.distributions.NegativeBinomial

class scvi.distributions.NegativeBinomial(*total_count=None*, *probs=None*, *logits=None*, *mu=None*, *theta=None*, *scale=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L323-L453)
Bases: [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Negative binomial distribution.

One of the following parameterizations must be provided:

(1), (`total_count`, `probs`) where `total_count` is the number of failures until the experiment is stopped and `probs` the success probability. (2), (`mu`, `theta`) parameterization, which is the one used by scvi-tools. These parameters respectively control the mean and inverse dispersion of the distribution.

In the (`mu`, `theta`) parameterization, samples from the negative binomial are generated as follows:

1.  \\w \sim \textrm{Gamma}(\underbrace{\theta}\_{\text{shape}}, \underbrace{\theta/\mu}\_{\text{rate}})\\

2.  \\x \sim \textrm{Poisson}(w)\\

Parameters:
**total_count** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of failures until the experiment is stopped.

**probs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The success probability.

**mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mean of the distribution.

**theta** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Inverse dispersion.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Normalized mean expression of the distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints

## Attributes table

|                                                                                                                                 |                                           |
|---------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`arg_constraints`](#scvi.distributions.NegativeBinomial.arg_constraints "scvi.distributions.NegativeBinomial.arg_constraints") |                                           |
| [`mean`](#scvi.distributions.NegativeBinomial.mean "scvi.distributions.NegativeBinomial.mean")                                  | Returns the mean of the distribution.     |
| [`support`](#scvi.distributions.NegativeBinomial.support "scvi.distributions.NegativeBinomial.support")                         |                                           |
| [`variance`](#scvi.distributions.NegativeBinomial.variance "scvi.distributions.NegativeBinomial.variance")                      | Returns the variance of the distribution. |

## Methods table

|                                                                                                                                   |                                                                                |
|-----------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`get_normalized`](#scvi.distributions.NegativeBinomial.get_normalized "scvi.distributions.NegativeBinomial.get_normalized")(key) |                                                                                |
| [`log_prob`](#scvi.distributions.NegativeBinomial.log_prob "scvi.distributions.NegativeBinomial.log_prob")(value)                 | Returns the log of the probability density/mass function evaluated at `value`. |
| [`sample`](#scvi.distributions.NegativeBinomial.sample "scvi.distributions.NegativeBinomial.sample")(\[sample_shape\])            | Sample from the distribution.                                                  |

## Attributes

NegativeBinomial.arg_constraints = {'mu': Optional(GreaterThanEq(lower_bound=0)), 'scale': Optional(GreaterThanEq(lower_bound=0)), 'theta': Optional(GreaterThanEq(lower_bound=0))}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L358-L362)

<!-- -->

NegativeBinomial.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L402-L404)

<!-- -->

NegativeBinomial.support = IntegerGreaterThan(lower_bound=0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L363-L363)

<!-- -->

NegativeBinomial.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L414-L416)

## Methods

NegativeBinomial.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L406-L412)
Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

NegativeBinomial.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L436-L450)
Returns the log of the probability density/mass function evaluated at `value`.

Parameters:
**value** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

NegativeBinomial.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L418-L434)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
