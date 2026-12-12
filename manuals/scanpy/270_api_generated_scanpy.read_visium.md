# scanpy.read_visium

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.read_visium.html

scanpy.read_visium(*path*, *genome=None*, *\**, *count_file='filtered_feature_bc_matrix.h5'*, *library_id=None*, *load_images=True*, *source_image_path=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/io/_read.py#L354-L510)  
Read 10x-Genomics-formatted visum dataset.

Deprecated: The function read_visium is deprecated and will be removed in the future. Use :func:\`squidpy.read.visium\` instead.

Deprecated since version 1.11.0: Use [`squidpy.read.visium()`](https://squidpy.readthedocs.io/en/stable/api/squidpy.read.visium.html#squidpy.read.visium "(in Project name not set v1.8.4)") instead.

In addition to reading regular 10x output, this looks for the `spatial` folder and loads images, coordinates and scale factors. Based on the [Space Ranger output docs](https://scanpy.scverse.org/en/stable/api/generated/%3Chttps:/support.10xgenomics.com/spatial-gene-expression/software/pipelines/latest/output/overview%3E).

See [`spatial()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.spatial.html#scanpy.pl.spatial "scanpy.pl.spatial") for a compatible plotting function.

Parameters:  
**path** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Path to directory for visium datafiles.

**genome** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Filter expression to genes within this genome.

**count_file** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'filtered_feature_bc_matrix.h5'`)  
Which file in the passed directory to use as the count file. Typically would be one of: ‘filtered_feature_bc_matrix.h5’ or ‘raw_feature_bc_matrix.h5’.

**library_id** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Identifier for the visium library. Can be modified when concatenating multiple adata objects.

**source_image_path** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Path to the high-resolution tissue image. Path will be included in `.uns["spatial"][library_id]["metadata"]["source_image_path"]`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix, where observations/cells are named by their barcode and variables/genes by gene name. Stores the following information:

[`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "(in anndata v0.13.3.post0)")  
The data matrix is stored

[`obs_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs_names.html#anndata.AnnData.obs_names "(in anndata v0.13.3.post0)")  
Cell names

[`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "(in anndata v0.13.3.post0)")  
Gene names for a feature barcode matrix, probe names for a probe bc matrix

[`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "(in anndata v0.13.3.post0)")`['gene_ids']`  
Gene IDs

[`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "(in anndata v0.13.3.post0)")`['feature_types']`  
Feature types

[`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)")`[filtered_barcodes]`  
filtered barcodes if present in the matrix

[`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "(in anndata v0.13.3.post0)")  
Any additional metadata present in /matrix/features is read in.

[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)")`['spatial']`  
Dict of spaceranger output files with ‘library_id’ as key

[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)")`['spatial'][library_id]['images']`  
Dict of images (`'hires'` and `'lowres'`)

[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)")`['spatial'][library_id]['scalefactors']`  
Scale factors for the spots

[`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)")`['spatial'][library_id]['metadata']`  
Files metadata: ‘chemistry_description’, ‘software_version’, ‘source_image_path’

[`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)")`['spatial']`  
Spatial spot coordinates, usable as `basis` by [`embedding()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.embedding.html#scanpy.pl.embedding "scanpy.pl.embedding").
