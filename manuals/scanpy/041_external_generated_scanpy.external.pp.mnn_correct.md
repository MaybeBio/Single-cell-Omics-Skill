# scanpy.external.pp.mnn_correct

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pp.mnn_correct.html

scanpy.external.pp.mnn_correct(*\*datas*, *var_index=None*, *var_subset=None*, *batch_key='batch'*, *index_unique='-'*, *batch_categories=None*, *k=20*, *sigma=1.0*, *cos_norm_in=True*, *cos_norm_out=True*, *svd_dim=None*, *var_adj=True*, *compute_angle=False*, *mnn_order=None*, *svd_mode='rsvd'*, *do_concatenate=True*, *save_raw=False*, *n_jobs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pp/_mnn_correct.py#L18-L175)  
Correct batch effects by matching mutual nearest neighbors \[[Haghverdi *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id25 "Laleh Haghverdi, Aaron T L Lun, Michael D Morgan, and John C Marioni. Batch effects in single-cell rna-sequencing data are corrected by matching mutual nearest neighbors. Nature Biotechnology, 36(5):421–427, apr 2018. URL: https://doi.org/10.1038/nbt.4091, doi:10.1038/nbt.4091.")\] \[[Kang, 2018](https://scanpy.scverse.org/en/stable/references.html#id33 "Chris Kang. Mnnpy - mnn-correct in python. https://github.com/chriscainx/mnnpy, 2018. URL: https://github.com/chriscainx/mnnpy.")\].

Deprecated: The function mnn_correct is deprecated and will be removed in the future. For batch correction, use :func:\`scanpy.pp.bbknn\` or :func:\`scanpy.pp.combat\` instead.

Deprecated since version 1.13.0: For batch correction, use [`scanpy.pp.bbknn()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.bbknn.html#scanpy.pp.bbknn "scanpy.pp.bbknn") or [`scanpy.pp.combat()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.combat.html#scanpy.pp.combat "scanpy.pp.combat") instead.

This uses the implementation of [mnnpy](https://github.com/chriscainx/mnnpy) \[[Kang, 2018](https://scanpy.scverse.org/en/stable/references.html#id33 "Chris Kang. Mnnpy - mnn-correct in python. https://github.com/chriscainx/mnnpy, 2018. URL: https://github.com/chriscainx/mnnpy.")\].

Depending on `do_concatenate`, returns matrices or `AnnData` objects in the original order containing corrected expression values or a concatenated matrix or AnnData object.

Be reminded that it is not advised to use the corrected data matrices for differential expression testing.

More information and bug reports [here](https://scanpy.scverse.org/en/stable/external/generated/mnnpy).

Parameters:  
**datas** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")  
Expression matrices or AnnData objects. Matrices should be shaped like n_obs × n_vars (n_cell × n_gene) and have consistent number of columns. AnnData objects should have same number of variables.

**var_index** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The index (list of str) of vars (genes). Necessary when using only a subset of vars to perform MNN correction, and should be supplied with `var_subset`. When `datas` are AnnData objects, `var_index` is ignored.

**var_subset** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The subset of vars (list of str) to be used when performing MNN correction. Typically, a list of highly variable genes (HVGs). When set to `None`, uses all vars.

**batch_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'batch'`)  
The `batch_key` for [`concat()`](https://anndata.scverse.org/en/stable/generated/anndata.concat.html#anndata.concat "(in anndata v0.13.3.post0)"). Only valid when `do_concatenate` and supplying `AnnData` objects.

**index_unique** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'-'`)  
The `index_unique` for [`concat()`](https://anndata.scverse.org/en/stable/generated/anndata.concat.html#anndata.concat "(in anndata v0.13.3.post0)"). Only valid when `do_concatenate` and supplying `AnnData` objects.

**batch_categories** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The `batch_categories` for [`concat()`](https://anndata.scverse.org/en/stable/generated/anndata.concat.html#anndata.concat "(in anndata v0.13.3.post0)"). Only valid when `do_concatenate` and supplying AnnData objects.

**k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)  
Number of mutual nearest neighbors.

**sigma** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
The bandwidth of the Gaussian smoothing kernel used to compute the correction vectors. Default is 1.

**cos_norm_in** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether cosine normalization should be performed on the input data prior to calculating distances between cells.

**cos_norm_out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether cosine normalization should be performed prior to computing corrected expression values.

**svd_dim** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of dimensions to use for summarizing biological substructure within each batch. If None, biological components will not be removed from the correction vectors.

**var_adj** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to adjust variance of the correction vectors. Note this step takes most computing time.

**compute_angle** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to compute the angle between each cell’s correction vector and the biological subspace of the reference batch.

**mnn_order** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The order in which batches are to be corrected. When set to None, datas are corrected sequentially.

**svd_mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'svd'`, `'rsvd'`, `'irlb'`\] (default: `'rsvd'`)  
`'svd'` computes SVD using a non-randomized SVD-via-ID algorithm, while `'rsvd'` uses a randomized version. `'irlb'` perfores truncated SVD by implicitly restarted Lanczos bidiagonalization (forked from [airysen/irlbpy](https://github.com/airysen/irlbpy)).

**do_concatenate** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to concatenate the corrected matrices or AnnData objects. Default is True.

**save_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to save the original expression data in the [`raw`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.raw.html#anndata.AnnData.raw "(in anndata v0.13.3.post0)") attribute.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of jobs. When set to `None`, automatically uses [`scanpy.settings.n_jobs`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.n_jobs "scanpy.settings.n_jobs").

**kwargs**  
optional keyword arguments for irlb.

Return type:  
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)"), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\], [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]

Returns:  
datas[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Corrected matrix/matrices or AnnData object/objects, depending on the input type and `do_concatenate`.

mnn_list[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")\]  
A list containing MNN pairing information as DataFrames in each iteration step.

angle_list[`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
A list containing angles of each batch.
