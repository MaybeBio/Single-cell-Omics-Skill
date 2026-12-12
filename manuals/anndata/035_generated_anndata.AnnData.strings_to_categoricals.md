# anndata.AnnData.strings_to_categoricals

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.strings_to_categoricals.html

AnnData.strings_to_categoricals(*df=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1274-L1328)  
Transform string annotations to categoricals.

Only affects string annotations that lead to less categories than the total number of observations.

Parameters:  
**df** [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
If `df` is `None`, modifies both [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "anndata.AnnData.obs") and [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "anndata.AnnData.var"), otherwise modifies `df` inplace.

Notes

Turns the view of an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") into an actual [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData").
