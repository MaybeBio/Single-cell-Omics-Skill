# anndata.acc.RefAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html

class anndata.acc.RefAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*, *I: [Hashable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable "(in Python v3.15)")*, *D: [AnnDataLikeMetadataOnly](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")*, *E = [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")*, *V = [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")*\](*\**, *ref_class*, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L224-L353)  
Bases: [`ABC`](https://docs.python.org/3/library/abc.html#abc.ABC "(in Python v3.15)")

Abstract base class for reference accessors.

See [reference accessor](https://anndata.scverse.org/en/stable/accessors.html#term-reference-accessor)s for all existing subclasses.

Attributes

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L235-L239)  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

\_\_getitem\_\_(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L268-L282)  
Get a reference to an array.

Parameters:  
**idx** [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")  
Index into the referenced element. Subclasses define which indices are valid.

Return type:  
`R`

abstractmethod \_\_repr\_\_()[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L288-L294)  
Get a display representation of the accessor.

This is not a simplified representation supported by [`AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "anndata.acc.AdAcc.resolve"), but instead the code used to create the accessor, e.g. `A.layers['counts']`.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

container(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L241-L262)  
Get the AnnData object this accessor indexes into.

That is `data` itself, or the element [`scope`](#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") refers to in `data`. Call this in [`get()`](#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get"), [`set()`](#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set"), and [`isin()`](#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") so your subclass works when nested.

Examples

    >>> from anndata import AnnData
    >>> from anndata.acc import A
    >>> adata = AnnData(shape=(3, 2), uns={"n": AnnData(shape=(5, 4))})
    >>> A.obs.container(adata) is adata
    True
    >>> A.uns["n"].AD.obs.container(adata) is adata.uns["n"]
    True

Raises:  
[**TypeError**](https://docs.python.org/3/builtins/exceptions.html#TypeError "(in Python v3.15)") – If the element [`scope`](#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") refers to isn’t an AnnData object.

Return type:  
[`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")

abstractmethod dims(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L284-L286)  
Get along which dimensions the referenced array is.

Return type:  
[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

abstractmethod get(*data*, *idx=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L313-L325)  
Get the indexed array or element from the AnnData object at `idx`.

Overloads:  
- **data** (`D`), / → `E`

- **data** (`D`), **idx** (`I`), / → `V`

When `idx` is omitted (i.e., `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX")), return the full array one level up instead. This has the same semantics as the `AdRef` path but one level up: `adata[A.obs]` returns the full [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), `adata[A.obsm["pca"]]` the full [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), and `adata[A.layers]` the full `Mapping`. The first two both have defined `shape`-like properties (or [`awkward.Array`](https://awkward-array.org/doc/stable/reference/generated/ak.Array.html#awkward.Array "(in Awkward Array v2.15)")), but [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "anndata.AnnData.layers") or similar do not.

abstractmethod idx_repr(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L296-L298)  
Get a string representation of the index.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

abstractmethod isin(*data*, *idx=None*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L300-L311)  
Check if the referenced array is in the AnnData object.

Returns `False` if [`scope`](#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") (or [`frame_acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")) isn’t in `data` or doesn’t have the type this accessor casts it to (`.AD`/`.DF`).

The base implementation only checks [`scope`](#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"). Subclasses should return `False` if `super().isin(data, idx)` does, so [`container()`](#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") won’t fail afterwards.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

process_idx(*idx*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L264-L266)  
Return type:  
`I`

set(*data*, *idx*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L327-L335)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
