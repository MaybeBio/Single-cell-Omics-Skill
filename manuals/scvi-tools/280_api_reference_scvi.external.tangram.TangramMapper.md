# scvi.external.tangram.TangramMapper

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.tangram.TangramMapper.html

# scvi.external.tangram.TangramMapper

class scvi.external.tangram.TangramMapper(*n_obs_sc*, *n_obs_sp*, *lambda_g1=1.0*, *lambda_d=0.0*, *lambda_g2=0.0*, *lambda_r=0.0*, *lambda_count=1.0*, *lambda_f_reg=1.0*, *constrained=False*, *target_count=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/tangram/_module.py#L35-L164)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Torch Tangram Mapper Model.

## Attributes table

|                                                                                                            |     |
|------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.tangram.TangramMapper.training "scvi.external.tangram.TangramMapper.training") |     |

## Methods table

|                                                                                                                                 |                              |
|---------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| [`generative`](#scvi.external.tangram.TangramMapper.generative "scvi.external.tangram.TangramMapper.generative")()              | No generative model here.    |
| [`inference`](#scvi.external.tangram.TangramMapper.inference "scvi.external.tangram.TangramMapper.inference")()                 | Run inference model.         |
| [`loss`](#scvi.external.tangram.TangramMapper.loss "scvi.external.tangram.TangramMapper.loss")(tensors, inference_outputs, ...) | Compute loss.                |
| [`sample`](#scvi.external.tangram.TangramMapper.sample "scvi.external.tangram.TangramMapper.sample")(\*args, \*\*kwargs)        | Not implemented for Tangram. |

## Attributes

TangramMapper.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

TangramMapper.generative()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/tangram/_module.py#L83-L85)
No generative model here.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

TangramMapper.inference()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/tangram/_module.py#L72-L74)
Run inference model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

TangramMapper.loss(*tensors*, *inference_outputs*, *generative_outputs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/tangram/_module.py#L87-L160)
Compute loss.

<!-- -->

TangramMapper.sample(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/tangram/_module.py#L162-L164)
Not implemented for Tangram.
