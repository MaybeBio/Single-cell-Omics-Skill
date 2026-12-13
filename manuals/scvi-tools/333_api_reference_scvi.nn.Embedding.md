# scvi.nn.Embedding

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html

# scvi.nn.Embedding

class scvi.nn.Embedding(*num_embeddings*, *embedding_dim*, *padding_idx=None*, *max_norm=None*, *norm_type=2.0*, *scale_grad_by_freq=False*, *sparse=False*, *\_weight=None*, *\_freeze=False*, *device=None*, *dtype=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_embedding.py#L29-L98)
Bases: [`Embedding`](https://docs.pytorch.org/docs/master/generated/torch.nn.modules.sparse.Embedding.html#torch.nn.modules.sparse.Embedding "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Embedding layer with utility methods for extending.

## Attributes table

|                                                                                                      |     |
|------------------------------------------------------------------------------------------------------|-----|
| [`num_embeddings`](#scvi.nn.Embedding.num_embeddings "scvi.nn.Embedding.num_embeddings")             |     |
| [`embedding_dim`](#scvi.nn.Embedding.embedding_dim "scvi.nn.Embedding.embedding_dim")                |     |
| [`padding_idx`](#scvi.nn.Embedding.padding_idx "scvi.nn.Embedding.padding_idx")                      |     |
| [`max_norm`](#scvi.nn.Embedding.max_norm "scvi.nn.Embedding.max_norm")                               |     |
| [`norm_type`](#scvi.nn.Embedding.norm_type "scvi.nn.Embedding.norm_type")                            |     |
| [`scale_grad_by_freq`](#scvi.nn.Embedding.scale_grad_by_freq "scvi.nn.Embedding.scale_grad_by_freq") |     |
| [`weight`](#scvi.nn.Embedding.weight "scvi.nn.Embedding.weight")                                     |     |
| [`freeze`](#scvi.nn.Embedding.freeze "scvi.nn.Embedding.freeze")                                     |     |
| [`sparse`](#scvi.nn.Embedding.sparse "scvi.nn.Embedding.sparse")                                     |     |
| [`training`](#scvi.nn.Embedding.training "scvi.nn.Embedding.training")                               |     |

## Methods table

|                                                                                                    |                                                                                                       |
|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| [`extend`](#scvi.nn.Embedding.extend "scvi.nn.Embedding.extend")(embedding, init\[, freeze_prev\]) | Factory class method for extending an existing [`Embedding`](#scvi.nn.Embedding "scvi.nn.Embedding"). |

## Attributes

Embedding.num_embeddings: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

<!-- -->

Embedding.embedding_dim: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

<!-- -->

Embedding.padding_idx: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

Embedding.max_norm: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

Embedding.norm_type: [float](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")

<!-- -->

Embedding.scale_grad_by_freq: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

<!-- -->

Embedding.weight: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

Embedding.freeze: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

<!-- -->

Embedding.sparse: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

<!-- -->

Embedding.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

classmethod Embedding.extend(*embedding*, *init*, *freeze_prev=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_embedding.py#L32-L86)
Factory class method for extending an existing [`Embedding`](#scvi.nn.Embedding "scvi.nn.Embedding").

Initializes new embeddings with random values or copies from the original embedding.

Parameters:
**embedding** [`Embedding`](#scvi.nn.Embedding "scvi.nn._embedding.Embedding")
Embedding layer to extend. Not modified in-place as a new instance is returned.

**init** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
If an `int`, specifies the number of new random embeddings to initialize with [`normal_()`](https://docs.pytorch.org/docs/master/nn.init.html#torch.nn.init.normal_ "(in PyTorch main (2.13.0a0+git7e49a76 ))"). If a `list[int]`, initializes `len(init)` new embeddings with the values of the given indices in the original embedding.

**freeze_prev** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, gradients for the original embeddings are set to zero.

Return type:
[`Embedding`](#scvi.nn.Embedding "scvi.nn._embedding.Embedding")

Returns:
New [`Embedding`](#scvi.nn.Embedding "scvi.nn.Embedding") instance with [`num_embeddings`](#scvi.nn.Embedding.num_embeddings "scvi.nn.Embedding.num_embeddings") increased by the specified `init` and with gradients frozen for the first `embedding.num_embeddings` entries if `freeze_prev` is `True`.
