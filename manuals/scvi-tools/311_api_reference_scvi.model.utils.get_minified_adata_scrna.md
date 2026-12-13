# scvi.model.utils.get_minified_adata_scrna

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.utils.get_minified_adata_scrna.html

# scvi.model.utils.get_minified_adata_scrna

scvi.model.utils.get_minified_adata_scrna(*adata_manager*, *keep_count_data=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/utils/_minification.py#L16-L40)
Returns a minified AnnData.

Parameters:
**adata_manager** [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")
Manager with original AnnData, of which we want to create a minified version.

**keep_count_data** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, the count data is kept in the minified data. If False, the count data is removed.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
