# scanpy.datasets.krumsiek11

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.krumsiek11.html

scanpy.datasets.krumsiek11()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L152-L201)  
Simulated myeloid progenitors \[[Krumsiek *et al.*, 2011](https://scanpy.scverse.org/en/stable/references.html#id35 "Jan Krumsiek, Carsten Marr, Timm Schroeder, and Fabian J. Theis. Hierarchical differentiation of myeloid progenitors is encoded in the transcription factor network. PLoS ONE, 6(8):e22649, aug 2011. URL: https://doi.org/10.1371/journal.pone.0022649, doi:10.1371/journal.pone.0022649.")\].

The literature-curated boolean network from Krumsiek *et al.* \[[2011](https://scanpy.scverse.org/en/stable/references.html#id35 "Jan Krumsiek, Carsten Marr, Timm Schroeder, and Fabian J. Theis. Hierarchical differentiation of myeloid progenitors is encoded in the transcription factor network. PLoS ONE, 6(8):e22649, aug 2011. URL: https://doi.org/10.1371/journal.pone.0022649, doi:10.1371/journal.pone.0022649.")\] was used to simulate the data. It describes development to four cell fates annotated in [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)")`["cell_type"]`: “monocyte” (`Mo`), “erythrocyte” (`Ery`), “megakaryocyte” (`Mk`) and “neutrophil” (`Neu`).

See also the discussion of this data in Wolf *et al.* \[[2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\].

Simulate via [`sim()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.sim.html#scanpy.tl.sim "scanpy.tl.sim").

The observation names are simulation time steps, which repeat across branches. With [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview"), they are made unique.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.krumsiek11()
    UserWarning: Observation names are not unique. To make them unique, call `.obs_names_make_unique`.
        ...
    AnnData object with n_obs × n_vars = 640 × 11
        obs: 'cell_type'
        uns: 'iroot', 'highlights'
        layers: None (.X)
