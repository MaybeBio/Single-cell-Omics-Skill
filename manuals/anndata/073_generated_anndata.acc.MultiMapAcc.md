# anndata.acc.MultiMapAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiMapAcc.html

class anndata.acc.MultiMapAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*dim*, *\**, *ref_acc_cls=\<class 'anndata.acc.MultiAcc'\>*, *scope=None*, *ref_class*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L789-L817)  
Bases: [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc")\[[`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc"), AxisArrays \| AxisArraysView\]

Accessor for multi-dimensional array containers (`A.`[`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsm "anndata.acc.AdAcc.obsm")/`A.`[`varm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varm "anndata.acc.AdAcc.varm")).

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast the mapping is in, see [`anndata.acc.RefAcc.scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

dim: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['obs', 'var'\]  
Dimension this accessor refers to, e.g. `A.obsm.dim == 'obs'`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L800-L811)  
Get a reference accessor for an array, e.g. `A.obsm["pca"]`.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The array’s key.

Return type:  
[`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\]

get(*adata*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L816-L817)  
Get the referenced mapping from the AnnData object, e.g. `adata.obsm` for `A.obsm`.

Return type:  
[`AxisArrays`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [`AxisArraysView`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")
