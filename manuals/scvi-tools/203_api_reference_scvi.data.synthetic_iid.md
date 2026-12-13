# scvi.data.synthetic_iid

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html

# scvi.data.synthetic_iid

scvi.data.synthetic_iid(*batch_size=200*, *n_genes=100*, *n_proteins=100*, *n_regions=100*, *n_batches=2*, *n_labels=3*, *dropout_ratio=0.7*, *sparse_format=None*, *generate_coordinates=False*, *return_mudata=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L504-L598)
Synthetic multimodal dataset.

RNA and accessibility data are generated from a zero-inflated negative binomial, while protein data is generated from a negative binomial distribution. This dataset is just for testing purposes and not meant for modeling or research. Each value is independently and identically distributed.

Parameters:
**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `200`)
The number of cells per batch such that the total number of cells in the data is `batch_size * n_batches`.

**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)
The number of genes to generate.

**n_proteins** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)
The number of proteins to generate.

**n_regions** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)
The number of accessibility regions to generate.

**n_batches** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
The number of batches to generate.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `3`)
The number of cell type labels, distributed uniformly across batches.

**dropout_ratio** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.7`)
The expected percentage of zeros artificially added into the data for RNA and accessibility data.

**sparse_format** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Whether to store RNA, accessibility, and protein data as sparse arrays. One of the following:

- `None`: Store as a dense [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)").

- `"csr_matrix"`: Store as a [`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)").

- `"csc_matrix"`: Store as a [`scipy.sparse.csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)").

**generate_coordinates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to generate spatial coordinates for the cells.

**return_mudata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Returns a [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") if `True`, else [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")

Returns:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") (if `return_mudata=False`) with the following fields:

- `.obs["batch"]`: Categorical batch labels in the format `batch_{i}`.

- `.obs["labels"]`: Categorical cell type labels in the format `label_{i}`.

- `.obsm["protein_expression"]`: Protein expression matrix.

- `.uns["protein_names"]`: Array of protein names.

- `.obsm["accessibility"]`: Accessibility expression matrix.

- `.obsm["coordinates"]`: Spatial coordinates for the cells if `generate_coordinates` is `True`.

[`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") (if `return_mudata=True`) with the following fields:

- `.obs["batch"]`: Categorical batch labels in the format `batch_{i}`.

- `.obs["labels"]`: Categorical cell type labels in the format `label_{i}`.

- `.mod["rna"]`: RNA expression data.

- `.mod["protein_expression"]`: Protein expression data.

- `.mod["accessibility"]`: Accessibility expression data.

- `.obsm["coordinates"]`: Spatial coordinates for the cells if `generate_coordinates` is `True`.

Examples

    >>> import scvi
    >>> adata = scvi.data.synthetic_iid()
