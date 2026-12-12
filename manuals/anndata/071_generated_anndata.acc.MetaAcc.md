# anndata.acc.MetaAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html

class anndata.acc.MetaAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")\[[str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [AnnDataLikeMetadataOnly](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")\]*\](*dim*, *\**, *ref_class*, *scope=None*, *frame_acc=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L637-L676)  
Bases: [`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")\[`R`\]

Reference accessor for arrays from metadata containers (`A.`[`obs`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obs "anndata.acc.AdAcc.obs")/`A.`[`var`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.var "anndata.acc.AdAcc.var")).

Examples

You can refer to columns or the index in the way you would access them in a [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)"):

    >>> from anndata.acc import A, MetaAcc
    >>> assert isinstance(A.obs, MetaAcc)
    >>> A.obs["type"]
    A.obs['type']
    >>> A.var.index
    A.var.index

Attributes

frame_acc: [RefAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the data frame this `.DF` cast refers into, e.g. `A.obsm['df']` for `A.obsm['df'].DF`.

property index: R[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L531-L534)  
Index [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"), e.g. `A.obs.index` or `A.uns['df'].DF.index`.

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Accessor for the element whose `.AD` cast this accessor is in, e.g. `A.uns['a']` for `A.uns['a'].AD.obsm['x'].DF`.

If `None`, this accessor refers into the object passed to [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")/[`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")/[`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") itself.

dim: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['obs', 'var'\]  
Axis this accessor refers to, e.g. `A.obs.dim == 'obs'`.

ref_class: [type](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[R\]  

Methods

dims(*k*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L661-L662)  
Get along which dimensions the referenced array is.

Return type:  
[`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'obs'`, `'var'`\]\]

frame(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L658-L659)  
Get the data frame this accessor refers to.

[`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get"), [`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set"), and [`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") use this, so subclasses only need to override this to refer to another frame (e.g. [`MetaAcc`](#anndata.acc.MetaAcc "anndata.acc.MetaAcc") returns `.obs`/`.var` of [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container")).

Raises:  
[**TypeError**](https://docs.python.org/3/builtins/exceptions.html#TypeError "(in Python v3.15)") – If the element [`frame_acc`](#anndata.acc.MetaAcc.frame_acc "anndata.acc.MetaAcc.frame_acc") refers to isn’t a data frame.

Return type:  
[`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Dataset2D`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D "anndata._core.xarray.Dataset2D")

set(*data*, *k*, *value*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L667-L676)  
Set the indexed array or element in the AnnData object at `idx`.

When `idx` is [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"), replace the full element one level up (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), otherwise assign into the existing element in-place.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
