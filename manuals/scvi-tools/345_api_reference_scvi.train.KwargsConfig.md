# scvi.train.KwargsConfig

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.KwargsConfig.html

# scvi.train.KwargsConfig

class scvi.train.KwargsConfig(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L20-L25)
Bases: [`Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol "(in Python v3.15)")

Protocol for config objects that can be expanded into kwargs.

## Methods table

|                                                                                         |                                                                    |
|-----------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| [`to_kwargs`](#scvi.train.KwargsConfig.to_kwargs "scvi.train.KwargsConfig.to_kwargs")() | Return keyword arguments compatible with a downstream constructor. |

## Methods

KwargsConfig.to_kwargs()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/train/_config.py#L24-L25)
Return keyword arguments compatible with a downstream constructor.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
