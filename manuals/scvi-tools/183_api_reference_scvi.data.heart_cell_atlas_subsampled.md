# scvi.data.heart_cell_atlas_subsampled

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.heart_cell_atlas_subsampled.html

# scvi.data.heart_cell_atlas_subsampled

scvi.data.heart_cell_atlas_subsampled(*save_path='data/'*, *remove_nuisance_clusters=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L601-L638)
Combined single cell and single nuclei RNA-Seq data of 485K cardiac cells with annotations.

Dataset was filtered down randomly to 20k cells using [`subsample()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.subsample.html#scanpy.pp.subsample "(in Scanpy v1.13.0)"). The original data can be downloaded from <https://www.heartcellatlas.org/#DataSources>.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**remove_nuisance_clusters** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Remove doublets and unsassigned cells

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData

Notes

The data were filtered using the following sequence:

    >>> adata = anndata.read_h5ad(path_to_anndata)
    >>> bdata = sc.pp.subsample(adata, n_obs=20000, copy=True)
    >>> sc.pp.filter_genes(bdata, min_counts=3)
    >>> bdata.write_h5ad(path, compression="gzip")

Examples

    >>> import scvi
    >>> adata = scvi.data.heart_cell_atlas_subsampled()
