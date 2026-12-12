# Plot clusters as a tree — PlotClusterTree

> Source: https://satijalab.org/seurat/reference/PlotClusterTree.html

# Plot clusters as a tree

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `PlotClusterTree.Rd`

Plots previously computed tree (from BuildClusterTree)

## Usage

```r
PlotClusterTree(object, direction = "downwards", ...)
```

## Arguments

object
Seurat object

direction
A character string specifying the direction of the tree (default is downwards) Possible options: "rightwards", "leftwards", "upwards", and "downwards".

...
Additional arguments to [ape::plot.phylo](https://rdrr.io/pkg/ape/man/plot.phylo.html)

## Value

Plots dendogram (must be precomputed using BuildClusterTree), returns no value

## Examples

```r
if (FALSE) { # \dontrun{
if (requireNamespace("ape", quietly = TRUE)) {
  data("pbmc_small")
  pbmc_small <- BuildClusterTree(object = pbmc_small)
  PlotClusterTree(object = pbmc_small)
}
} # }
```
