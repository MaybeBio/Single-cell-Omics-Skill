# scanpy.pp.calculate_qc_metrics

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.calculate_qc_metrics.html

scanpy.pp.calculate_qc_metrics(*adata*, *\**, *expr_type='counts'*, *var_type='genes'*, *qc_vars=()*, *percent_top=(50*, *100*, *200*, *500)*, *use=None*, *out=True (sc.settings.preset='scanpy-v1' – changes in 2.0)*, *log1p=True*, *parallel=None*, *layer=None*, *use_raw=False*, *inplace=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_qc.py#L230-L381)  
Calculate quality control metrics.

Calculates a number of qc metrics for an AnnData object, see section `Returns` for specifics. Largely based on `calculateQCMetrics` from scater \[[McCarthy *et al.*, 2017](https://scanpy.scverse.org/en/stable/references.html#id44 "Davis J McCarthy, Kieran R Campbell, Aaron T L Lun, and Quin F Wills. Scater: pre-processing, quality control, normalization and visualization of single-cell RNA-seq data in r. Bioinformatics, 33(8):1179–1186, jan 2017. URL: https://doi.org/10.1093/bioinformatics/btw777, doi:10.1093/bioinformatics/btw777.")\]. Currently is most efficient on a sparse CSR or dense matrix.

Note that this method can take a while to compile on the first call. That result is then cached to disk to be used later.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ✅                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ✅                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**expr_type** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'counts'`)  
Name of kind of values in X.

**var_type** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'genes'`)  
The kind of thing the variables are.

**qc_vars** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `()`)  
Keys for boolean columns of `.var` which identify variables you could want to control for (e.g. “ERCC” or “mito”).

**percent_top** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `(50, 100, 200, 500)`)  
List of ranks (where genes are ranked by expression) at which the cumulative proportion of expression will be reported as a percentage. This can be used to assess library complexity. Ranks are considered 1-indexed, and if empty or None don’t calculate.

E.g. `percent_top=[50]` finds cumulative proportion to the 50th most expressed gene.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which matrix to use for expression values. Given by an accessor, e.g. `A.X` or `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

**use_raw** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: [`raw`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.raw.html#anndata.AnnData.raw "(in anndata v0.13.3.post0)") is deprecated. Keep the data in a layer instead.

If True, use `adata.raw.X` for expression values instead of `adata.X`.

**out** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`QcMetricsOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsOut.html#scanpy.pp.QcMetricsOut "scanpy.preprocessing._qc.QcMetricsOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` (default: `True (sc.settings.preset='scanpy-v1' – changes in 2.0)`)  
Where to write the metrics. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written as columns of `.obs` and `.var` (see below). An accessor like `A.obsm['qc']` writes the metrics tables as whole [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")s to `.obsm['qc']` and `.varm['qc']` instead. A mapping writes only the tables it names, e.g. `{'obs': A.obsm['qc']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`QcMetricsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.html#scanpy.pp.QcMetricsResult "scanpy.pp.QcMetricsResult") instead of written. The default depends on [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"): [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)") for [`ScanpyV1`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV1 "scanpy.Preset.ScanpyV1"), [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)") for [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview").

**log1p** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Set to `False` to skip computing `log1p` transformed annotations.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out=False` instead of `inplace=True`.

Whether to place calculated metrics in `adata`’s `.obs` and `.var`.

Return type:  
[`QcMetricsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.html#scanpy.pp.QcMetricsResult "scanpy.preprocessing._qc.QcMetricsResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the calculated metrics (as [`QcMetricsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.html#scanpy.pp.QcMetricsResult "scanpy.pp.QcMetricsResult")) if `out=True`, else `None`. With `out=False`, sets the following columns of `adata.obs` and `adata.var` (an accessor or mapping writes them as tables instead, see `out`):

Observation level metrics include:

`total_{var_type}_by_{expr_type}`  
E.g. “total_genes_by_counts”. Number of genes with positive counts in a cell.

`total_{expr_type}`  
E.g. “total_counts”. Total number of counts for a cell.

`pct_{expr_type}_in_top_{n}_{var_type}` – for `n` in `percent_top`  
E.g. “pct_counts_in_top_50_genes”. Cumulative percentage of counts for 50 most expressed genes in a cell.

`total_{expr_type}_{qc_var}` – for `qc_var` in `qc_vars`  
E.g. “total_counts_mito”. Total number of counts for variables in `qc_vars`.

`pct_{expr_type}_{qc_var}` – for `qc_var` in `qc_vars`  
E.g. “pct_counts_mito”. Proportion of total counts for a cell which are mitochondrial.

Variable level metrics include:

`total_{expr_type}`  
E.g. “total_counts”. Sum of counts for a gene.

`mean_{expr_type}`  
E.g. “mean_counts”. Mean expression over all cells.

`n_cells_by_{expr_type}`  
E.g. “n_cells_by_counts”. Number of cells this expression is measured in.

`pct_dropout_by_{expr_type}`  
E.g. “pct_dropout_by_counts”. Percentage of cells this feature does not appear in.

Example

Calculate qc metrics for visualization.

    import scanpy as sc
    import seaborn as sns

    pbmc = sc.datasets.pbmc3k()
    pbmc.var["mito"] = pbmc.var_names.str.startswith("MT-")
    sc.pp.calculate_qc_metrics(pbmc, qc_vars=["mito"], out=False)
    sns.jointplot(
        data=pbmc.obs,
        x="log1p_total_counts",
        y="log1p_n_genes_by_counts",
        kind="hex",
    )

    <seaborn.axisgrid.JointGrid at 0x707cd428b380>

![](https://scanpy.scverse.org/en/stable/_images/b93b59f25fe96f477bae8192f805d5438bbb8fc4e0e52c5204cd0eeffb774c5e.png)

    sns.histplot(pbmc.obs["pct_counts_mito"])

    <Axes: xlabel='pct_counts_mito', ylabel='Count'>

![](https://scanpy.scverse.org/en/stable/_images/93c6721acfc1800b726e3b39a6205b0d11f83a2e92dbe0f9fb15265d3f074bec.png)
