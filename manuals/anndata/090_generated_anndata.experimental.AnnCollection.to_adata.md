# anndata.experimental.AnnCollection.to_adata

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.to_adata.html

AnnCollection.to_adata()[[source]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L921-L946)

Convert this AnnCollection object to an AnnData object.

The AnnData object won’t have `.X`, only `.obs` and `.obsm`.

Return type:

[`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData)
