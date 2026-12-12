# anndata.ImplicitModificationWarning

> Source: https://anndata.scverse.org/en/stable/generated/anndata.ImplicitModificationWarning.html

exception anndata.ImplicitModificationWarning[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_warnings.py#L29-L39)  
Raised whenever initializing an object or assigning a property changes the type of a part of a parameter or the value being assigned.

Examples

    >>> import pandas as pd
    >>> adata = AnnData(obs=pd.DataFrame(index=[0, 1, 2]))
    ImplicitModificationWarning: Transforming to str index.
