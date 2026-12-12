# scanpy.io.read_10x_mtx

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_10x_mtx.html

scanpy.io.read_10x_mtx(*path*, *\**, *var_names='gene_symbols'*, *make_unique=True*, *cache=False*, *cache_compression=sc.settings.cache_compression*, *gex_only=True*, *prefix=None*, *compressed=True*, *sparse_format='csr'*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/io/_read.py#L513-L585)  
Read 10x-Genomics-formatted mtx directory.

Parameters:  
**path** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Path to directory for `.mtx` and `.tsv` files, e.g. ‘./filtered_gene_bc_matrices/hg19/’.

**var_names** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene_symbols'`, `'gene_ids'`\] (default: `'gene_symbols'`)  
The variables index.

**make_unique** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to make the variables index unique by appending ‘-1’, ‘-2’ etc. or not.

**cache** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `False`, read from source, if `True`, read from fast ‘h5ad’ cache.

**cache_compression** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gzip'`, `'lzf'`\] \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `sc.settings.cache_compression`)  
See the h5py [Filter pipeline](https://docs.h5py.org/en/stable/high/dataset.html#dataset-compression "(in h5py v3.16)"). (Default: `settings.cache_compression`)

**gex_only** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Only keep ‘Gene Expression’ data and ignore other feature types, e.g. ‘Antibody Capture’, ‘CRISPR Guide Capture’, or ‘Custom’

**prefix** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Any prefix before `matrix.mtx`, `genes.tsv` and `barcodes.tsv`. For instance, if the files are named `patientA_matrix.mtx`, `patientA_genes.tsv` and `patientA_barcodes.tsv` the prefix is `patientA_`. (Default: no prefix)

**compressed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to expect Cell Ranger v3+ files (.mtx, features.tsv, barcodes.tsv) to be gzipped. If True, ‘.gz’ suffix is appended to filenames. Set to False for STARsolo output. Has no effect on legacy (v2-) files.

**sparse_format** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'csr'`, `'csc'`, `'coo'`\] (default: `'csr'`)  
The sparse matrix format.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
An [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object
