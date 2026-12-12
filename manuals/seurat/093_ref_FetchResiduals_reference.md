# temporal function to get residuals from reference — FetchResiduals_reference

> Source: https://satijalab.org/seurat/reference/FetchResiduals_reference.html

# temporal function to get residuals from reference

Source: [R/preprocessing5.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing5.R) `FetchResiduals_reference.Rd`

temporal function to get residuals from reference

## Usage

```r
FetchResiduals_reference(
  object,
  reference.SCT.model = NULL,
  features = NULL,
  nCount_UMI = NULL,
  verbose = FALSE
)
```

## Arguments

object
A seurat object

reference.SCT.model
a reference SCT model that should be used for calculating the residuals

features
Names of features to compute

nCount_UMI
UMI counts. If not specified, defaults to column sums of object

verbose
Whether to print messages and progress bars
