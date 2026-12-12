# anndata.AnnData.to_df

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.to_df.html

AnnData.to_df(*layer=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1391-L1417)  
Generate shallow [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)").

The data matrix [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X") is returned as [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), where [`obs_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs_names.html#anndata.AnnData.obs_names "anndata.AnnData.obs_names") initializes the index, and [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "anndata.AnnData.var_names") the columns.

No annotations are maintained in the returned object.

Parameters:  
**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Key for `.layers`.

Return type:  
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
Pandas DataFrame of specified data matrix.
