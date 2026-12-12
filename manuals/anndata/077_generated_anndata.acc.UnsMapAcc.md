# anndata.acc.UnsMapAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.UnsMapAcc.html

class anndata.acc.UnsMapAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*\**, *ref_acc_cls=\<class 'anndata.acc.ItemAcc'\>*, *scope=None*, *ref_class*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1078-L1103)  
Bases: [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc")\[[`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc"), MutableMapping\[str, Any\]\]

Accessor for unstructured metadata (`A.`[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.uns "anndata.acc.AdAcc.uns")).

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast the mapping is in, see [`anndata.acc.RefAcc.scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1086-L1097)  
Get an accessor for an item, e.g. `A.uns["foo"]`.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The item’s key.

Return type:  
[`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\]

get(*adata*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1102-L1103)  
Get the referenced mapping from the AnnData object, e.g. `adata.obsm` for `A.obsm`.

Return type:  
[`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
