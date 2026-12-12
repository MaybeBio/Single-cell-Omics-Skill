# scanpy.datasets.toggleswitch

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.toggleswitch.html

scanpy.datasets.toggleswitch()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L318-L347)  
Simulated toggleswitch.

Deprecated: The function toggleswitch is deprecated and will be removed in the future.

Deprecated since version 1.13.0.

Data obtained simulating a simple toggleswitch \[[Gardner *et al.*, 2000](https://scanpy.scverse.org/en/stable/references.html#id21 "Timothy S. Gardner, Charles R. Cantor, and James J. Collins. Construction of a genetic toggle switch in escherichia coli. Nature, 403(6767):339–342, jan 2000. URL: https://doi.org/10.1038/35002131, doi:10.1038/35002131.")\]

Simulate via [`sim()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.sim.html#scanpy.tl.sim "scanpy.tl.sim").

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.toggleswitch()
    FutureWarning: The function toggleswitch is deprecated and will be removed in the future.
        sc.datasets.toggleswitch()
    UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
        ...
    AnnData object with n_obs × n_vars = 200 × 2
        uns: 'iroot'
        layers: None (.X)
