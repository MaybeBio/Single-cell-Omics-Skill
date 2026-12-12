# Calculate the standard deviation of logged values — ExpSD

> Source: https://satijalab.org/seurat/reference/ExpSD.html

# Calculate the standard deviation of logged values

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `ExpSD.Rd`

Calculate SD of logged values in non-log space (return answer in log-space)

## Usage

```r
ExpSD(x)
```

## Arguments

x
A vector of values

## Value

Returns the standard deviation in log-space

## Examples

```r
ExpSD(x = c(1, 2, 3))
```
