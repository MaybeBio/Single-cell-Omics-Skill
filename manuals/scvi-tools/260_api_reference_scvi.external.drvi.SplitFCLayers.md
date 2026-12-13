# scvi.external.drvi.SplitFCLayers

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.SplitFCLayers.html

# scvi.external.drvi.SplitFCLayers

class scvi.external.drvi.SplitFCLayers(*\*args*, *n_split=1*, *reuse_weights*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_base_components.py#L17-L108)
Bases: [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn._base_components.FCLayers")

Fully-connected layers that process several latent splits in parallel.

A thin subclass of [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers") for DRVI’s additive decoder. The input is a 3D tensor of shape `(n_obs, n_split, n_features)` (one independent “split” per channel) instead of the usual 2D `(n_obs, n_features)`. Only small construction/application seams of [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers") are overridden; `forward` and `set_online_update_hooks` (the scArches hooks) are inherited unchanged.

Parameters:
**n_split** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of parallel splits (channels) carried in the second tensor dimension.

**reuse_weights** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")
Per-layer weight-sharing across splits: either a single bool applied to every layer, or a sequence of bools with one entry per layer (length `n_layers`). `True` → that layer is a single shared [`Linear`](https://docs.pytorch.org/docs/master/generated/torch.nn.Linear.html#torch.nn.Linear "(in PyTorch main (2.13.0a0+git7e49a76 ))") (broadcast over the split dimension); `False` → per-split weights via [`StackedLinearLayer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.StackedLinearLayer.html#scvi.external.drvi.StackedLinearLayer "scvi.external.drvi.StackedLinearLayer").

**\*\*kwargs**
Keyword arguments for [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

## Attributes table

|                                                                                                      |     |
|------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.drvi.SplitFCLayers.training "scvi.external.drvi.SplitFCLayers.training") |     |

## Methods table

## Attributes

SplitFCLayers.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods
