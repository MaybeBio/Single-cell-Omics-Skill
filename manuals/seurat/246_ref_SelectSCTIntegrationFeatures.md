# Select SCT integration features — SelectSCTIntegrationFeatures

> Source: https://satijalab.org/seurat/reference/SelectSCTIntegrationFeatures.html

# Select SCT integration features

Source: [R/integration.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration.R) `SelectSCTIntegrationFeatures.Rd`

Select SCT integration features

## Usage

```r
SelectSCTIntegrationFeatures(
  object,
  nfeatures = 3000,
  assay = NULL,
  verbose = TRUE,
  ...
)
```

## Arguments

object
Seurat object

nfeatures
Number of features to return for integration

assay
Name of assay to use for integration feature selection

verbose
Print messages

...
Arguments passed on to `method`
