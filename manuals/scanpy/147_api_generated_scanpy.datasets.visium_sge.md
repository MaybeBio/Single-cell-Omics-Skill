# scanpy.datasets.visium_sge

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.visium_sge.html

scanpy.datasets.visium_sge(*sample_id='V1_Breast_Cancer_Block_A_Section_1'*, *\**, *include_hires_tiff=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L577-L629)  
Processed Visium Spatial Gene Expression data from 10x Genomics’ database.

Deprecated: The function visium_sge is deprecated and will be removed in the future. Use :func:\`squidpy.datasets.visium\` instead.

Deprecated since version 1.11.0: Use [`squidpy.datasets.visium()`](https://squidpy.readthedocs.io/en/stable/api/squidpy.datasets.visium.html#squidpy.datasets.visium "(in Project name not set v1.8.4)") instead.

The [database](https://support.10xgenomics.com/spatial-gene-expression/datasets) can be browsed online to find the `sample_id` you want.

Parameters:  
**sample_id** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'V1_Breast_Cancer_Block_A_Section_1'`, `'V1_Breast_Cancer_Block_A_Section_2'`, `'V1_Human_Heart'`, `'V1_Human_Lymph_Node'`, `'V1_Mouse_Kidney'`, `'V1_Adult_Mouse_Brain'`, `'V1_Mouse_Brain_Sagittal_Posterior'`, `'V1_Mouse_Brain_Sagittal_Posterior_Section_2'`, `'V1_Mouse_Brain_Sagittal_Anterior'`, `'V1_Mouse_Brain_Sagittal_Anterior_Section_2'`, `'V1_Human_Brain_Section_1'`, `'V1_Human_Brain_Section_2'`, `'V1_Adult_Mouse_Brain_Coronal_Section_1'`, `'V1_Adult_Mouse_Brain_Coronal_Section_2'`, `'Targeted_Visium_Human_Cerebellum_Neuroscience'`, `'Parent_Visium_Human_Cerebellum'`, `'Targeted_Visium_Human_SpinalCord_Neuroscience'`, `'Parent_Visium_Human_SpinalCord'`, `'Targeted_Visium_Human_Glioblastoma_Pan_Cancer'`, `'Parent_Visium_Human_Glioblastoma'`, `'Targeted_Visium_Human_BreastCancer_Immunology'`, `'Parent_Visium_Human_BreastCancer'`, `'Targeted_Visium_Human_OvarianCancer_Pan_Cancer'`, `'Targeted_Visium_Human_OvarianCancer_Immunology'`, `'Parent_Visium_Human_OvarianCancer'`, `'Targeted_Visium_Human_ColorectalCancer_GeneSignature'`, `'Parent_Visium_Human_ColorectalCancer'`\] (default: `'V1_Breast_Cancer_Block_A_Section_1'`)  
The ID of the data sample in 10x’s spatial database.

**include_hires_tiff** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Download and include the high-resolution tissue image (tiff) in `adata.uns["spatial"][sample_id]["metadata"]["source_image_path"]`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.visium_sge(sample_id="V1_Breast_Cancer_Block_A_Section_1")
    FutureWarning: The function visium_sge is deprecated and will be removed in the future. Use :func:`squidpy.datasets.visium` instead.
        sc.datasets.visium_sge(sample_id="V1_Breast_Cancer_Block_A_Section_1")
    UserWarning: Variable names are not unique. To make them unique, call `.var_names_make_unique`.
        ...
    AnnData object with n_obs × n_vars = 3798 × 36601
        obs: 'in_tissue', 'array_row', 'array_col'
        var: 'gene_ids', 'feature_types', 'genome'
        uns: 'spatial'
        obsm: 'spatial'
        layers: None (.X)
