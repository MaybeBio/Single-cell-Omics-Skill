# Get Spot Radius — Radius.SlideSeq

> Source: https://satijalab.org/seurat/reference/Radius.html

# Get Spot Radius

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `Radius.Rd`

Get Spot Radius

## Usage

```r
# S3 method for class 'SlideSeq'
Radius(object, ...)

# S3 method for class 'STARmap'
Radius(object, ...)

# S3 method for class 'VisiumV1'
Radius(object, scale = "lowres", ...)

# S3 method for class 'VisiumV2'
Radius(object, scale = "lowres", ...)
```

## Arguments

object
An image object

...
Arguments passed to other methods

scale
A factor to scale the radius by; one of: "hires", "lowres", or `NULL` for the unscaled value.

## See also

[SeuratObject::Radius](https://satijalab.github.io/seurat-object/reference/Radius.html)
