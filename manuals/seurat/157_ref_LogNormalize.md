# Normalize Raw Data — LogNormalize

> Source: https://satijalab.org/seurat/reference/LogNormalize.html

# Normalize Raw Data

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R), [R/preprocessing5.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing5.R) `LogNormalize.Rd`

Normalize Raw Data

## Usage

```r
LogNormalize(data, scale.factor = 10000, margin = 2L, verbose = TRUE, ...)

# S3 method for class 'data.frame'
LogNormalize(data, scale.factor = 10000, margin = 2L, verbose = TRUE, ...)

# S3 method for class 'V3Matrix'
LogNormalize(data, scale.factor = 10000, margin = 2L, verbose = TRUE, ...)

# Default S3 method
LogNormalize(data, scale.factor = 10000, margin = 2L, verbose = TRUE, ...)
```

## Arguments

data
Matrix with the raw count data

scale.factor
Scale the data; default is `1e4`

margin
Margin to normalize over

verbose
Print progress

...
Arguments passed to other methods

## Value

A matrix with the normalized and log-transformed data

## Examples

```r
mat <- matrix(data = rbinom(n = 25, size = 5, prob = 0.2), nrow = 5)
mat
mat_norm <- LogNormalize(data = mat)
mat_norm
```
