# scvi.criticism.create_criticism_report

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.create_criticism_report.html

# scvi.criticism.create_criticism_report

scvi.criticism.create_criticism_report(*model*, *adata=None*, *skip_metrics=()*, *n_samples=5*, *label_key=None*, *save_folder=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_create_criticism_report.py#L41-L95)
Helper function to compute and store criticism metrics for a model.

Parameters:
**model** [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Model to compute metrics on.

**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnOrMuData to compute metrics on.

**skip_metrics** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") (default: `()`)
List of metrics to skip. Can be one of \[“cv_cell”, “cv_gene”, “diff_exp”\].

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)
Number of samples to use for posterior predictive check.

**label_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Key in adata.obs to use as cell type labels. If None, will use the original label key from the model.

**save_folder** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Path to folder for storing the metrics. Preferred to store in save_path folder of model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
