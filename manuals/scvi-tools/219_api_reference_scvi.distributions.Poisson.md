# scvi.distributions.Poisson

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Poisson.html

# scvi.distributions.Poisson

class scvi.distributions.Poisson(*rate*, *validate_args=None*, *scale=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L287-L320)
Bases: [`Poisson`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.poisson.Poisson "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Poisson distribution.

Parameters:
**rate** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
rate of the Poisson distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
whether to validate input.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") (default: `None`)
Normalized mean expression of the distribution. This optional parameter is not used in any computations but allows storing normalization expression levels.

## Attributes table

## Methods table

|                                                                                                                 |     |
|-----------------------------------------------------------------------------------------------------------------|-----|
| [`get_normalized`](#scvi.distributions.Poisson.get_normalized "scvi.distributions.Poisson.get_normalized")(key) |     |

## Attributes

## Methods

Poisson.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_negative_binomial.py#L314-L320)
Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
