# scanpy.tl.dpt

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dpt.html

scanpy.tl.dpt(*adata*, *n_dcs=10*, *\**, *n_branchings=0*, *min_group_size=0.01*, *allow_kendall_tau_shift=True*, *use=None*, *out=False*, *neighbors_key=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_dpt.py#L64-L283)  
Infer progression of cells through geodesic distance along the graph \[[Haghverdi *et al.*, 2016](https://scanpy.scverse.org/en/stable/references.html#id24 "Laleh Haghverdi, Maren Büttner, F Alexander Wolf, Florian Buettner, and Fabian J Theis. Diffusion pseudotime robustly reconstructs lineage branching. Nature Methods, 13(10):845–848, aug 2016. URL: https://doi.org/10.1038/nmeth.3971, doi:10.1038/nmeth.3971."), [Wolf *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\].

Reconstruct the progression of a biological process from snapshot data. `Diffusion Pseudotime` was introduced by Haghverdi *et al.* \[[2016](https://scanpy.scverse.org/en/stable/references.html#id24 "Laleh Haghverdi, Maren Büttner, F Alexander Wolf, Florian Buettner, and Fabian J Theis. Diffusion pseudotime robustly reconstructs lineage branching. Nature Methods, 13(10):845–848, aug 2016. URL: https://doi.org/10.1038/nmeth.3971, doi:10.1038/nmeth.3971.")\] and implemented within Scanpy \[[Wolf *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id78 "F. Alexander Wolf, Philipp Angerer, and Fabian J. Theis. Scanpy: large-scale single-cell gene expression data analysis. Genome Biology, 19(1):15, feb 2018. URL: https://doi.org/10.1186/s13059-017-1382-0, doi:10.1186/s13059-017-1382-0.")\]. Here, we use a further developed version, which is able to deal with disconnected graphs \[[Wolf *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\] and can be run in a `hierarchical` mode by setting the parameter `n_branchings>1`. We recommend, however, to only use [`dpt()`](#scanpy.tl.dpt "scanpy.tl.dpt") for computing pseudotime (`n_branchings=0`) and to detect branchings via [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.paga.html#scanpy.tl.paga "scanpy.tl.paga"). For pseudotime, you need to annotate your data with a root cell. For instance:

    adata.uns["iroot"] = np.flatnonzero(adata.obs["cell_types"] == "Stem")[0]

This requires running [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors"), first. In order to reproduce the original implementation of DPT, use `method=='gauss'`. Using the default `method=='umap'` only leads to minor quantitative differences, though.

Added in version 1.1.

[`dpt()`](#scanpy.tl.dpt "scanpy.tl.dpt") also requires to run [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap") first. As previously, [`dpt()`](#scanpy.tl.dpt "scanpy.tl.dpt") came with a default parameter of `n_dcs=10` but [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap") has a default parameter of `n_comps=15`, you need to pass `n_comps=10` in [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap") in order to exactly reproduce previous [`dpt()`](#scanpy.tl.dpt "scanpy.tl.dpt") results.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**n_dcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)  
The number of diffusion components to use.

**n_branchings** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)  
Number of branchings to detect.

**min_group_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)  
During recursive splitting of branches (‘dpt groups’) for `n_branchings` \> 1, do not consider groups that contain less than `min_group_size` data points. If a float, `min_group_size` refers to a fraction of the total number of data points.

**allow_kendall_tau_shift** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If a very small branch is detected upon splitting, shift away from maximum correlation in Kendall tau criterion of Haghverdi *et al.* \[[2016](https://scanpy.scverse.org/en/stable/references.html#id24 "Laleh Haghverdi, Maren Büttner, F Alexander Wolf, Florian Buettner, and Fabian J Theis. Diffusion pseudotime robustly reconstructs lineage branching. Nature Methods, 13(10):845–848, aug 2016. URL: https://doi.org/10.1038/nmeth.3971, doi:10.1038/nmeth.3971.")\] to stabilize the splitting.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: It’s only used to compute a missing diffusion map: run `tl.diffmap(adata, use=...)` first instead.

If not specified, dpt looks in .uns\[‘neighbors’\] for neighbors settings and .obsp\[‘connectivities’\] and .obsp\[‘distances’\] for connectivities and distances, respectively (default storage places for pp.neighbors). If specified, dpt looks in .uns\[neighbors_key\] for neighbors settings and .obsp\[.uns\[neighbors_key\]\[‘connectivities_key’\]\] and .obsp\[.uns\[neighbors_key\]\[‘distances_key’\]\] for connectivities and distances, respectively.

**use** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap") wrote its results, i.e. the `out` passed to it, e.g. `A.obsm['k']` (with its `.uns` entry `'k'`). If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the default places.

**out** [`DptOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptOut.html#scanpy.tl.DptOut "scanpy.tools._dpt.DptOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'pseudotime': A.obs['pt']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. The [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entry is named after `pseudotime`’s key, so a mapping has to include `pseudotime`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`DptResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.html#scanpy.tl.DptResult "scanpy.tl.DptResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`pseudotime`  
By default written to `A.obs['dpt_pseudotime']`.

`groups`  
By default written to `A.obs['dpt_groups']`.

`order`  
By default written to `A.obs['dpt_order']`.

`order_indices`  
By default written to `A.obs['dpt_order_indices']`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Copy instance before computation and return a copy. Otherwise, perform computation inplace and return `None`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`DptResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.html#scanpy.tl.DptResult "scanpy.tools._dpt.DptResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs as a [`DptResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.DptResult.html#scanpy.tl.DptResult "scanpy.tl.DptResult") if `out=True` (without the `.uns` entries), else `None`. By default sets the following fields (see `out` for others; if `n_branchings==0`, only `adata.obs['dpt_pseudotime']` and `adata.uns['iroot']` are written):

`adata.obs['dpt_pseudotime']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `float`)  
Array of dim (number of samples) that stores the pseudotime of each cell, that is, the DPT distance with respect to the root cell.

`adata.obs['dpt_groups']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `category`)  
Array of dim (number of samples) that stores the subgroup id (‘0’, ‘1’, …) for each cell. The groups typically correspond to ‘progenitor cells’, ‘undecided cells’ or ‘branches’ of a process.

`adata.obs['dpt_order']`, `adata.obs['dpt_order_indices']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `int`)  
The ordering of cells by segment and pseudotime, and its inverse.

`adata.uns['dpt_changepoints']`, `adata.uns['dpt_grouptips']`[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")  
The change points separating segments in that ordering, and the tip cells of segments.

`adata.uns['iroot']`[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")  
The root cell’s index, which might have changed (e.g. when subsampling).

Notes

The tool is similar to the R package `destiny` of Angerer *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id4 "Philipp Angerer, Laleh Haghverdi, Maren Büttner, Fabian J. Theis, Carsten Marr, and Florian Buettner. Destiny: diffusion maps for large-scale single-cell data in r. Bioinformatics, 32(8):1241–1243, dec 2015. URL: https://doi.org/10.1093/bioinformatics/btv715, doi:10.1093/bioinformatics/btv715.")\].
