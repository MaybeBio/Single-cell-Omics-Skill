# Scale and/or center matrix rowwise — FastRowScale

> Source: https://satijalab.org/seurat/reference/FastRowScale.html

# Scale and/or center matrix rowwise

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `FastRowScale.Rd`

Performs row scaling and/or centering. Equivalent to using t(scale(t(mat))) in R except in the case of NA values.

## Usage

```r
FastRowScale(mat, center = TRUE, scale = TRUE, scale_max = 10)
```

## Arguments

mat
A matrix

center
a logical value indicating whether to center the rows

scale
a logical value indicating whether to scale the rows

scale_max
clip all values greater than scale_max to scale_max. Don't clip if Inf.

## Value

Returns the center/scaled matrix
