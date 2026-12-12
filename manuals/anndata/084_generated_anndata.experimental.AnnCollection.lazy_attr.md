# anndata.experimental.AnnCollection.lazy_attr

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.lazy_attr.html

AnnCollection.lazy_attr(*attr*, *key=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L948-L955)  
Get a subsettable key from an attribute (array-like) or an attribute.

Returns a LazyAttrData object which provides subsetting over the specified attribute (`.obs` or `.obsm`) or over a key from this attribute. In the latter case, it acts as a lazy array.

Return type:  
`LazyAttrData`
