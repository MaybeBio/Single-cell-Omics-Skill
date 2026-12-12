# scanpy.pp.HashsoloResult

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.html

class scanpy.pp.HashsoloResult\[*C = [Series](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)")*, *P = [DataFrame](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")*\](*classification*, *probabilities*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/preprocessing/_hashsolo.py#L240-L246)  
Bases: [`NamedTuple`](https://docs.python.org/3/library/typing.html#typing.NamedTuple "(in Python v3.15)")

Outputs of [`hashsolo()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.hashsolo.html#scanpy.pp.hashsolo "scanpy.pp.hashsolo").

Attributes

|                                                                                                                                                                                                       |                                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| [`classification`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.classification.html#scanpy.pp.HashsoloResult.classification "scanpy.pp.HashsoloResult.classification") | Classification of each cell as the name of one of the `hashes`, `"Negative"`, or `"Doublet"`. |
| [`probabilities`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.HashsoloResult.probabilities.html#scanpy.pp.HashsoloResult.probabilities "scanpy.pp.HashsoloResult.probabilities")     | Probability of the `negative`, `singlet`, and `doublet` hypothesis.                           |
