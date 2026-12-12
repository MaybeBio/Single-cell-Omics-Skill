# Get Tissue Coordinates — GetTissueCoordinates.SlideSeq

> Source: https://satijalab.org/seurat/reference/GetTissueCoordinates.html

# Get Tissue Coordinates

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `GetTissueCoordinates.Rd`

Get Tissue Coordinates

## Usage

```r
# S3 method for class 'SlideSeq'
GetTissueCoordinates(object, ...)

# S3 method for class 'STARmap'
GetTissueCoordinates(object, qhulls = FALSE, ...)

# S3 method for class 'VisiumV1'
GetTissueCoordinates(
  object,
  scale = "lowres",
  cols = c("imagecol", "imagerow"),
  ...
)

# S3 method for class 'VisiumV2'
GetTissueCoordinates(object, scale = NULL, ...)
```

## Arguments

object
An object

...
Arguments passed to other methods

qhulls
return qhulls instead of centroids

scale
A factor to scale the coordinates by; choose from: 'tissue', 'fiducial', 'hires', 'lowres', or `NULL` for no scaling

cols
Columns of tissue coordinates data.frame to pull

## See also

[SeuratObject::GetTissueCoordinates](https://satijalab.github.io/seurat-object/reference/GetTissueCoordinates.html)
