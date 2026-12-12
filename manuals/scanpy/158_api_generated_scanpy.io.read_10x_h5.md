# scanpy.io.read_10x_h5

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_10x_h5.html

scanpy.io.read_10x_h5(*filename*, *\**, *genome=None*, *gex_only=True*, *backup_url=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/io/_read.py#L161-L233)  
Read 10x-Genomics-formatted hdf5 file.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Path to a 10x hdf5 file.

**genome** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Filter expression to genes within this genome. For legacy 10x h5 files, this must be provided if the data contains more than one genome.

**gex_only** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Only keep ‘Gene Expression’ data and ignore other feature types, e.g. ‘Antibody Capture’, ‘CRISPR Guide Capture’, or ‘Custom’

**backup_url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Retrieve the file from an URL if not present on disk.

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
