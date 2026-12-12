# anndata.acc.MultiAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html

class anndata.acc.MultiAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")\[[int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [AnnDataLikeMetadataOnly](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")\]*\](*dim*, *k*, *\**, *ref_class*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L679-L786)  
Bases: [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")\[`R`, [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly"), [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray"), [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")\]

Reference accessor for arrays from multi-dimensional containers (`A.`[`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsm "anndata.acc.AdAcc.obsm")/`A.`[`varm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varm "anndata.acc.AdAcc.varm")).

Examples

    >>> from anndata.acc import A, MultiAcc
    >>> assert isinstance(A.obsm["pca"], MultiAcc)
    >>> A.obsm["pca"][:, 0]
    A.obsm['pca'][:, 0]

Note that something like this is invalid, as it references an array that isn’t aligned to an anndata dimension.

    A.varm["PCs"]["cell-0", :]

Attributes

property DF: [DFAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")\[R\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L732-L735)  
Treat the array as a data frame, to refer to its columns by name, e.g. `A.obsm['x'].DF['c']`.

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

dim: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['obs', 'var'\]  
Dimension this accessor refers to, e.g. `A.obsm[k].dim == 'obs'`.

k: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Key this accessor refers to, e.g. `A.varm['x'].k == 'x'`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

dims(*i*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L729-L730)  
Get along which dimensions the referenced array is.

Return type:  
[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

get(*data*, *i=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L752-L774)  
Get the indexed array or element from the AnnData object at `idx`.

Overloads:  
- **data** ([`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")), / → [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray")

- **data** ([`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")), **i** ([`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")), / → [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray")

When `idx` is omitted (i.e., `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX")), return the full array one level up instead. This has the same semantics as the `AdRef` path but one level up: `adata[A.obs]` returns the full [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), `adata[A.obsm["pca"]]` the full [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), and `adata[A.layers]` the full `Mapping`. The first two both have defined `shape`-like properties (or [`awkward.Array`](https://awkward-array.org/doc/stable/reference/generated/ak.Array.html#awkward.Array "(in Awkward Array v2.15)")), but [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "anndata.AnnData.layers") or similar do not.

idx_repr(*i*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L740-L741)  
Get a string representation of the index.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

isin(*data*, *idx=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L743-L750)  
Check if the referenced array is in the AnnData object.

Returns `False` if [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") (or [`frame_acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")) isn’t in `data` or doesn’t have the type this accessor casts it to (`.AD`/`.DF`).

The base implementation only checks [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"). Subclasses should return `False` if `super().isin(data, idx)` does, so [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") won’t fail afterwards.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

static process_idx(*i*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L707-L715)  
Return type:  
[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

set(*data*, *i*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L776-L786)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
