# scanpy.datasets.moignard15

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.moignard15.html

scanpy.datasets.moignard15()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L204-L258)  
Hematopoiesis in early mouse embryos \[[Moignard *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id46 "Victoria Moignard, Steven Woodhouse, Laleh Haghverdi, Andrew J Lilly, Yosuke Tanaka, Adam C Wilkinson, Florian Buettner, Iain C Macaulay, Wajid Jawaid, Evangelia Diamanti, Shin-Ichi Nishikawa, Nir Piterman, Valerie Kouskoff, Fabian J Theis, Jasmin Fisher, and Berthold Göttgens. Decoding the regulatory network of early blood development from single-cell gene expression measurements. Nature Biotechnology, 33(3):269–276, feb 2015. URL: https://doi.org/10.1038/nbt.3154, doi:10.1038/nbt.3154.")\].

The data was obtained using qRT–PCR. [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "(in anndata v0.13.3.post0)") contains the normalized dCt values from supp. table 7 of the publication.

[`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)")`["exp_groups"]` contains the stages derived by flow sorting and GFP marker status: “primitive streak” (`PS`), “neural plate” (`NP`), “head fold (`HF`), “four somite” blood/GFP⁺ (4SG), and “four somite” endothelial/GFP¯ (`4SFG`).

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.moignard15()
    UserWarning: Unknown extension is not supported and will be removed
        warn(msg)
    AnnData object with n_obs × n_vars = 3934 × 42
        obs: 'exp_groups'
        uns: 'iroot', 'exp_groups_colors'
        layers: None (.X)
