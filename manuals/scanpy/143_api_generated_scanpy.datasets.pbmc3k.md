# scanpy.datasets.pbmc3k

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.pbmc3k.html

scanpy.datasets.pbmc3k()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L434-L483)  
3k PBMCs from 10x Genomics.

The data consists in 3k PBMCs from a Healthy Donor and is freely available from 10x Genomics ([file](https://cf.10xgenomics.com/samples/cell-exp/1.1.0/pbmc3k/pbmc3k_filtered_gene_bc_matrices.tar.gz) from this [webpage](https://support.10xgenomics.com/single-cell-gene-expression/datasets/1.1.0/pbmc3k)).

The exact same data is also used in Seurat’s [basic clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial.html).

Note

This downloads 5.9 MB of data upon the first call of the function and stores it in [`datasetdir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.datasetdir "scanpy.settings.datasetdir")`/pbmc3k_raw.h5ad`.

The following code was run to produce the file.

    adata = sc.io.read_10x_mtx(
        # the directory with the `.mtx` file
        './data/filtered_gene_bc_matrices/hg19/',
        # use gene symbols for the variable names (variables-axis index)
        var_names='gene_symbols',
        # write a cache file for faster subsequent reading
        cache=True,
    )

    adata.var_names_make_unique()  # this is unnecessary if using 'gene_ids'
    adata.write('write/pbmc3k_raw.h5ad', compression='gzip')

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.pbmc3k()
    AnnData object with n_obs × n_vars = 2700 × 32738
        var: 'gene_ids'
        layers: None (.X)
