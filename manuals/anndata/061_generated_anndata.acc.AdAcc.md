# anndata.acc.AdAcc

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html

class anndata.acc.AdAcc\[*R: [AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")*\](*ref_class=\<class 'anndata.acc.AdRef'\>*, *layer_cls=\<class 'anndata.acc.LayerAcc'\>*, *meta_cls=\<class 'anndata.acc.MetaAcc'\>*, *multi_cls=\<class 'anndata.acc.MultiAcc'\>*, *graph_cls=\<class 'anndata.acc.GraphAcc'\>*, *item_cls=\<class 'anndata.acc.ItemAcc'\>*, *\**, *scope=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1110-L1436)  
Bases:

Accessor to create [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")s ([`A`](https://anndata.scverse.org/en/stable/accessors.html#anndata.acc.A "anndata.acc.A")).

See examples below and in [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "anndata.acc").

Attributes

ATTRS: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar "(in Python v3.15)") = frozenset({'layers', 'obs', 'obsm', 'obsp', 'uns', 'var', 'varm', 'varp'})[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1215-L1219)  

scope: [ScopeAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1134-L1138)  
Accessor for the element this object is a cast of, e.g. `A.uns['a']` for `A.uns['a'].AD`.

`None` for a top-level accessor like [`A`](https://anndata.scverse.org/en/stable/accessors.html#anndata.acc.A "anndata.acc.A").

X: [LayerAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[R\]  
Access data matrix (shortcut for `A.layers[None]`).

    >>> A.X[:, :]
    >>> A.X["cell-1", :]
    >>> A.X[:, "gene-5"]

layers: [LayerMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerMapAcc.html#anndata.acc.LayerMapAcc "anndata.acc.LayerMapAcc")\[R\]  
Access complete layers or 1D vectors across observations or variables.

    >>> A.layers["counts"][:, :]
    >>> A.layers["counts"]["cell-1", :]
    >>> A.layers["counts"][:, "gene-5"]

obs: [MetaAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc")\[R\]  
Access 1D arrays along observations.

    >>> A.obs["cell-type"]
    >>> A.obs.index

var: [MetaAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc")\[R\]  
Access 1D arrays along variables.

    >>> A.var["symbols"]
    >>> A.obs.index

obsm: [MultiMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiMapAcc.html#anndata.acc.MultiMapAcc "anndata.acc.MultiMapAcc")\[R\]  
Access 1D vectors along observations.

    >>> A.obsm["pca"][:, 0].idx
    0

varm: [MultiMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiMapAcc.html#anndata.acc.MultiMapAcc "anndata.acc.MultiMapAcc")\[R\]  
Access 1D vectors along variables.

    >>> A.varm["loadings"][:, 0].idx
    0

obsp: [GraphMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphMapAcc.html#anndata.acc.GraphMapAcc "anndata.acc.GraphMapAcc")\[R\]  
Access 1D or 2D vectors along observations.

    >>> A.layers["x"][:, :].dims
    ('obs', 'obs')
    >>> A.layers["x"]["cell-1", :].dims
    {'obs'}
    >>> A.layers["x"][:, "cell-1"].dims
    {'obs'}

varp: [GraphMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphMapAcc.html#anndata.acc.GraphMapAcc "anndata.acc.GraphMapAcc")\[R\]  
Access 1D or 2D vectors along variables.

    >>> A.layers["x"][:, :].dims
    ('var', 'var')
    >>> A.layers["x"]["gene-1", :].dims
    {'var'}
    >>> A.layers["x"][:, "gene-1"].dims
    {'var'}

uns: [UnsMapAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.UnsMapAcc.html#anndata.acc.UnsMapAcc "anndata.acc.UnsMapAcc")\[R\]  
Access (nested) items in unstructured metadata.

    >>> A.uns["neighbors"]["params"]
    A.uns['neighbors']['params']
    >>> A.uns["nested"].AD.obs["x"]
    A.uns['nested'].AD.obs['x']

Methods

container(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1399-L1421)  
Get the AnnData object this accessor indexes into.

That is `data` itself, or the nested object [`scope`](#anndata.acc.AdAcc.scope "anndata.acc.AdAcc.scope") refers to in `data`.

    >>> from anndata import AnnData
    >>> adata = AnnData(shape=(3, 2), uns={"n": AnnData(shape=(5, 4))})
    >>> A.container(adata) is adata
    True
    >>> A.uns["n"].AD.container(adata) is adata.uns["n"]
    True

Raises:  
[**TypeError**](https://docs.python.org/3/builtins/exceptions.html#TypeError "(in Python v3.15)") – If the element [`scope`](#anndata.acc.AdAcc.scope "anndata.acc.AdAcc.scope") refers to isn’t an AnnData object.

Return type:  
[`AnnDataLikeMetadataOnly`](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")

from_json(*data*, *\**, *vec=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1275-L1318)  
Create an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") or a whole container accessor from a JSON sequence.

Overloads:  
- **data** ([`AccJson`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AccJson.html#anndata.acc.AccJson "anndata.acc.AccJson")), \*, **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) → `R`

- **data** ([`AccJson`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AccJson.html#anndata.acc.AccJson "anndata.acc.AccJson")), \*, **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]) → [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\] \| [`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")\[`R`\] \| [`AdAcc`](#anndata.acc.AdAcc "anndata.acc.AdAcc")\[`R`\]

- **data** ([`AccJson`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AccJson.html#anndata.acc.AccJson "anndata.acc.AccJson")), \*, **vec** ([`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → `R` \| [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\] \| [`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")\[`R`\] \| [`AdAcc`](#anndata.acc.AdAcc "anndata.acc.AdAcc")\[`R`\]

`vec` works like in [`resolve()`](#anndata.acc.AdAcc.resolve "anndata.acc.AdAcc.resolve"): if `True`, `data` must refer to a vector ([`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")), if `False`, to a whole container ([`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")/[`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")/[`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")/[`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")/[`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")/[`AdAcc`](#anndata.acc.AdAcc "anndata.acc.AdAcc")), and if unset, both are accepted.

Schema: [acc-schema-v1.json](https://anndata.scverse.org/en/stable/acc-schema-v1.json) (`#/$defs/ref` matches vectors, `#/$defs/acc` whole containers)

Examples

    >>> A.from_json(["obsm", "pca", 0])
    A.obsm['pca'][:, 0]
    >>> A.from_json(["obsm", "pca"])
    A.obsm['pca']

Raises:  
[**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError "(in Python v3.15)") – If parsing fails.

isin(*data*, */*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1423-L1433)  
Check if the nested AnnData object this accessor refers to is in `data`.

`True` for a top-level accessor like [`A`](https://anndata.scverse.org/en/stable/accessors.html#anndata.acc.A "anndata.acc.A"), otherwise whether [`scope`](#anndata.acc.AdAcc.scope "anndata.acc.AdAcc.scope") is in `data` and an AnnData object.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

resolve(*spec*, *\**, *strict=True*, *vec=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1320-L1397)  
Create [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") from a simplified string.

Overloads:  
- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) = `True`, **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) → `R`

- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]), **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) → `R` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) = `True`, **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]) → [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\]

- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]), **vec** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]) → [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)")\]) = `True`, **vec** ([`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → `R` \| [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\]

- **spec** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")), \*, **strict** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[[`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)")\]), **vec** ([`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → `R` \| [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")\[`R`\] \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")\[`R`\] \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")\[`R`\] \| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")\[`R`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

If `vec` is `True`, `spec` must be an indexed form yielding an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"), e.g. `"X[:,:]"`, `"obs.a"`, or `"obsm.c.0"` (the current default behavior). If `vec` is `False`, `spec` must refer to a whole container instead (`"X"`, `"layers.<k>"`, `"obsm.<k>"`, `"varm.<k>"`, `"obsp.<k>"`, `"varp.<k>"`, or `"uns.<k1>.….<kn>"`), and a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")/[`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")/[`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")/[`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc") is returned instead of an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"). If `vec` is unset, both forms are accepted.

Examples

Indexed, yielding an `AdRef`:

    >>> A.resolve("X[:,:]")
    A.X[:, :]
    >>> A.resolve("layers.y[c,:]")
    A.layers['y']['c', :]
    >>> A.resolve("layers.y[:,g]")
    A.layers['y'][:, 'g']
    >>> A.resolve("obs.a")
    A.obs['a']
    >>> A.resolve("var.b")
    A.var['b']
    >>> A.resolve("obsm.c.0")
    A.obsm['c'][:, 0]
    >>> A.resolve("varm.d.1")
    A.varm['d'][:, 1]
    >>> A.resolve("obsp.g[c1,:]")
    A.obsp['g']['c1', :]
    >>> A.resolve("obsp.g[:,c2]")
    A.obsp['g'][:, 'c2']

Whole containers, yielding a `LayerAcc`/`MultiAcc`/`GraphAcc`:

    >>> A.resolve("X", vec=False)
    A.X
    >>> A.resolve("layers.y", vec=False)
    A.layers['y']
    >>> A.resolve("obsm.c", vec=False)
    A.obsm['c']
    >>> A.resolve("obsp.g", vec=False)
    A.obsp['g']

Items in `.uns`, yielding an [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc"). Like for `"obsm.<k>.<i>"`, the path is split at periods.

    >>> A.resolve("uns.neighbors", vec=False)
    A.uns['neighbors']
    >>> A.resolve("uns.a.b.0", vec=False)
    A.uns['a']['b']['0']

to_json(*ref*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L1237-L1273)  
Serialize an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") or a whole container accessor to a JSON-compatible list.

Schema: [acc-schema-v1.json](https://anndata.scverse.org/en/stable/acc-schema-v1.json) (`#/$defs/ref` matches vectors, `#/$defs/acc` whole containers)

Examples

    >>> A.to_json(A.obsm["pca"][0])
    ['obsm', 'pca', 0]
    >>> A.to_json(A.obsm["pca"])
    ['obsm', 'pca']
    >>> A.to_json(A.X)
    ['layers', None]

Items in `.uns` have their path in a list, and casts (`.AD`, `.DF`) add the cast name and its payload:

    >>> A.to_json(A.uns["a"]["b"])
    ['uns', ['a', 'b']]
    >>> A.to_json(A.obsm["df"].DF["c"])
    ['obsm', 'df', 'DF', 'c']
    >>> A.to_json(A.uns["n"].AD.obs["x"])
    ['uns', ['n'], 'AD', ['obs', 'x']]

Return type:  
[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`AccJson`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AccJson.html#anndata.acc.AccJson "anndata.acc.AccJson") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
