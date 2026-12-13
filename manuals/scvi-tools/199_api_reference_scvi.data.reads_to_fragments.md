# scvi.data.reads_to_fragments

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.reads_to_fragments.html

# scvi.data.reads_to_fragments

scvi.data.reads_to_fragments(*adata*, *read_layer=None*, *fragment_layer='fragments'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_preprocessing.py#L466-L492)
Convert scATAC-seq read counts to approximate fragment counts.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object that contains read counts.

**read_layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Key in\`.layer\` that the read counts are stored in.

**fragment_layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'fragments'`)
Key in\`.layer\` that the fragment counts will be stored in.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Adds layer with fragment counts in `.layers[fragment_layer]`.
