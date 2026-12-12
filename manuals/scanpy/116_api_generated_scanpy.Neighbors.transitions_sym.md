# scanpy.Neighbors.transitions_sym

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.transitions_sym.html

property Neighbors.transitions_sym  
Symmetrized transition matrix (sparse matrix).

Is conjugate to the transition matrix via:

    self.transitions_sym = self.Z / self.transitions * self.Z

where `self.Z` is the diagonal matrix storing the normalization of the underlying kernel matrix.
