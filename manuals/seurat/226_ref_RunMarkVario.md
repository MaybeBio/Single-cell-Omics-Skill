# Run the mark variogram computation on a given position matrix and expression matrix. — RunMarkVario

> Source: https://satijalab.org/seurat/reference/RunMarkVario.html

# Run the mark variogram computation on a given position matrix and expression matrix.

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `RunMarkVario.Rd`

Wraps the functionality of markvario from the spatstat package.

## Usage

```r
RunMarkVario(spatial.location, data, ...)
```

## Arguments

spatial.location
A 2 column matrix giving the spatial locations of each of the data points also in data

data
Matrix containing the data used as "marks" (e.g. gene expression)

...
Arguments passed to markvario
