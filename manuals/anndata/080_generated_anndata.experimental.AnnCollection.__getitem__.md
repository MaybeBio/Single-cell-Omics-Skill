# anndata.experimental.AnnCollection.__getitem__

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.__getitem__.html

# anndata.experimental.AnnCollection.\_\_getitem\_\_

AnnCollection.\_\_getitem\_\_(*index*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L834-L851)  
Lazily subset the collection.

Parameters:  
**index** [`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index")  
An [`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index") along observations and variables, as for [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData").

Return type:  
[`AnnCollectionView`](https://anndata.scverse.org/en/stable/api.html#anndata.experimental.AnnCollectionView "anndata.experimental.AnnCollectionView")

Returns:  
A view that only loads data from the underlying objects when accessed. Use its `to_adata` method to get an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") object.
