# anndata.acc.ItemAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html

class anndata.acc.ItemAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*path*, *\**, *ref_class*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L991-L1075)  
Bases: [`ScopeAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc")\[`R`, [`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")\]

Accessor for (possibly nested) items in `.uns` (`A.`[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.uns "anndata.acc.AdAcc.uns")`[k]`).

Indexing it with a key descends further into the item (treating it as a mapping). It can’t create [reference](https://anndata.scverse.org/en/stable/accessors.html#term-reference)s itself, as items in `.uns` aren’t aligned to any dimension, but it can be cast into a type with arrays inside (`.AD`, `.DF`).

Examples

    >>> from anndata.acc import A, ItemAcc
    >>> assert isinstance(A.uns["foo"], ItemAcc)
    >>> A.uns["foo"]["bar"]
    A.uns['foo']['bar']
    >>> A.uns["baz"].AD.obs["x"]
    A.uns['baz'].AD.obs['x']
    >>> A.uns["df"].DF["col"]
    A.uns['df'].DF['col']

Attributes

property AD: [AdAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")\[R\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1028-L1031)  
Treat the item as a nested AnnData object, e.g. `A.uns['a'].AD.obs['x']`.

property DF: [DFAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")\[R\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1033-L1036)  
Treat the item as a data frame, e.g. `A.uns['a'].DF['col']`.

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

path: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), ...\]  
Keys leading to the item, e.g. `A.uns['a']['b'].path == ('a', 'b')`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1015-L1026)  
Get an accessor for an item nested in this one, e.g. `A.uns['a']['b']`.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The key of the nested item.

Return type:  
[`Self`](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)")

dims(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1038-L1040)  
Get along which dimensions the referenced array is.

Return type:  
[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

get(*data*, *idx=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1059-L1066)  
Get the referenced element.

Return type:  
[`object`](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")

idx_repr(*idx*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1045-L1046)  
Get a string representation of the index.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

isin(*data*, *idx=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1048-L1057)  
Check if the referenced array is in the AnnData object.

Returns `False` if [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") (or [`frame_acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")) isn’t in `data` or doesn’t have the type this accessor casts it to (`.AD`/`.DF`).

The base implementation only checks [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"). Subclasses should return `False` if `super().isin(data, idx)` does, so [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") won’t fail afterwards.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

set(*data*, *idx*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1068-L1075)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
