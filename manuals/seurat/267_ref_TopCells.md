# Find cells with highest scores for a given dimensional reduction technique — TopCells

> Source: https://satijalab.org/seurat/reference/TopCells.html

# Find cells with highest scores for a given dimensional reduction technique

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `TopCells.Rd`

Return a list of genes with the strongest contribution to a set of components

## Usage

```r
TopCells(object, dim = 1, ncells = 20, balanced = FALSE, ...)
```

## Arguments

object
DimReduc object

dim
Dimension to use

ncells
Number of cells to return

balanced
Return an equal number of cells with both + and - scores.

...
Extra parameters passed to [Embeddings](https://satijalab.github.io/seurat-object/reference/Embeddings.html)

## Value

Returns a vector of cells

## Examples

```r
data("pbmc_small")
pbmc_small
head(TopCells(object = pbmc_small[["pca"]]))
# Can specify which dimension and how many cells to return
TopCells(object = pbmc_small[["pca"]], dim = 2, ncells = 5)
```
