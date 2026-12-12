# scanpy.Preset

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html

class scanpy.Preset(*\*values*)  
Bases: [`StrEnum`](https://docs.python.org/3/library/enum.html#enum.StrEnum "(in Python v3.15)")

Presets for [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset").

See properties below for details.

Members

ScanpyV1 = 'scanpy-v1'  

ScanpyV2Preview = 'scanpy-v2-preview'  

Attributes

|                                                                                                                                                                                                  |                                                                                                                                                                                                                                             |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`calculate_qc_metrics`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.calculate_qc_metrics.html#scanpy.Preset.calculate_qc_metrics "scanpy.Preset.calculate_qc_metrics")     | Whether [`calculate_qc_metrics()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.calculate_qc_metrics.html#scanpy.pp.calculate_qc_metrics "scanpy.pp.calculate_qc_metrics") returns its metrics (`out=True`) or writes them. |
| [`highly_variable_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.highly_variable_genes.html#scanpy.Preset.highly_variable_genes "scanpy.Preset.highly_variable_genes") | Flavor for [`highly_variable_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.highly_variable_genes.html#scanpy.pp.highly_variable_genes "scanpy.pp.highly_variable_genes").                                          |
| [`pca`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.pca.html#scanpy.Preset.pca "scanpy.Preset.pca")                                                                         | Settings for [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca").                                                                                                                |
| [`umap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.umap.html#scanpy.Preset.umap "scanpy.Preset.umap")                                                                     | Settings for [`umap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.umap.html#scanpy.tl.umap "scanpy.tl.umap").                                                                                                            |
| [`tsne`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.tsne.html#scanpy.Preset.tsne "scanpy.Preset.tsne")                                                                     | Settings for [`tsne()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.tsne.html#scanpy.tl.tsne "scanpy.tl.tsne").                                                                                                            |
| [`diffmap`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.diffmap.html#scanpy.Preset.diffmap "scanpy.Preset.diffmap")                                                         | Settings for [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap").                                                                                                |
| [`draw_graph`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.draw_graph.html#scanpy.Preset.draw_graph "scanpy.Preset.draw_graph")                                             | Settings for [`draw_graph()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.draw_graph.html#scanpy.tl.draw_graph "scanpy.tl.draw_graph").                                                                                    |
| [`rank_genes_groups`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.rank_genes_groups.html#scanpy.Preset.rank_genes_groups "scanpy.Preset.rank_genes_groups")                 | Correlation method for [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").                                              |
| [`scale`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.scale.html#scanpy.Preset.scale "scanpy.Preset.scale")                                                                 | Flavor for [`scale()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scale.html#scanpy.pp.scale "scanpy.pp.scale").                                                                                                          |
| [`score_genes`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.score_genes.html#scanpy.Preset.score_genes "scanpy.Preset.score_genes")                                         | Settings for [`score_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes.html#scanpy.tl.score_genes "scanpy.tl.score_genes").                                                                                |
| [`leiden`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.leiden.html#scanpy.Preset.leiden "scanpy.Preset.leiden")                                                             | Settings for [`leiden()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.leiden.html#scanpy.tl.leiden "scanpy.tl.leiden").                                                                                                    |

Methods

|                                                                                                                                                      |                                                                                                                                                                           |
|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`override`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.override.html#scanpy.Preset.override "scanpy.Preset.override")(preset) | Temporarily override [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"). |
| [`check`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.check.html#scanpy.Preset.check "scanpy.Preset.check")()                   | Check if requirements for preset are met.                                                                                                                                 |
