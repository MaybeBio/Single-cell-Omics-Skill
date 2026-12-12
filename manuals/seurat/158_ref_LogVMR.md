# Calculate the variance to mean ratio of logged values — LogVMR

> Source: https://satijalab.org/seurat/reference/LogVMR.html

# Calculate the variance to mean ratio of logged values

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `LogVMR.Rd`

Calculate the variance to mean ratio (VMR) in non-logspace (return answer in log-space)

## Usage

```r
LogVMR(x, ...)
```

## Arguments

x
A vector of values

...
Other arguments (not used)

## Value

Returns the VMR in log-space

## Examples

```r
LogVMR(x = c(1, 2, 3))
```
