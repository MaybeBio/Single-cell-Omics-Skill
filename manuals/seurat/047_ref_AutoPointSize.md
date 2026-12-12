# Automagically calculate a point size for ggplot2-based scatter plots — AutoPointSize

> Source: https://satijalab.org/seurat/reference/AutoPointSize.html

# Automagically calculate a point size for ggplot2-based scatter plots

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `AutoPointSize.Rd`

It happens to look good

## Usage

```r
AutoPointSize(data, raster = NULL)
```

## Arguments

data
A data frame being passed to ggplot2

raster
If TRUE, point size is set to 1

## Value

The "optimal" point size for visualizing these data

## Examples

```r
df <- data.frame(x = rnorm(n = 10000), y = runif(n = 10000))
AutoPointSize(data = df)
```
