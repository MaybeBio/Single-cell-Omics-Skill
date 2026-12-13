# scvi.external.scviva.NicheLossOutput

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.scviva.NicheLossOutput.html

# scvi.external.scviva.NicheLossOutput

class scvi.external.scviva.NicheLossOutput(*loss*, *reconstruction_loss=None*, *kl_local=None*, *kl_global=None*, *classification_loss=None*, *logits=None*, *true_labels=None*, *extra_metrics=dict()*, *n_obs_minibatch=None*, *reconstruction_loss_sum=None*, *kl_local_sum=None*, *kl_global_sum=None*, *composition_loss=None*, *niche_loss=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L621-L638)
Bases: [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

Modify loss output to record niche losses.

## Attributes table

|                                                                                                                                      |     |
|--------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`composition_loss`](#scvi.external.scviva.NicheLossOutput.composition_loss "scvi.external.scviva.NicheLossOutput.composition_loss") |     |
| [`niche_loss`](#scvi.external.scviva.NicheLossOutput.niche_loss "scvi.external.scviva.NicheLossOutput.niche_loss")                   |     |
| [`loss`](#scvi.external.scviva.NicheLossOutput.loss "scvi.external.scviva.NicheLossOutput.loss")                                     |     |
| [`extra_metrics`](#scvi.external.scviva.NicheLossOutput.extra_metrics "scvi.external.scviva.NicheLossOutput.extra_metrics")          |     |

## Methods table

## Attributes

NicheLossOutput.composition_loss: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L625-L625)

<!-- -->

NicheLossOutput.niche_loss: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L626-L626)

<!-- -->

NicheLossOutput.loss

<!-- -->

NicheLossOutput.extra_metrics

## Methods
