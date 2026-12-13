# scvi.model.base.EmbeddingMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.EmbeddingMixin.html

# scvi.model.base.EmbeddingMixin

class scvi.model.base.EmbeddingMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_embedding_mixin.py#L15-L38)
Mixin class for initializing and using embeddings in a model.

Must be used with a module that inherits from [`EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base.EmbeddingModuleMixin").

## Methods table

|                                                                                                                                                                           |                                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| [`get_batch_representation`](#scvi.model.base.EmbeddingMixin.get_batch_representation "scvi.model.base.EmbeddingMixin.get_batch_representation")(\[adata, indices, ...\]) | Get the batch representation for a given set of indices. |

## Methods

EmbeddingMixin.get_batch_representation(*adata=None*, *indices=None*, *batch_size=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_embedding_mixin.py#L22-L38)
Get the batch representation for a given set of indices.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")
