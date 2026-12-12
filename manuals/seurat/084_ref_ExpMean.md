# Calculate the mean of logged values — ExpMean

> Source: https://satijalab.org/seurat/reference/ExpMean.html

# Calculate the mean of logged values

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `ExpMean.Rd`

Calculate mean of logged values in non-log space (return answer in log-space)

## Usage

```r
ExpMean(x, ...)
```

## Arguments

x
A vector of values

...
Other arguments (not used)

## Value

Returns the mean in log-space

## Examples

```r
ExpMean(x = c(1, 2, 3))
```
