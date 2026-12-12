# scanpy.external.tl.harmony_timeseries

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.harmony_timeseries.html

scanpy.external.tl.harmony_timeseries(*adata*, *tp*, *\**, *n_neighbors=30*, *n_components=1000*, *n_jobs=-2*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_harmony_timeseries.py#L18-L179)  
Harmony time series for data visualization with augmented affinity matrix at discrete time points \[[Nowotschin *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id49 "Sonja Nowotschin, Manu Setty, Ying-Yi Kuo, Vincent Liu, Vidur Garg, Roshan Sharma, Claire S. Simon, Nestor Saiz, Rui Gardner, Stéphane C. Boutet, Deanna M. Church, Pamela A. Hoodless, Anna-Katerina Hadjantonakis, and Dana Pe’er. The emergent landscape of the mouse gut endoderm at single-cell resolution. Nature, 569(7756):361–367, apr 2019. URL: https://doi.org/10.1038/s41586-019-1127-1, doi:10.1038/s41586-019-1127-1.")\].

Deprecated: The function harmony_timeseries is deprecated and will be removed in the future. Use the \`harmonyTS \<https://github.com/dpeerlab/Harmony\>\`\_ package directly.

Deprecated since version 1.13.0: Use the [harmonyTS](https://github.com/dpeerlab/Harmony) package directly.

Harmony time series is a framework for data visualization, trajectory detection and interpretation for scRNA-seq data measured at discrete time points. Harmony constructs an augmented affinity matrix by augmenting the kNN graph affinity matrix with mutually nearest neighbors between successive time points. This augmented affinity matrix forms the basis for generated a force directed layout for visualization and also serves as input for computing the diffusion operator which can be used for trajectory detection using [Palantir](https://github.com/dpeerlab/Palantir).

Note

More information and bug reports [here](https://github.com/dpeerlab/Harmony).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix of shape n_obs `×` n_vars. Rows correspond to cells and columns to genes. Rows represent two or more time points, where replicates of the same time point are consecutive in order.

**tp** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
key name of observation annotation `.obs` representing time points. Time points should be categorical of `dtype=category`. The unique categories for the categorical will be used as the time points to construct the timepoint connections.

**n_neighbors** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of nearest neighbors for graph construction.

**n_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1000`)  
Minimum number of principal components to use. Specify `None` to use pre-computed components. The higher the value the better to capture 85% of the variance.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `-2`)  
Nearest Neighbors will be computed in parallel using n_jobs.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy instead of writing to `adata`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Depending on `copy`, returns or updates `.obsm`, `.obsp` and `.uns` with the following:

**X_harmony** - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), dtype `float`)  
force directed layout

**harmony_aff** - [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") ([`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), dtype `float`)  
affinity matrix

**harmony_aff_aug** - [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") ([`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), dtype `float`)  
augmented affinity matrix

**harmony_timepoint_var** - `str` ([`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)"))  
The name of the variable passed as `tp`

**harmony_timepoint_connections** - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)"), dtype `str`)  
The links between time points

Example

    >>> from itertools import product
    >>> import pandas as pd
    >>> from anndata import AnnData, concat
    >>> import scanpy as sc
    >>> import scanpy.external as sce

**Load** `AnnData`

A sample with real data is available [here](https://github.com/dpeerlab/Harmony/tree/master/data).

Random data sets of three time points with two replicates each:

    >>> adata_ref = sc.datasets.pbmc3k()
    >>> start = [596, 615, 1682, 1663, 1409, 1432]
    >>> adata = concat(
    ...     [adata_ref[i : i + 1000] for i in start],
    ...     join="outer",
    ...     label="sample",
    ...     keys=[f"sa{i}_Rep{j}" for i, j in product((1, 2, 3), (1, 2))],
    ...     index_unique="-",
    ... )
    >>> time_points = adata.obs["sample"].str.split("_", expand=True)[0]
    >>> adata.obs["time_points"] = pd.Categorical(
    ...     time_points, categories=["sa1", "sa2", "sa3"]
    ... )

Normalize and filter for highly expressed genes

    >>> sc.pp.normalize_total(adata, target_sum=10000)
    >>> sc.pp.log1p(adata)
    >>> sc.pp.highly_variable_genes(adata, n_top_genes=1000, subset=True)

Run harmony_timeseries

    >>> sce.tl.harmony_timeseries(adata, tp="time_points", n_components=500)
    FutureWarning: The function harmony_timeseries is deprecated and will be removed in the future. Use the `harmonyTS <https://github.com/dpeerlab/Harmony>`_ package directly.
        sce.tl.harmony_timeseries(adata, tp="time_points", n_components=500)

Plot time points:

    >>> sce.pl.harmony_timeseries(adata)
    FutureWarning: The function harmony_timeseries is deprecated and will be removed in the future. Use :func:`scanpy.pl.embedding` with ``basis='harmony'`` instead.
        sce.pl.harmony_timeseries(adata)

For further demonstration of Harmony visualizations please follow the notebook [Harmony_sample_notebook.ipynb](https://github.com/dpeerlab/Harmony/blob/master/notebooks/Harmony_sample_notebook.ipynb). It provides a comprehensive guide to draw *gene expression trends*, amongst other things.
