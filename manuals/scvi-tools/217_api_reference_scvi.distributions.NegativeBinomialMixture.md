# scvi.distributions.NegativeBinomialMixture

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html

# scvi.distributions.NegativeBinomialMixture

class scvi.distributions.NegativeBinomialMixture(*mu1*, *mu2*, *theta1*, *mixture_logits*, *theta2=None*, *validate_args=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L568-L687)
Bases: [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Negative binomial mixture distribution.

See [`NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial") for further description of parameters.

Parameters:
**mu1** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the component 1 distribution.

**mu2** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the component 2 distribution.

**theta1** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Inverse dispersion for component 1.

**mixture_logits** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Logits scale probability of belonging to component 1.

**theta2** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") (default: `None`)
Inverse dispersion for component 2. If `None`, assumed to be equal to `theta1`.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Raise ValueError if arguments do not match constraints

## Attributes table

|                                                                                                                                               |                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [`arg_constraints`](#scvi.distributions.NegativeBinomialMixture.arg_constraints "scvi.distributions.NegativeBinomialMixture.arg_constraints") |                                       |
| [`mean`](#scvi.distributions.NegativeBinomialMixture.mean "scvi.distributions.NegativeBinomialMixture.mean")                                  | Returns the mean of the distribution. |
| [`mixture_probs`](#scvi.distributions.NegativeBinomialMixture.mixture_probs "scvi.distributions.NegativeBinomialMixture.mixture_probs")       |                                       |
| [`support`](#scvi.distributions.NegativeBinomialMixture.support "scvi.distributions.NegativeBinomialMixture.support")                         |                                       |

## Methods table

|                                                                                                                                                 |                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| [`get_normalized`](#scvi.distributions.NegativeBinomialMixture.get_normalized "scvi.distributions.NegativeBinomialMixture.get_normalized")(key) |                               |
| [`log_prob`](#scvi.distributions.NegativeBinomialMixture.log_prob "scvi.distributions.NegativeBinomialMixture.log_prob")(value)                 | Log probability.              |
| [`sample`](#scvi.distributions.NegativeBinomialMixture.sample "scvi.distributions.NegativeBinomialMixture.sample")(\[sample_shape\])            | Sample from the distribution. |

## Attributes

NegativeBinomialMixture.arg_constraints = {'mixture_logits': Real(), 'mixture_probs': HalfOpenInterval(lower_bound=0.0, upper_bound=1.0), 'mu1': GreaterThanEq(lower_bound=0), 'mu2': GreaterThanEq(lower_bound=0), 'theta1': GreaterThanEq(lower_bound=0)}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L592-L598)

<!-- -->

NegativeBinomialMixture.mean[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L625-L628)

<!-- -->

NegativeBinomialMixture.mixture_probs[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L638-L640)

<!-- -->

NegativeBinomialMixture.support = IntegerGreaterThan(lower_bound=0)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L599-L599)

## Methods

NegativeBinomialMixture.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L630-L636)
Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

NegativeBinomialMixture.log_prob(*value*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L667-L687)
Log probability.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

NegativeBinomialMixture.sample(*sample_shape=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L642-L665)
Sample from the distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
