# scvi.data.prefrontalcortex_starmap

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.prefrontalcortex_starmap.html

# scvi.data.prefrontalcortex_starmap

scvi.data.prefrontalcortex_starmap(*save_path='data/'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L224-L245)
Loads a starMAP dataset of mouse pre-frontal cortex (Wang et al., 2018).

3,704 cells and 166 genes.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`), label info (`.obs['labels']`), spatial info (`.obs['x_coord']`, `.obs['y_coord']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.prefrontalcortex_starmap()
