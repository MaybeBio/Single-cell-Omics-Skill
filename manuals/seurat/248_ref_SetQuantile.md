# Find the Quantile of Data — SetQuantile

> Source: https://satijalab.org/seurat/reference/SetQuantile.html

# Find the Quantile of Data

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `SetQuantile.Rd`

Converts a quantile in character form to a number regarding some data. String form for a quantile is represented as a number prefixed with “q”; for example, 10th quantile is “q10” while 2nd quantile is “q2”. Will only take a quantile of non-zero data values

## Usage

```r
SetQuantile(cutoff, data)
```

## Arguments

cutoff
The cutoff to turn into a quantile

data
The data to turn find the quantile of

## Value

The numerical representation of the quantile

## Examples

```r
set.seed(42)
SetQuantile('q10', sample(1:100, 10))
```
