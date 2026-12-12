# Calculate the variance of logged values — ExpVar

> Source: https://satijalab.org/seurat/reference/ExpVar.html

# Calculate the variance of logged values

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `ExpVar.Rd`

Calculate variance of logged values in non-log space (return answer in log-space)

## Usage

```r
ExpVar(x)
```

## Arguments

x
A vector of values

## Value

Returns the variance in log-space

## Examples

```r
ExpVar(x = c(1, 2, 3))
```
