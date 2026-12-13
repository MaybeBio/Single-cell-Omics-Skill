# scvi.distributions.ZeroInflatedNegativeBinomial

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html

# scvi.distributions.ZeroInflatedNegativeBinomial

class scvi.distributions.ZeroInflatedNegativeBinomial(*total_count=None*, *probs=None*, *logits=None*, *mu=None*, *theta=None*, *zi_logits=None*, *scale=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L456-L565)
Bases: [`NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions._negative_binomial.NegativeBinomial")

Zero-inflated negative binomial distribution.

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

**zi_logits** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Logits scale of zero inflation probability.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Normalized mean expression of the distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints

## Attributes table

|                                                                                                                                                         |                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| [`arg_constraints`](#scvi.distributions.ZeroInflatedNegativeBinomial.arg_constraints "scvi.distributions.ZeroInflatedNegativeBinomial.arg_constraints") |                                           |
| [`mean`](#scvi.distributions.ZeroInflatedNegativeBinomial.mean "scvi.distributions.ZeroInflatedNegativeBinomial.mean")                                  | Returns the mean of the distribution.     |
| [`support`](#scvi.distributions.ZeroInflatedNegativeBinomial.support "scvi.distributions.ZeroInflatedNegativeBinomial.support")                         |                                           |
| [`variance`](#scvi.distributions.ZeroInflatedNegativeBinomial.variance "scvi.distributions.ZeroInflatedNegativeBinomial.variance")                      | Returns the variance of the distribution. |
| [`zi_logits`](#scvi.distributions.ZeroInflatedNegativeBinomial.zi_logits "scvi.distributions.ZeroInflatedNegativeBinomial.zi_logits")                   | ZI logits.                                |
| [`zi_probs`](#scvi.distributions.ZeroInflatedNegativeBinomial.zi_probs "scvi.distributions.ZeroInflatedNegativeBinomial.zi_probs")                      |                                           |

## Methods table

|                                                                                                                                                |                               |
|------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| [`log_prob`](#scvi.distributions.ZeroInflatedNegativeBinomial.log_prob "scvi.distributions.ZeroInflatedNegativeBinomial.log_prob")(value)      | Log probability.              |
| [`sample`](#scvi.distributions.ZeroInflatedNegativeBinomial.sample "scvi.distributions.ZeroInflatedNegativeBinomial.sample")(\[sample_shape\]) | Sample from the distribution. |

## Attributes

ZeroInflatedNegativeBinomial.arg_constraints = {'mu': Optional(GreaterThanEq(lower_bound=0)), 'scale': Optional(GreaterThanEq(lower_bound=0)), 'theta': Optional(GreaterThanEq(lower_bound=0)), 'zi_logits': Optional(Real())}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L491-L496)

<!-- -->

ZeroInflatedNegativeBinomial.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L521-L524)

<!-- -->

ZeroInflatedNegativeBinomial.support = IntegerGreaterThan(lower_bound=0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L497-L497)

<!-- -->

ZeroInflatedNegativeBinomial.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L526-L529)

<!-- -->

ZeroInflatedNegativeBinomial.zi_logits[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L531-L534)
ZI logits.

<!-- -->

ZeroInflatedNegativeBinomial.zi_probs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L536-L538)

## Methods

ZeroInflatedNegativeBinomial.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L552-L565)
Log probability.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

ZeroInflatedNegativeBinomial.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L540-L550)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
