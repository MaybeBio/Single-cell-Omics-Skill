# Get image scale factors — ScaleFactors

> Source: https://satijalab.org/seurat/reference/ScaleFactors.html

# Get image scale factors

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `ScaleFactors.Rd`

Get image scale factors

## Usage

```r
ScaleFactors(object, ...)

scalefactors(spot = 1, fiducial = 1, hires = 1, lowres = 1)

# S3 method for class 'SlideSeq'
ScaleFactors(object, ...)

# S3 method for class 'STARmap'
ScaleFactors(object, ...)

# S3 method for class 'VisiumV1'
ScaleFactors(object, ...)

# S3 method for class 'VisiumV2'
ScaleFactors(object, ...)
```

## Arguments

object
An object to get scale factors from

...
Arguments passed to other methods

spot
Spot full resolution scale factor

fiducial
Fiducial full resolution scale factor

hires
High resolutoin scale factor

lowres
Low resolution scale factor

## Value

An object of class `scalefactors`

## Note

`scalefactors` objects can be created with `scalefactors()`
