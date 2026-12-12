# scanpy.datasets.paul15

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.paul15.html

scanpy.datasets.paul15()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L261-L315)  
Development of Myeloid Progenitors \[[Paul *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id52 "Franziska Paul, Ya’ara Arkin, Amir Giladi, Diego Adhemar Jaitin, Ephraim Kenigsberg, Hadas Keren-Shaul, Deborah Winter, David Lara-Astiaso, Meital Gury, Assaf Weiner, Eyal David, Nadav Cohen, Felicia Kathrine Bratt Lauridsen, Simon Haas, Andreas Schlitzer, Alexander Mildner, Florent Ginhoux, Steffen Jung, Andreas Trumpp, Bo Torben Porse, Amos Tanay, and Ido Amit. Transcriptional heterogeneity and lineage commitment in myeloid progenitors. Cell, 163(7):1663–1677, dec 2015. URL: https://doi.org/10.1016/j.cell.2015.11.013, doi:10.1016/j.cell.2015.11.013.")\].

Non-logarithmized raw data.

The data has been sent out by Email from the Amit Lab. An R version for loading the data can be found [here](https://github.com/theislab/scAnalysisTutorial).

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.paul15()
    AnnData object with n_obs × n_vars = 2730 × 3451
        obs: 'paul15_clusters'
        uns: 'iroot'
        layers: None (.X)
