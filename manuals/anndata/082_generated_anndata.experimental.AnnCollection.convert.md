# anndata.experimental.AnnCollection.convert

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.convert.html

property AnnCollection.convert: ConvertType \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L853-L882)  
On the fly converters for keys of attributes and data matrix.

A function or a Mapping of functions which will be applied to the values of attributes (`.X`) or to specific keys of these attributes (`.obs`, `.obsm`, `.layers`) of subset objects. The converters are not applied to `.obs` and `.obsm` (if present) of this object, only to the attributes of subset objects. The keys of the Mapping should correspond to the attributes or keys of the attributes (hierarchically) and the values should be functions used for conversion.

Examples

    {
        # densify .X
        "X": lambda a: a.toarray() if issparse(a) else a,
        # change dtype for all keys of .obsm
        "obsm": lambda a: np.asarray(a, dtype="float32"),
        # change type only for one key of .obs
        "obs": dict(key1=lambda c: c.astype("string")),
    }
