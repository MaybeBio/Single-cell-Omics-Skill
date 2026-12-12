# anndata.acc.LayerMapAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerMapAcc.html

class anndata.acc.LayerMapAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*\**, *ref_acc_cls=\<class 'anndata.acc.LayerAcc'\>*, *scope=None*, *ref_class*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L461-L499)  
Bases: [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc")\[[`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc"), MutableMapping\[str \| None, AlignedArray\]\]

Accessor for layers (`A.`[`layers`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.layers "anndata.acc.AdAcc.layers")).

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast the mapping is in, see [`anndata.acc.RefAcc.scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L471-L482)  
Get a reference accessor for a layer.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
The layer’s key, or `None` for [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X") (see [`AdAcc.X`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.X "anndata.acc.AdAcc.X")).

Return type:  
[`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\]

get(*adata*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L487-L493)  
Get the referenced mapping from the AnnData object, e.g. `adata.obsm` for `A.obsm`.

Return type:  
[`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray")\]

isin(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L495-L499)  
Check if the referenced mapping is in the AnnData object and has entries.

E.g. `A.obsm.isin(adata)` is `True` if `adata.obsm` isn’t empty. Returns `False` if [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc.scope "anndata.acc.MapAcc.scope") isn’t in `data` or isn’t an AnnData object.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")
