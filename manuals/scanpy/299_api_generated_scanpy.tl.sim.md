# scanpy.tl.sim

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.sim.html

scanpy.tl.sim(*model*, *\**, *params_file=True*, *tmax=None*, *branching=None*, *nrRealizations=None*, *noiseObs=None*, *noiseDyn=None*, *step=None*, *rng=None*, *writedir=None*, *seed=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_sim.py#L45-L114)  
Simulate dynamic gene expression data \[[Wittmann *et al.*, 2009](https://scanpy.scverse.org/en/stable/references.html#id77 "Dominik M Wittmann, Jan Krumsiek, Julio Saez-Rodriguez, Douglas A Lauffenburger, Steffen Klamt, and Fabian J Theis. Transforming boolean models to continuous models: methodology and application to t-cell receptor signaling. BMC Systems Biology, sep 2009. URL: https://doi.org/10.1186/1752-0509-3-98, doi:10.1186/1752-0509-3-98."), [Wolf *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id78 "F. Alexander Wolf, Philipp Angerer, and Fabian J. Theis. Scanpy: large-scale single-cell gene expression data analysis. Genome Biology, 19(1):15, feb 2018. URL: https://doi.org/10.1186/s13059-017-1382-0, doi:10.1186/s13059-017-1382-0.")\].

Deprecated: The function sim is deprecated and will be removed in the future.

Deprecated since version 1.13.0.

Sample from a stochastic differential equation model built from literature-curated boolean gene regulatory networks, as suggested by Wittmann *et al.* \[[2009](https://scanpy.scverse.org/en/stable/references.html#id77 "Dominik M Wittmann, Jan Krumsiek, Julio Saez-Rodriguez, Douglas A Lauffenburger, Steffen Klamt, and Fabian J Theis. Transforming boolean models to continuous models: methodology and application to t-cell receptor signaling. BMC Systems Biology, sep 2009. URL: https://doi.org/10.1186/1752-0509-3-98, doi:10.1186/1752-0509-3-98.")\]. The Scanpy implementation can be found in Wolf *et al.* \[[2018](https://scanpy.scverse.org/en/stable/references.html#id78 "F. Alexander Wolf, Philipp Angerer, and Fabian J. Theis. Scanpy: large-scale single-cell gene expression data analysis. Genome Biology, 19(1):15, feb 2018. URL: https://doi.org/10.1186/s13059-017-1382-0, doi:10.1186/s13059-017-1382-0.")\].

Parameters:  
**model** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'krumsiek11'`, `'toggleswitch'`\]  
Model file in ‘sim_models’ directory.

**params_file** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Read default params from file.

**tmax** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of time steps per realization of time series.

**branching** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Only write realizations that contain new branches.

**nrRealizations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of realizations.

**noiseObs** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Observatory/Measurement noise.

**noiseDyn** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Dynamic noise.

**step** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Interval for saving state of system.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

**writedir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Path to directory for writing output files.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

See this [use case](https://github.com/scverse/scanpy_usage/tree/master/170430_krumsiek11)
