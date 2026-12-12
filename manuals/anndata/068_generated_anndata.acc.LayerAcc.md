# anndata.acc.LayerAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html

class anndata.acc.LayerAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")\[[Idx2D](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "anndata.acc.Idx2D"), [AnnDataLike](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLike.html#anndata.types.AnnDataLike "anndata.types.AnnDataLike")\]*\](*k*, *\**, *ref_class*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L356-L458)  
Bases: [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")\[`R`, [`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "anndata.acc.Idx2D"), [`AnnDataLike`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLike.html#anndata.types.AnnDataLike "anndata.types.AnnDataLike"), [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray"), [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")\]

Reference accessor for arrays in layers (`A.`[`layers`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.layers "anndata.acc.AdAcc.layers")).

Examples

    >>> from anndata.acc import A, LayerAcc
    >>> assert isinstance(A.layers["counts"], LayerAcc)
    >>> A.layers["counts"]["cell-1", :]
    A.layers['counts']['cell-1', :]

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

k: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Key this accessor refers to, e.g. `A.layers['counts'].k == 'counts'`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

container(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L413-L419)  
Get the AnnData object this accessor indexes into.

That is `data` itself, or the element [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") refers to in `data`. Call this in [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get"), [`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set"), and [`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") so your subclass works when nested.

Examples

    >>> from anndata import AnnData
    >>> from anndata.acc import A
    >>> adata = AnnData(shape=(3, 2), uns={"n": AnnData(shape=(5, 4))})
    >>> A.obs.container(adata) is adata
    True
    >>> A.uns["n"].AD.obs.container(adata) is adata.uns["n"]
    True

Raises:  
[**TypeError**](https://docs.python.org/3/builtins/exceptions.html#TypeError "(in Python v3.15)") – If the element [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") refers to isn’t an AnnData object.

Return type:  
[`AnnDataLike`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLike.html#anndata.types.AnnDataLike "anndata.types.AnnDataLike")

dims(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L384-L404)  
Get along which dimensions the referenced array is.

Return type:  
[`set`](#anndata.acc.LayerAcc.set "anndata.acc.LayerAcc.set")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

get(*adata*, *idx=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L437-L447)  
Get the indexed array or element from the AnnData object at `idx`.

Overloads:  
- **adata** ([`AnnDataLike`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLike.html#anndata.types.AnnDataLike "anndata.types.AnnDataLike")), / → [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray")

- **adata** ([`AnnDataLike`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLike.html#anndata.types.AnnDataLike "anndata.types.AnnDataLike")), **idx** ([`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "anndata.acc.Idx2D")), / → [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray")

When `idx` is omitted (i.e., `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX")), return the full array one level up instead. This has the same semantics as the `AdRef` path but one level up: `adata[A.obs]` returns the full [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), `adata[A.obsm["pca"]]` the full [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), and `adata[A.layers]` the full `Mapping`. The first two both have defined `shape`-like properties (or [`awkward.Array`](https://awkward-array.org/doc/stable/reference/generated/ak.Array.html#awkward.Array "(in Awkward Array v2.15)")), but [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "anndata.AnnData.layers") or similar do not.

idx_repr(*idx*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L410-L411)  
Get a string representation of the index.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

isin(*adata*, *idx=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L421-L435)  
Check if the referenced array is in the AnnData object.

Returns `False` if [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") (or [`frame_acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")) isn’t in `data` or doesn’t have the type this accessor casts it to (`.AD`/`.DF`).

The base implementation only checks [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"). Subclasses should return `False` if `super().isin(data, idx)` does, so [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") won’t fail afterwards.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

set(*adata*, *idx*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L449-L458)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
