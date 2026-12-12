# Run a custom distance function on an input data matrix — CustomDistance

> Source: https://satijalab.org/seurat/reference/CustomDistance.html

# Run a custom distance function on an input data matrix

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `CustomDistance.Rd`

Run a custom distance function on an input data matrix

## Usage

```r
CustomDistance(my.mat, my.function, ...)
```

## Arguments

my.mat
A matrix to calculate distance on

my.function
A function to calculate distance

...
Extra parameters to my.function

## Value

A distance matrix

## Author

Jean Fan

## Examples

```r
data("pbmc_small")
# Define custom distance matrix
manhattan.distance <- function(x, y) return(sum(abs(x-y)))

input.data <- GetAssayData(pbmc_small, assay.type = "RNA", layer = "scale.data")
cell.manhattan.dist <- CustomDistance(input.data, manhattan.distance)
```
