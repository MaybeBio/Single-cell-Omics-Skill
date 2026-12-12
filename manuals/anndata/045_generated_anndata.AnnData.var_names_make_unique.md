# anndata.AnnData.var_names_make_unique

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names_make_unique.html

AnnData.var_names_make_unique(*join='-'*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1688-L1690)  
Makes the index unique by appending a number string to each duplicate index element: ‘1’, ‘2’, etc.

If a tentative name created by the algorithm already exists in the index, it tries the next integer in the sequence.

The first occurrence of a non-unique value is ignored.

Parameters:  
**join** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The connecting string between name and integer.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Examples

    >>> from anndata import AnnData
    >>> adata = AnnData(np.ones((2, 3)), var=pd.DataFrame(index=["a", "a", "b"]))
    >>> adata.var_names.astype("string")
    Index(['a', 'a', 'b'], dtype='string')
    >>> adata.var_names_make_unique()
    >>> adata.var_names.astype("string")
    Index(['a', 'a-1', 'b'], dtype='string')
