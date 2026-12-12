# Accessors and paths

> Source: https://anndata.scverse.org/en/stable/accessors.html

`anndata.acc` provides [accessor](#term-accessor)s that create [reference](#term-reference)s to axis-aligned 1D and 2D arrays in [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") objects. You can use these to drive e.g. plotting or validation code. For these purposes, they are

1.  easy to create:

    The central [`A`](#anndata.acc.A "anndata.acc.A") object is an [accessor](#term-accessor) for the whole [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") object, and allows you to create [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") objects, which are [reference](#term-reference)s to arrays spanning one or two dimensions of an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") object (without being bound to a specific object):

        >>> from anndata.acc import A
        >>> A.X[:, "gene-3"]  # reference to `adata[:, "gene-3"].X` as 1D vector
        A.X[:, 'gene-3']
        >>> type(A.X[:, "gene-3"])
        <class 'anndata.acc.AdRef'>

    … and to use:

        >>> import scanpy as sc
        >>> adata = sc.datasets.pbmc3k_processed()

    E.g. to check if `adata.varm["PCs"]` has at least 30 columns:

        >>> A.varm["PCs"][:, 30] in adata
        True

    or to extract the referenced vector:

        >>> adata[A.obs["louvain"]].categories[:2]
        Index(['CD4 T cells', 'CD14+ Monocytes'], dtype=...)
        >>> adata[A.varm["PCs"]]
        array([[...
              ...]],... dtype=float32)

2.  introspectible:

    [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")s have the [`AdRef.dims`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef.dims "anndata.acc.AdRef.dims"), [`AdRef.idx`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef.idx "anndata.acc.AdRef.idx"), and [`AdRef.acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef.acc "anndata.acc.AdRef.acc") attributes, allowing you to inspect all relevant properties.

        >>> pc0 = A.obsm["pca"][:, 0]
        >>> pc0
        A.obsm['pca'][:, 0]
        >>> pc0.idx
        0
        >>> pc0.acc
        A.obsm['pca']
        >>> A.var["symbol"].dims
        {'var'}
        >>> pc0.acc.k
        'pca'

3.  convenient:

    Want to reference multiple vectors from the same object? Pass a list of indices to the vector accessor:

        >>> A.obsp["connectivities"][:, ["cell0", "cell1"]]
        [A.obsp['connectivities'][:, 'cell0'], A.obsp['connectivities'][:, 'cell1']]

4.  extensible: see [extending accessors](#extending-accessors).

## API & Glossary

The central [accessor](#term-accessor) is `A`:

anndata.acc.A: [AdAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")\[[AdRef](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")\] = A  
A global accessor to create [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")s.

See [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") for examples of how to use it to create [reference](#term-reference)s (i.e., [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")s).

|                                                                                                                                                                  |                                                                                                                                                                                      |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")(\[ref_class, layer_cls, meta_cls, ...\]) | Accessor to create [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")s ([`A`](#anndata.acc.A "anndata.acc.A")). |
| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")(acc, idx)                                | A reference to a 1D or 2D array along one or two dimensions of an AnnData object.                                                                                                    |

reference  
An instance of [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"). References a 1D or 2D array in [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") objects. It is independent of individual objects and can be inspected, checked for equality, used as mapping keys, or applied to concrete objects, e.g. via `ref in adata` or `adata[ref]`. An example of this would be `A.obsm["d"][:, 2]` but not `A.obsm["d"]`, which is a [reference accessor](#term-reference-accessor).

accessor  
An instance of any of the `*Acc` classes, i.e. [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc"), or subclasses of [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") or [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc"). Can be descended into via attribute access to get deeper accessors (e.g. `A` → `A.obs`) or references (e.g. `A.obs.index`, `A.obs["c"]`). Their presence in an anndata object can also be checked via `acc in adata`.

reference accessor  
`RefAcc` subclasses directly create [reference](#term-reference)s ([`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") instances). They can be accessed from these references using the [`AdRef.acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef.acc "anndata.acc.AdRef.acc") attribute, and are therefore useful in [matches](https://docs.python.org/3/reference/compound_stmts.html#match "(in Python v3.15)") or [`isinstance()`](https://docs.python.org/3/builtins/functions.html#isinstance "(in Python v3.15)") checks:

|                                                                                                                                                       |                                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")(\*, ref_class\[, scope\]) | Abstract base class for reference accessors. |

| Class                                                                                                                                                                                                                                                                   | has attributes                                                                                                                                                                                                                                                           | available as `A.???`                                                                                                                                                                                                                                                                   | Example [reference](#term-reference) creation                         |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc")                                                                                                                                     | [`k`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc.k "anndata.acc.LayerAcc.k")                                                                                                                                         | [`X`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.X "anndata.acc.AdAcc.X"), [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.layers "anndata.acc.AdAcc.layers")`[key]`                 | `A.X[:, :]`, `A.layers["c"][:, "g0"]`                                 |
| [`MetaAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc")                                                                                                                                         | [`dim`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc.dim "anndata.acc.MetaAcc.dim")                                                                                                                                      | [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obs "anndata.acc.AdAcc.obs"), [`var`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.var "anndata.acc.AdAcc.var")                           | `A.obs["a"]`, `A.var["b"]`                                            |
| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc")                                                                                                                                     | [`dim`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc.dim "anndata.acc.MultiAcc.dim"), [`k`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc.k "anndata.acc.MultiAcc.k") | [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsm "anndata.acc.AdAcc.obsm")`[key]`, [`varm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varm "anndata.acc.AdAcc.varm")`[key]`       | `A.obsm["d"][:, 2]`                                                   |
| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")                                                                                                                                     | [`dim`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc.dim "anndata.acc.GraphAcc.dim"), [`k`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc.k "anndata.acc.GraphAcc.k") | [`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsp "anndata.acc.AdAcc.obsp")`[key]`, [`varp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varp "anndata.acc.AdAcc.varp")`[key]`       | `A.obsp["e"][:, "c1"]`, `A.vbsp["e"]["g0", :]`                        |
| [`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc") (base class of [`MetaAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc")) | [`frame_acc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame_acc "anndata.acc.DFAcc.frame_acc")                                                                                                                          | [`MultiAcc.DF`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc.DF "anndata.acc.MultiAcc.DF"), [`ItemAcc.DF`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc.DF "anndata.acc.ItemAcc.DF") | `A.obsm["d"].DF["c"]`, `A.uns["df"].DF["c"]`                          |
| [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")                                                                                                                                         | [`path`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc.path "anndata.acc.ItemAcc.path")                                                                                                                                   | [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.uns "anndata.acc.AdAcc.uns")`[key]`                                                                                                                                                   | none, but can be cast: `A.uns["a"].AD.obs["c"]`, `A.uns["a"].DF["c"]` |

Every [reference accessor](#term-reference-accessor) has a [`scope`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.scope "anndata.acc.RefAcc.scope"): the element whose `.AD` cast it’s in, e.g. `A.uns["a"].AD.obs.scope == A.uns["a"]`, or `None` at the top level. Such elements are [`ScopeAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ScopeAcc.html#anndata.acc.ScopeAcc "anndata.acc.ScopeAcc")s (like [`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")).

mapping accessor  
`MapAcc` subclasses can be indexed with a string to create [reference accessor](#term-reference-accessor)s, e.g. `A.layers` or `A.obsm` are both `MapAcc`s, while `A.layers["a"]` is a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc") and `A.obsm["b"]` is a [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc"). `MapAcc`s are mostly useful for extending, but might be useful for APIs that need to refer to a [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") of arrays:

|                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                              |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc")(\*, ref_acc_cls\[, scope\])                          | Accessor for mapping containers.                                                                                                                                                                                                                                                                                             |
| [`LayerMapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerMapAcc.html#anndata.acc.LayerMapAcc "anndata.acc.LayerMapAcc")(\*\[, ref_acc_cls, scope\])      | Accessor for layers (`A.`[`layers`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.layers "anndata.acc.AdAcc.layers")).                                                                                                                                                            |
| [`MultiMapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiMapAcc.html#anndata.acc.MultiMapAcc "anndata.acc.MultiMapAcc")(dim, \*\[, ref_acc_cls, scope\]) | Accessor for multi-dimensional array containers (`A.`[`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsm "anndata.acc.AdAcc.obsm")/`A.`[`varm`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varm "anndata.acc.AdAcc.varm")). |
| [`GraphMapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphMapAcc.html#anndata.acc.GraphMapAcc "anndata.acc.GraphMapAcc")(dim, \*\[, ref_acc_cls, scope\]) | Accessor for graph containers (`A.`[`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obsp "anndata.acc.AdAcc.obsp")/`A.`[`varp`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.varp "anndata.acc.AdAcc.varp")).                   |
| [`UnsMapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.UnsMapAcc.html#anndata.acc.UnsMapAcc "anndata.acc.UnsMapAcc")(\*\[, ref_acc_cls, scope\])              | Accessor for unstructured metadata (`A.`[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.uns "anndata.acc.AdAcc.uns")).                                                                                                                                                      |

## Serialization

[reference](#term-reference)s round-trip through JSON-compatible lists via [`AdAcc.to_json()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.to_json "anndata.acc.AdAcc.to_json") and [`AdAcc.from_json()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.from_json "anndata.acc.AdAcc.from_json"):

    >>> A.to_json(A.obsm["pca"][:, 0])
    ['obsm', 'pca', 0]
    >>> A.from_json(["obsm", "pca", 0])
    A.obsm['pca'][:, 0]

So do the [reference accessor](#term-reference-accessor)s they came from, as the same lists without the trailing index:

    >>> A.to_json(A.obsm["pca"])
    ['obsm', 'pca']
    >>> A.from_json(["layers", None])
    A.X

Items in `.uns` store their path as a nested list, and casts (`.AD`, `.DF`) add the cast name and its payload:

    >>> A.to_json(A.uns["n"].AD.obs["x"])
    ['uns', ['n'], 'AD', ['obs', 'x']]

Pass `vec=True` or `vec=False` to [`from_json()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.from_json "anndata.acc.AdAcc.from_json") to accept only [reference](#term-reference)s or only [reference accessor](#term-reference-accessor)s, like [`AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "anndata.acc.AdAcc.resolve") does for strings. [`MetaAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MetaAcc.html#anndata.acc.MetaAcc "anndata.acc.MetaAcc") (i.e. [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.obs "anndata.acc.AdAcc.obs")/[`var`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.var "anndata.acc.AdAcc.var")) is the exception: only its [reference](#term-reference)s are serializable, as it has no array of its own.

Both are described by [acc-schema-v1.json](https://anndata.scverse.org/en/stable/acc-schema-v1.json), as separate subschemas you can validate against independently using JSON pointers into it: `#/$defs/ref` matches [reference](#term-reference)s, `#/$defs/acc` [reference accessor](#term-reference-accessor)s, and the schema itself either.

## Extending accessors

There are three layers of extensibility:

1.  subclassing [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") and creating a new [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") instance for creating them:

        from matplotlib import pyplot as plt
        from anndata.acc import AdAcc, AdRef

        class MplRef(AdRef, str):
            """Matplotlib will only treat strings as references, so we subclass `str`."""
            def __new__(cls, acc, idx) -> None:
                obj = str.__new__(cls, str(AdRef(acc, idx)))
                AdRef.__init__(obj, acc, idx)
                return obj

        A = AdAcc(ref_class=MplRef)

        adata = sc.datasets.pbmc3k_processed()
        plt.scatter(*A.obsm["X_umap"][:, [0, 1]], c=A.obs["n_counts"], data=adata)

2.  subclass one or more of the [reference accessor](#term-reference-accessor)s, and create a new [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") instance:

        >>> from anndata.acc import AdAcc, AdRef, MetaAcc
        >>>
        >>> class TwoDRef(AdRef):
        ...     """A reference able to refer to multiple metadata columns."""
        ...     ...
        >>>
        >>> class MyMetaAcc(MetaAcc):
        ...     def __getitem__(self, k):
        ...         if isinstance(k, list):
        ...             # override default behavior of returning a list of refs
        ...             return self.ref_class(self, k)
        ...         return super().__getitem__(k)
        >>>
        >>> A = AdAcc(ref_class=TwoDRef, meta_cls=MyMetaAcc)
        >>> A.obs[["a", "b"]]
        A.obs[['a', 'b']]

    Note that for implementing [`RefAcc.get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get") when subclassing, you will need [`NO_IDX`](https://anndata.scverse.org/en/stable/generated/anndata.acc.NO_IDX.html#anndata.acc.NO_IDX "anndata.acc.NO_IDX"). For your accessor to work when nested (e.g. in `A.uns["a"].AD`):

    - [`RefAcc.get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get"), [`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set"), and [`isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") should go through [`RefAcc.container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container") instead of using the passed AnnData object directly, and

    - [`RefAcc.isin()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.isin "anndata.acc.RefAcc.isin") should return `False` when `super().isin(data, idx)` does, before calling [`container()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.container "anndata.acc.RefAcc.container"), which would fail if e.g. the `.AD` cast is invalid:

    <!-- -->

        def isin(self, data, idx=None, /):
            if not super().isin(data, idx):
                return False
            return self.k in self.container(data).layers

    To refer to another data frame, subclass [`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc") and override [`DFAcc.frame()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc.frame "anndata.acc.DFAcc.frame").

3.  subclass [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") to add new accessors:

        >>> from dataclasses import dataclass, field
        >>> from anndata.acc import AdAcc, MetaAcc
        >>>
        >>> @dataclass(frozen=True)
        ... class EHRAcc(AdAcc):
        ...     tem: MetaAcc = field(init=False)
        ...     def __post_init__(self) -> None:
        ...         super().__post_init__()
        ...         tem = MetaAcc("tem", ref_class=self.ref_class)
        ...         object.__setattr__(self, "tem", tem)  # necessary because it’s frozen
        >>>
        >>> A = EHRAcc()
        >>> A.tem["visit_id"]
        A.tem['visit_id']

To make your subclasses writable (see [accessor encoding](https://anndata.scverse.org/en/stable/fileformat-prose.html#accessor)), register your [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") instance as an `anndata.acc` entry point named after your project, and make sure its [`to_json()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.to_json "anndata.acc.AdAcc.to_json") and [`from_json()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.from_json "anndata.acc.AdAcc.from_json") round-trip them:

    [project.entry-points."anndata.acc"]
    my-project = "my_project.acc:A"

anndata picks the entry point whose module is in the same top-level package as your classes, and stores `my-project` with the written element so it can find your [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") when reading it. If no entry point matches, it isn’t named after the project that registers it, or your [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") cannot reproduce the original accessor from its JSON form, writing fails instead of losing information.
