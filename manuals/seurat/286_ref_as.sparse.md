# Cast to Sparse — as.sparse.H5Group

> Source: https://satijalab.org/seurat/reference/as.sparse.html

# Cast to Sparse

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R), [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `as.sparse.Rd`

Cast to Sparse

## Usage

```r
# S3 method for class 'H5Group'
as.sparse(x, ...)

# S3 method for class 'Matrix'
as.data.frame(
  x,
  row.names = NULL,
  optional = FALSE,
  ...,
  stringsAsFactors = getOption(x = "stringsAsFactors", default = FALSE)
)
```

## Arguments

x
An object

...
Arguments passed to other methods

row.names
`NULL` or a character vector giving the row names for the data; missing values are not allowed

optional
logical. If `TRUE`, setting row names and converting column names (to syntactic names: see [make.names](https://rdrr.io/r/base/make.names.html)) is optional. Note that all of R's base package [as.data.frame()](https://rdrr.io/r/base/as.data.frame.html) methods use `optional` only for column names treatment, basically with the meaning of [data.frame](https://rdrr.io/r/base/data.frame.html)`(*, check.names = !optional)`. See also the `make.names` argument of the `matrix` method.

stringsAsFactors
logical: should the character vector be converted to a factor?

## Value

`as.data.frame.Matrix`: A data frame representation of the S4 Matrix

## See also

[SeuratObject::as.sparse](https://satijalab.github.io/seurat-object/reference/as.sparse.html)
