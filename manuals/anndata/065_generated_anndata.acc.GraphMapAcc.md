# anndata.acc.GraphMapAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphMapAcc.html

class anndata.acc.GraphMapAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*dim*, *\**, *ref_acc_cls=\<class 'anndata.acc.GraphAcc'\>*, *scope=None*, *ref_class*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L935-L965)  
Bases: [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc")\[[`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc"), PairwiseArrays \| PairwiseArraysView\]

Accessor for graph containers (`A.`[`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsp "anndata.acc.AdAcc.obsp")/`A.`[`varp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varp "anndata.acc.AdAcc.varp")).

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast the mapping is in, see [`anndata.acc.RefAcc.scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope").

dim: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['obs', 'var'\]  
Axis this accessor refers to, e.g. `A.obsp.dim == 'obs'`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L946-L957)  
Get a reference accessor for a graph, e.g. `A.obsp["distances"]`.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The graph’s key.

Return type:  
[`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\]

get(*adata*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L962-L965)  
Get the referenced mapping from the AnnData object, e.g. `adata.obsm` for `A.obsm`.

Return type:  
[`PairwiseArrays`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [`PairwiseArraysView`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")
