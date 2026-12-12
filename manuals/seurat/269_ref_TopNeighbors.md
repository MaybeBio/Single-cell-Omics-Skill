# Get nearest neighbors for given cell — TopNeighbors

> Source: https://satijalab.org/seurat/reference/TopNeighbors.html

# Get nearest neighbors for given cell

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `TopNeighbors.Rd`

Return a vector of cell names of the nearest n cells.

## Usage

```r
TopNeighbors(object, cell, n = 5)
```

## Arguments

object
[Neighbor](https://satijalab.github.io/seurat-object/reference/Neighbor-class.html) object

cell
Cell of interest

n
Number of neighbors to return

## Value

Returns a vector of cell names
