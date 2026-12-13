# scvi.distributions.ZeroInflatedGamma

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedGamma.html

# scvi.distributions.ZeroInflatedGamma

class scvi.distributions.ZeroInflatedGamma(*concentration*, *rate*, *zi_logits*, *scale=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L21-L191)
Bases: [`Gamma`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.gamma.Gamma "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Zero-inflated Gamma distribution.

A mixture distribution of a point mass at zero and a Gamma distribution. This is ideal for continuous positive data with excess zeros.

In the (`concentration`, `rate`, `zi_logits`) parameterization, samples are generated as follows:

1.  \\\pi = \textrm{sigmoid}(\texttt{zi\\logits})\\

2.  \\b \sim \textrm{Bernoulli}(\pi)\\

3.  If \\b = 1\\: \\x = 0\\

4.  If \\b = 0\\: \\x \sim \textrm{Gamma}(\alpha, \beta)\\

The probability density function is:

\\\begin{split}f(x; \alpha, \beta, \pi) = \begin{cases} \pi & \text{if } x = 0 \\ (1 - \pi) \cdot f\_{\Gamma}(x) & \text{if } x \> 0 \end{cases}\end{split}\\

where \\f\_{\Gamma}(x; \alpha, \beta) = \frac{\beta^\alpha}{\Gamma(\alpha)} x^{\alpha-1} e^{-\beta x}\\ is the Gamma density.

Parameters:
**concentration** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Shape parameter (α \> 0) of the Gamma distribution.

**rate** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Rate parameter (β \> 0) of the Gamma distribution.

**zi_logits** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Logits scale of zero inflation probability.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Normalized mean expression of the distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints.

## Attributes table

|                                                                                                                                   |                                             |
|-----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`arg_constraints`](#scvi.distributions.ZeroInflatedGamma.arg_constraints "scvi.distributions.ZeroInflatedGamma.arg_constraints") |                                             |
| [`mean`](#scvi.distributions.ZeroInflatedGamma.mean "scvi.distributions.ZeroInflatedGamma.mean")                                  | Mean of the zero-inflated distribution.     |
| [`support`](#scvi.distributions.ZeroInflatedGamma.support "scvi.distributions.ZeroInflatedGamma.support")                         |                                             |
| [`variance`](#scvi.distributions.ZeroInflatedGamma.variance "scvi.distributions.ZeroInflatedGamma.variance")                      | Variance of the zero-inflated distribution. |
| [`zi_logits`](#scvi.distributions.ZeroInflatedGamma.zi_logits "scvi.distributions.ZeroInflatedGamma.zi_logits")                   | ZI logits.                                  |
| [`zi_probs`](#scvi.distributions.ZeroInflatedGamma.zi_probs "scvi.distributions.ZeroInflatedGamma.zi_probs")                      | ZI probabilities.                           |

## Methods table

|                                                                                                                                     |                               |
|-------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| [`get_normalized`](#scvi.distributions.ZeroInflatedGamma.get_normalized "scvi.distributions.ZeroInflatedGamma.get_normalized")(key) | Get normalized values.        |
| [`log_prob`](#scvi.distributions.ZeroInflatedGamma.log_prob "scvi.distributions.ZeroInflatedGamma.log_prob")(value)                 | Log probability.              |
| [`sample`](#scvi.distributions.ZeroInflatedGamma.sample "scvi.distributions.ZeroInflatedGamma.sample")(\[sample_shape\])            | Sample from the distribution. |

## Attributes

ZeroInflatedGamma.arg_constraints = {'concentration': Optional(GreaterThan(lower_bound=0)), 'rate': Optional(GreaterThan(lower_bound=0)), 'zi_logits': Optional(Real())}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L64-L68)

<!-- -->

ZeroInflatedGamma.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L89-L94)
Mean of the zero-inflated distribution.

<!-- -->

ZeroInflatedGamma.support = GreaterThanEq(lower_bound=0.0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L69-L69)

<!-- -->

ZeroInflatedGamma.variance[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L96-L102)
Variance of the zero-inflated distribution.

<!-- -->

ZeroInflatedGamma.zi_logits[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L104-L107)
ZI logits.

<!-- -->

ZeroInflatedGamma.zi_probs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L109-L112)
ZI probabilities.

## Methods

ZeroInflatedGamma.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L114-L123)
Get normalized values.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

ZeroInflatedGamma.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L146-L191)
Log probability.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

ZeroInflatedGamma.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_gamma.py#L125-L144)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
