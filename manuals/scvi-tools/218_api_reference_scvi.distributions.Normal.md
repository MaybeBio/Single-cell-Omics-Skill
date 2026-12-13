# scvi.distributions.Normal

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Normal.html

# scvi.distributions.Normal

class scvi.distributions.Normal(*mu*, *scale*, *validate_args=None*, *normal_mu=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_normal.py#L13-L49)
Bases: [`Normal`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.normal.Normal "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Normal distribution.

Parameters:
**mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
loc of the Normal distribution.

**scale** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
scale of the Normal distribution.

**validate_args** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
whether to validate input.

**normal_mu** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") (default: `None`)
Normalized mean expression of the distribution. This optional parameter is not used in any computations but allows storing normalization expression levels.

## Attributes table

## Methods table

|                                                                                                               |     |
|---------------------------------------------------------------------------------------------------------------|-----|
| [`get_normalized`](#scvi.distributions.Normal.get_normalized "scvi.distributions.Normal.get_normalized")(key) |     |

## Attributes

## Methods

Normal.get_normalized(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/distributions/_normal.py#L43-L49)
Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
