# anndata.types.AnnDataLikeMetadataOnly

> Source: https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html

classanndata.types.AnnDataLikeMetadataOnly(**args*, ***kwargs*)[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/types.py#L103-L157)

The AnnData API excluding data matrices.

This can be used for `isinstance()` checks in code that only accesses metadata. Indexing with a bare `str` is not portable: [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData) selects an observation, [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData) a modality.

Attributes

| n_vars |  |
|--------|--|
| obs |  |
| obs_names |  |
| obsm |  |
| obsp |  |
| shape | (n_obs,n_vars,...), implementations may have more dimensions. |
| uns |  |
| var |  |
| var_names |  |
| varm |  |
| varp |  |

Methods

| __len__() |  |
|-----------|--|
| __setitem__(index, value) |  |
