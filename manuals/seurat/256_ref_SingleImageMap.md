# A single heatmap from base R using image — SingleImageMap

> Source: https://satijalab.org/seurat/reference/SingleImageMap.html

# A single heatmap from base R using [image](https://rdrr.io/r/graphics/image.html)

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `SingleImageMap.Rd`

A single heatmap from base R using [image](https://rdrr.io/r/graphics/image.html)

## Usage

```r
SingleImageMap(data, order = NULL, title = NULL)
```

## Arguments

data
matrix of data to plot

order
optional vector of cell names to specify order in plot

title
Title for plot

## Value

No return, generates a base-R heatmap using [image](https://rdrr.io/r/graphics/image.html)
