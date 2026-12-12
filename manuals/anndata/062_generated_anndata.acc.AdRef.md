# anndata.acc.AdRef

> Source: https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html

class anndata.acc.AdRef\[*I: [Hashable](https://docs.python.org/3/library/collections.abc.html#collections.abc.Hashable "(in Python v3.15)")*, *D: [AnnDataLikeMetadataOnly](https://anndata.scverse.org/en/stable/generated/anndata.types.AnnDataLikeMetadataOnly.html#anndata.types.AnnDataLikeMetadataOnly "anndata.types.AnnDataLikeMetadataOnly")*\](*acc*, *idx*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L108-L181)  
Bases:

A reference to a 1D or 2D array along one or two dimensions of an AnnData object.

Examples

Use [`A`](https://anndata.scverse.org/en/stable/accessors.html#anndata.acc.A "anndata.acc.A") in the same way you would an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") object if you wanted to access a 1D or 2D array along the whole dimension. You can then introspect the reference:

    >>> from anndata.acc import A
    >>> ref = A.obs["x"]
    >>> type(ref)
    <class 'anndata.acc.AdRef'>
    >>> ref.dims
    {'obs'}
    >>> ref.idx
    'x'
    >>> ref.acc
    A.obs

See [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "anndata.acc") and [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") for more examples.

Attributes

dims[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/acc/__init__.py#L149-L152)  
Which dimensions are spanned by the array?

acc: [RefAcc](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc")\[[Self](https://docs.python.org/3/library/typing.html#typing.Self "(in Python v3.15)"), I, D, [object](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)"), [InMemoryArray](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [ExtensionArray](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [Variable](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")\]  
The accessor containing information about this array.

See [reference accessor](https://anndata.scverse.org/en/stable/accessors.html#term-reference-accessor)s for all possible types this can assume.

idx: I  
The index into the complete array referenced by [`acc`](#anndata.acc.AdRef.acc "anndata.acc.AdRef.acc") making it 1D or 2D.

E.g. a key of a `obs` or a [`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "anndata.acc.Idx2D") into a 2D array.
