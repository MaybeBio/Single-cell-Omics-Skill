# Prepare Coordinates for Spatial Plots — fortify-Spatial

> Source: https://satijalab.org/seurat/reference/fortify-Spatial.html

# Prepare Coordinates for Spatial Plots

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `fortify-Spatial.Rd`

Prepare Coordinates for Spatial Plots

## Usage

```r
# S3 method for class 'Centroids'
fortify(model, data, ...)

# S3 method for class 'Molecules'
fortify(model, data, nmols = NULL, seed = NA_integer_, ...)

# S3 method for class 'Segmentation'
fortify(model, data, ...)
```

## Arguments

model
A [Segmentation](https://satijalab.github.io/seurat-object/reference/Segmentation-class.html), [Centroids](https://satijalab.github.io/seurat-object/reference/Centroids-class.html), or [Molecules](https://satijalab.github.io/seurat-object/reference/Molecules-class.html) object

data
Extra data to be used for annotating the cell segmentations; the easiest way to pass data is a one-column [data frame](https://rdrr.io/r/base/data.frame.html) with the values to color by and the cell names are rownames

...
Arguments passed to other methods
