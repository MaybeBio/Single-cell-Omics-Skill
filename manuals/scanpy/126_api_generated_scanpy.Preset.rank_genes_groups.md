# scanpy.Preset.rank_genes_groups

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.rank_genes_groups.html

property Preset.rank_genes_groups  
Correlation method for [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

V2 `method` preset is for `illico` implementation of `wilcoxon` test.

[`ScanpyV1`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV1 "scanpy.Preset.ScanpyV1")  
Defaults: `method='t-test'`, `mean_in_log_space=True`, `tie_correct=False`

[`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")  
Defaults: `method='wilcoxon'`, `mean_in_log_space=False`, `tie_correct=True`
