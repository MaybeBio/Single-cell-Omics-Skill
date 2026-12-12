# anndata.acc.ScopeAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html

class anndata.acc.ScopeAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*, *D: [AnnDataLikeMetadataOnly](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")*, *E = [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")*\](*\**, *ref_class*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L968-L988)  
Bases: [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")\[`R`, [`Never`](https://docs.python.org/3/library/typing.html#typing.Never "(in Python v3.15)"), `D`, `E`, `E`\]

Abstract base class for accessors to elements that contain an AnnData-like object.

Accessors for arrays in that object (created via [`AD`](#anndata.acc.ScopeAcc.AD "anndata.acc.ScopeAcc.AD")) have it as their [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

Attributes

abstract property AD: [AdAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")\[R\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L978-L984)  
Treat the element as a nested AnnData object, e.g. `A.uns['a'].AD.obs['x']`.

Its [`repr()`](https://docs.python.org/3/builtins/functions.html#repr "(in Python v3.15)") is used as the prefix of nested accessors’ [`repr()`](https://docs.python.org/3/builtins/functions.html#repr "(in Python v3.15)")s.

scope: [ScopeAcc](#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

abstractmethod get(*data*, *idx=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L986-L988)  
Get the referenced element.

Return type:  
`E`
