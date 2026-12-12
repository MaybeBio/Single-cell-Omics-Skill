# Convert Neighbor class to an asymmetrical Graph class — NNtoGraph

> Source: https://satijalab.org/seurat/reference/NNtoGraph.html

# Convert Neighbor class to an asymmetrical Graph class

Source: [R/integration.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration.R) `NNtoGraph.Rd`

Convert Neighbor class to an asymmetrical Graph class

## Usage

```r
NNtoGraph(nn.object, col.cells = NULL, weighted = FALSE)
```

## Arguments

nn.object
A neighbor class object

col.cells
Cells names of the neighbors, cell names in nn.object is used by default

weighted
Determine if use distance in the Graph

## Value

Returns a Graph object
