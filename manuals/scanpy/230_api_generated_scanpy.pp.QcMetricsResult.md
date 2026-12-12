# scanpy.pp.QcMetricsResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.html

class scanpy.pp.QcMetricsResult(*obs*, *var*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_qc.py#L208-L214)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`calculate_qc_metrics()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.calculate_qc_metrics.html#scanpy.pp.calculate_qc_metrics "scanpy.pp.calculate_qc_metrics").

Attributes

|                                                                                                                                                              |                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`obs`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.obs.html#scanpy.pp.QcMetricsResult.obs "scanpy.pp.QcMetricsResult.obs") | Per-observation metrics, see [`calculate_qc_metrics()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.calculate_qc_metrics.html#scanpy.pp.calculate_qc_metrics "scanpy.pp.calculate_qc_metrics"). |
| [`var`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.QcMetricsResult.var.html#scanpy.pp.QcMetricsResult.var "scanpy.pp.QcMetricsResult.var") | Per-variable metrics, see [`calculate_qc_metrics()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.calculate_qc_metrics.html#scanpy.pp.calculate_qc_metrics "scanpy.pp.calculate_qc_metrics").    |
