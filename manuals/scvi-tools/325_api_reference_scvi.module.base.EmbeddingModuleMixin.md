# scvi.module.base.EmbeddingModuleMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html

# scvi.module.base.EmbeddingModuleMixin

class scvi.module.base.EmbeddingModuleMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L8-L50)
Bases:

Mixin class for initializing and using embeddings in a module.

## Attributes table

|                                                                                                                                     |                           |
|-------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| [`embeddings_dict`](#scvi.module.base.EmbeddingModuleMixin.embeddings_dict "scvi.module.base.EmbeddingModuleMixin.embeddings_dict") | Dictionary of embeddings. |

## Methods table

|                                                                                                                                                                |                                        |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| [`add_embedding`](#scvi.module.base.EmbeddingModuleMixin.add_embedding "scvi.module.base.EmbeddingModuleMixin.add_embedding")(key, embedding\[, overwrite\])   | Add an embedding to the module.        |
| [`compute_embedding`](#scvi.module.base.EmbeddingModuleMixin.compute_embedding "scvi.module.base.EmbeddingModuleMixin.compute_embedding")(key, indices)        | Forward pass for an embedding.         |
| [`get_embedding`](#scvi.module.base.EmbeddingModuleMixin.get_embedding "scvi.module.base.EmbeddingModuleMixin.get_embedding")(key)                             | Get an embedding from the module.      |
| [`init_embedding`](#scvi.module.base.EmbeddingModuleMixin.init_embedding "scvi.module.base.EmbeddingModuleMixin.init_embedding")(key, num_embeddings\[, ...\]) | Initialize an embedding in the module. |
| [`remove_embedding`](#scvi.module.base.EmbeddingModuleMixin.remove_embedding "scvi.module.base.EmbeddingModuleMixin.remove_embedding")(key)                    | Remove an embedding from the module.   |

## Attributes

EmbeddingModuleMixin.embeddings_dict[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L11-L16)
Dictionary of embeddings.

## Methods

EmbeddingModuleMixin.add_embedding(*key*, *embedding*, *overwrite=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L18-L22)
Add an embedding to the module.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

EmbeddingModuleMixin.compute_embedding(*key*, *indices*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L46-L50)
Forward pass for an embedding.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

EmbeddingModuleMixin.get_embedding(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L30-L34)
Get an embedding from the module.

Return type:
[`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn._embedding.Embedding")

<!-- -->

EmbeddingModuleMixin.init_embedding(*key*, *num_embeddings*, *embedding_dim=5*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L36-L44)
Initialize an embedding in the module.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

EmbeddingModuleMixin.remove_embedding(*key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_embedding_mixin.py#L24-L28)
Remove an embedding from the module.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
