# scanpy.Neighbors

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.html

class scanpy.Neighbors(*adata*, *\**, *n_dcs=None*, *use=None*, *diffmap=None*, *neighbors_key=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/__init__.py#L390-L961)  
Bases:

Data represented as graph of nearest neighbors.

Represent a data matrix as a graph of nearest neighbor relations (edges) among data points (nodes).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data object.

**n_dcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of diffusion components to use.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']`, by default the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default. Distances and parameters are found where [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") put them alongside it, if they exist.

**diffmap** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where [`diffmap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.diffmap.html#scanpy.tl.diffmap "scanpy.tl.diffmap") wrote its results, i.e. the `out` passed to it: `None` for the default place, or an accessor like `A.obsm['k']`.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where to look in `.uns` and `.obsp` for neighbors data.

Attributes

|                                                                                                                                                                                   |                                                     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`connectivities`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.connectivities.html#scanpy.Neighbors.connectivities "scanpy.Neighbors.connectivities")     | Connectivities between data points (sparse matrix). |
| [`distances`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.distances.html#scanpy.Neighbors.distances "scanpy.Neighbors.distances")                         | Distances between data points (sparse matrix).      |
| [`distances_dpt`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.distances_dpt.html#scanpy.Neighbors.distances_dpt "scanpy.Neighbors.distances_dpt")         | DPT distances.                                      |
| [`eigen_basis`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.eigen_basis.html#scanpy.Neighbors.eigen_basis "scanpy.Neighbors.eigen_basis")                 | Eigen basis of transition matrix.                   |
| [`eigen_values`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.eigen_values.html#scanpy.Neighbors.eigen_values "scanpy.Neighbors.eigen_values")             | Eigen values of transition matrix.                  |
| [`rp_forest`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.rp_forest.html#scanpy.Neighbors.rp_forest "scanpy.Neighbors.rp_forest")                         | PyNNDescent index.                                  |
| [`transitions`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.transitions.html#scanpy.Neighbors.transitions "scanpy.Neighbors.transitions")                 | Transition matrix (sparse matrix).                  |
| [`transitions_sym`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.transitions_sym.html#scanpy.Neighbors.transitions_sym "scanpy.Neighbors.transitions_sym") | Symmetrized transition matrix (sparse matrix).      |

Methods

|                                                                                                                                                                                                                              |                                                    |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| [`compute_eigen`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.compute_eigen.html#scanpy.Neighbors.compute_eigen "scanpy.Neighbors.compute_eigen")(\*\[, n_comps, sort, sym\])                        | Compute eigen decomposition of transition matrix.  |
| [`compute_neighbors`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.compute_neighbors.html#scanpy.Neighbors.compute_neighbors "scanpy.Neighbors.compute_neighbors")(\[n_neighbors, n_pcs, use, ...\])  | Compute distances and connectivities of neighbors. |
| [`compute_transitions`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.compute_transitions.html#scanpy.Neighbors.compute_transitions "scanpy.Neighbors.compute_transitions")(\*\[, density_normalize\]) | Compute transition matrix.                         |
| [`to_igraph`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.to_igraph.html#scanpy.Neighbors.to_igraph "scanpy.Neighbors.to_igraph")()                                                                  | Generate igraph from connectiviies.                |
