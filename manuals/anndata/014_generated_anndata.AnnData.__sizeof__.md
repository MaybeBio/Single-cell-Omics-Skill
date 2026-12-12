# anndata.AnnData.__sizeof__

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.__sizeof__.html

# anndata.AnnData.\_\_sizeof\_\_

AnnData.\_\_sizeof\_\_(*\**, *show_stratified=False*, *with_disk=False*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L532-L587)  
Get the size of the object’s data in bytes.

[`sys.getsizeof()`](https://docs.python.org/3/library/sys.html#sys.getsizeof "(in Python v3.15)") calls this with the default arguments.

Parameters:  
**show_stratified** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Print the size of each non-empty element (`X`, `obs`, `layers`, …).

**with_disk** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Count arrays backed on disk with their full size instead of the size of their in-memory handles.

Return type:  
[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
