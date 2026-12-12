# scanpy.tl.CellCycleResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.html

class scanpy.tl.CellCycleResult\[*V = [Series](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)")*\](*s_score*, *g2m_score*, *phase*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_score_genes.py#L339-L347)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`score_genes_cell_cycle()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.score_genes_cell_cycle.html#scanpy.tl.score_genes_cell_cycle "scanpy.tl.score_genes_cell_cycle").

Attributes

|                                                                                                                                                                                      |                                                          |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| [`g2m_score`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.g2m_score.html#scanpy.tl.CellCycleResult.g2m_score "scanpy.tl.CellCycleResult.g2m_score") | The score for G2M phase for each cell.                   |
| [`phase`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.phase.html#scanpy.tl.CellCycleResult.phase "scanpy.tl.CellCycleResult.phase")                 | The cell cycle phase (`S`, `G2M` or `G1`) for each cell. |
| [`s_score`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.CellCycleResult.s_score.html#scanpy.tl.CellCycleResult.s_score "scanpy.tl.CellCycleResult.s_score")         | The score for S phase for each cell.                     |
