# Calculate the percentage of a vector above some threshold — PercentAbove

> Source: https://satijalab.org/seurat/reference/PercentAbove.html

# Calculate the percentage of a vector above some threshold

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `PercentAbove.Rd`

Calculate the percentage of a vector above some threshold

## Usage

```r
PercentAbove(x, threshold)
```

## Arguments

x
Vector of values

threshold
Threshold to use when calculating percentage

## Value

Returns the percentage of `x` values above the given threshold

## Examples

```r
set.seed(42)
PercentAbove(sample(1:100, 10), 75)
```
