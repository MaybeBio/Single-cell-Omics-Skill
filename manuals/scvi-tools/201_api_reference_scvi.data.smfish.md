# scvi.data.smfish

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.smfish.html

# scvi.data.smfish

scvi.data.smfish(*save_path='data/'*, *use_high_level_cluster=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L160-L188)
Loads osmFISH data of mouse cortex cells from the Linarsson lab.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**use_high_level_cluster** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, use higher-level agglomerate clusters. The resulting cell types are “Astrocytes”, “Endothelials”, “Inhibitory”, “Microglias”, “Oligodendrocytes” and “Pyramidals”.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`), label info (`.obs['labels']`), spatial info (`.obs['x_coord']`, `.obs['y_coord']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.smfish()
