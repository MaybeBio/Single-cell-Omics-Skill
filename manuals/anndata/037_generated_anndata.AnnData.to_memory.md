# anndata.AnnData.to_memory

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.to_memory.html

AnnData.to_memory(*\**, *copy=False*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1494-L1523)  
Return a new AnnData object with all non-in-memory arrays loaded into memory.

Parameters:  
**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Whether the arrays that are already in-memory should be copied.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData")

Example

    import anndata
    backed = anndata.io.read_h5ad("file.h5ad", backed="r")
    mem = backed[backed.obs["cluster"] == "a", :].to_memory()
