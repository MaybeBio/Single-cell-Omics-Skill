# Create one hot matrix for a given label — CreateCategoryMatrix

> Source: https://satijalab.org/seurat/reference/CreateCategoryMatrix.html

# Create one hot matrix for a given label

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `CreateCategoryMatrix.Rd`

Create one hot matrix for a given label

## Usage

```r
CreateCategoryMatrix(
  labels,
  method = c("aggregate", "average"),
  cells.name = NULL
)
```

## Arguments

labels
A vector of labels

method
Method to aggregate cells with the same label. Either 'aggregate' or 'average'

cells.name
A vector of cell names
