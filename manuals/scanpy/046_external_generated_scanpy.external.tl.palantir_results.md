# scanpy.external.tl.palantir_results

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.palantir_results.html

scanpy.external.tl.palantir_results(*adata*, *early_cell*, *\**, *ms_data='X_palantir_multiscale'*, *terminal_states=None*, *knn=30*, *num_waypoints=1200*, *n_jobs=-1*, *scale_components=True*, *use_early_cell_as_start=False*, *max_iterations=25*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_palantir.py#L261-L333)  
Run Palantir.

Deprecated: The function palantir_results is deprecated and will be removed in the future. Use :func:\`palantir.core.run_palantir\` directly.

Deprecated since version 1.13.0: Use [`palantir.core.run_palantir()`](https://palantir.readthedocs.io/en/stable/core.html#palantir.core.run_palantir "(in Palantir)") directly.

A convenience function that wraps `palantir.core.run_palantir` to compute branch probabilities and waypoints.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
An AnnData object.

**early_cell** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Start cell for pseudotime construction.

**ms_data** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X_palantir_multiscale'`)  
Palantir multi scale data matrix,

**terminal_states** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
List of user defined terminal states

**knn** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of nearest neighbors for graph construction.

**num_waypoints** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1200`)  
Number of waypoints to sample.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `-1`)  
Number of jobs for parallel processing.

**scale_components** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Transform features by scaling each feature to a given range. Consult the documentation for `sklearn.preprocessing.minmax_scale`.

**use_early_cell_as_start** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Use `early_cell` as `start_cell`, instead of determining it from the boundary cells closest to the defined `early_cell`.

**max_iterations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `25`)  
Maximum number of iterations for pseudotime convergence.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
PResults object with pseudotime, entropy, branch probabilities and waypoints.
