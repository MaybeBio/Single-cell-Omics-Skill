# Apply a ceiling and floor to all values in a matrix — MinMax

> Source: https://satijalab.org/seurat/reference/MinMax.html

# Apply a ceiling and floor to all values in a matrix

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `MinMax.Rd`

Apply a ceiling and floor to all values in a matrix

## Usage

```r
MinMax(data, min, max)
```

## Arguments

data
Matrix or data frame

min
all values below this min value will be replaced with min

max
all values above this max value will be replaced with max

## Value

Returns matrix after performing these floor and ceil operations

## Examples

```r
mat <- matrix(data = rbinom(n = 25, size = 20, prob = 0.2 ), nrow = 5)
mat
MinMax(data = mat, min = 4, max = 5)
```
