# anndata.AnnData.raw

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.raw.html

property AnnData.raw: Raw \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L724-L768)  
Store raw version of [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X") and [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "anndata.AnnData.var") as `.raw.X` and `.raw.var`.

The [`raw`](#anndata.AnnData.raw "anndata.AnnData.raw") attribute is initialized with the current content of an object by setting:

    adata.raw = adata.copy()

Its content can be deleted:

    adata.raw = None
    # or
    del adata.raw

Upon slicing an AnnData object along the obs (row) axis, [`raw`](#anndata.AnnData.raw "anndata.AnnData.raw") is also sliced. Slicing an AnnData object along the vars (columns) axis leaves [`raw`](#anndata.AnnData.raw "anndata.AnnData.raw") unaffected. Note that you can call:

    adata.raw[:, 'orig_variable_name'].X

to retrieve the data associated with a variable that might have been filtered out or “compressed away” in [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X").

Setter accepts:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
