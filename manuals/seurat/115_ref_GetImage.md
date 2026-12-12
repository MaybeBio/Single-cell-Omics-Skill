# Get Image Data — GetImage.SlideSeq

> Source: https://satijalab.org/seurat/reference/GetImage.html

# Get Image Data

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `GetImage.Rd`

Get Image Data

## Usage

```r
# S3 method for class 'SlideSeq'
GetImage(object, mode = c("grob", "raster", "plotly", "raw"), ...)

# S3 method for class 'STARmap'
GetImage(object, mode = c("grob", "raster", "plotly", "raw"), ...)

# S3 method for class 'VisiumV1'
GetImage(object, mode = c("grob", "raster", "plotly", "raw"), ...)

# S3 method for class 'VisiumV2'
GetImage(object, mode = c("grob", "raster", "plotly", "raw"), ...)
```

## Arguments

object
An object

mode
How to return the image; should accept one of “grob”, “raster”, “plotly”, or “raw”

...
Arguments passed to other methods

## See also

[SeuratObject::GetImage](https://satijalab.github.io/seurat-object/reference/GetImage.html)
