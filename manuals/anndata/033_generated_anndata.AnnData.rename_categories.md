# anndata.AnnData.rename_categories

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.rename_categories.html

AnnData.rename_categories(*key*, *categories*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1216-L1272)  
Rename categories of annotation `key` in [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "anndata.AnnData.obs"), [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "anndata.AnnData.var"), and [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "anndata.AnnData.uns").

Deprecated: The method rename_categories is deprecated and will be removed in the future. Use \`adata.obs\[key\] = adata.obs\[key\].cat.rename_categories(categories)\` instead.

Deprecated since version 0.14: Use `adata.obs[key] = adata.obs[key].cat.rename_categories(categories)` instead.

Only supports passing a list/array-like `categories` argument.

Besides calling `self.obs[key].cat.categories = categories` – similar for [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "anndata.AnnData.var") - this also renames categories in unstructured annotation that uses the categorical annotation `key`.

Parameters:  
**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Key for observations or variables annotation.

**categories** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]  
New categories, the same number as the old categories.
