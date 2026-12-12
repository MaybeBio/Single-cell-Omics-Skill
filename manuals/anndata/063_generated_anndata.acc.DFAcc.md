# anndata.acc.DFAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html

class anndata.acc.DFAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*\**, *ref_class*, *scope=None*, *frame_acc=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L502-L634)  
Bases: [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")\[`R`, [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly"), [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Dataset2D`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D "anndata._core.xarray.Dataset2D"), [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")\]

Reference accessor for columns of a data frame in an AnnData object.

Created by casting another accessor to a data frame (`.DF`), which becomes its [`frame_acc`](#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc"). [`MetaAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc") (`A.obs`/`A.var`) is a subclass.

Examples

    >>> from anndata.acc import A, DFAcc
    >>> assert isinstance(A.obsm["df"].DF, DFAcc)
    >>> A.obsm["df"].DF["col"]
    A.obsm['df'].DF['col']
    >>> A.uns["df"].DF.index
    A.uns['df'].DF.index

Attributes

frame_acc: [RefAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L523-L524)  
Accessor for the data frame this `.DF` cast refers into, e.g. `A.obsm['df']` for `A.obsm['df'].DF`.

property index: R[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L531-L534)  
Index [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"), e.g. `A.obs.index` or `A.uns['df'].DF.index`.

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

dims(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L574-L576)  
Get along which dimensions the referenced array is.

Return type:  
[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

frame(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L536-L552)  
Get the data frame this accessor refers to.

[`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get"), [`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set"), and [`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") use this, so subclasses only need to override this to refer to another frame (e.g. [`MetaAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc") returns `.obs`/`.var` of [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container")).

Raises:  
[**TypeError**](https://docs.python.org/3/builtins/exceptions.html#TypeError "(in Python v3.15)") – If the element [`frame_acc`](#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc") refers to isn’t a data frame.

Return type:  
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Dataset2D`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D "anndata._core.xarray.Dataset2D")

get(*data*, *k=NO_IDX*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L591-L614)  
Get the indexed array or element from the AnnData object at `idx`.

Overloads:  
- **data** ([`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")), / → [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Dataset2D`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D "anndata._core.xarray.Dataset2D")

- **data** ([`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")), **k** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")), / → [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")

When `idx` is omitted (i.e., `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX")), return the full array one level up instead. This has the same semantics as the `AdRef` path but one level up: `adata[A.obs]` returns the full [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"), `adata[A.obsm["pca"]]` the full [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), and `adata[A.layers]` the full `Mapping`. The first two both have defined `shape`-like properties (or [`awkward.Array`](https://awkward-array.org/doc/stable/reference/generated/ak.Array.html#awkward.Array "(in Awkward Array v2.15)")), but [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "anndata.AnnData.layers") or similar do not.

idx_repr(*k*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L581-L582)  
Get a string representation of the index.

Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

isin(*data*, *idx=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L584-L589)  
Check if the referenced array is in the AnnData object.

Returns `False` if [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope") (or [`frame_acc`](#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")) isn’t in `data` or doesn’t have the type this accessor casts it to (`.AD`/`.DF`).

The base implementation only checks [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"). Subclasses should return `False` if `super().isin(data, idx)` does, so [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") won’t fail afterwards.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

process_idx(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L554-L558)  
Return type:  
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

set(*data*, *k*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L616-L634)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
