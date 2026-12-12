# anndata.acc.MapAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html

class anndata.acc.MapAcc\[*R: [RefAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")*, *M: [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")\] \| [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")\] = [Mapping](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")\]*\](*\**, *ref_acc_cls*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L184-L221)  
Bases: [`ABC`](https://docs.python.org/3/library/abc.html#abc.ABC "(in Python v3.15)")

Accessor for mapping containers.

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L192-L193)  
Accessor for the element whose `.AD` cast the mapping is in, see [`anndata.acc.RefAcc.scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

ref_acc_cls: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

abstractmethod \_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L195-L203)  
Get a reference accessor for mapped array.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The key of the mapped array.

Return type:  
`R`

container(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L211-L213)  
Get the AnnData object this accessor indexes into, see [`anndata.acc.RefAcc.container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container").

Return type:  
[`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")

get(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L205-L209)  
Get the referenced mapping from the AnnData object, e.g. `adata.obsm` for `A.obsm`.

Return type:  
`M`

isin(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L215-L221)  
Check if the referenced mapping is in the AnnData object and has entries.

E.g. `A.obsm.isin(adata)` is `True` if `adata.obsm` isn’t empty. Returns `False` if [`scope`](#anndata.acc.MapAcc.scope "anndata.acc.MapAcc.scope") isn’t in `data` or isn’t an AnnData object.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")
