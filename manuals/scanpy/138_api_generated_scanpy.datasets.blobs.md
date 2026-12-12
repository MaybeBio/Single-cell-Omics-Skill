# scanpy.datasets.blobs

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.blobs.html

scanpy.datasets.blobs(*\**, *n_variables=11*, *n_centers=5*, *cluster_std=1.0*, *n_observations=640*, *rng=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L70-L119)  
Gaussian Blobs.

Parameters:  
**n_variables** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `11`)  
Dimension of feature space.

**n_centers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)  
Number of cluster centers.

**cluster_std** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
Standard deviation of clusters.

**n_observations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `640`)  
Number of observations. By default, this is the same observation number as in [`scanpy.datasets.krumsiek11()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.krumsiek11.html#scanpy.datasets.krumsiek11 "scanpy.datasets.krumsiek11").

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix containing a observation annotation ‘blobs’ that indicates cluster identity.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.blobs()
    AnnData object with n_obs × n_vars = 640 × 11
        obs: 'blobs'
        layers: None (.X)
