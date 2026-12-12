# scanpy.Neighbors.compute_transitions

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.compute_transitions.html

Neighbors.compute_transitions(*\**, *density_normalize=True*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/__init__.py#L767-L804)  
Compute transition matrix.

Parameters:  
**density_normalize** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
The density rescaling of Coifman and Lafon (2006): Then only the geometry of the data matters, not the sampled density.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Makes attributes `.transitions_sym` and `.transitions` available.
