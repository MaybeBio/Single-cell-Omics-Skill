# The VisiumV2 class — VisiumV2-class

> Source: https://satijalab.org/seurat/reference/VisiumV2-class.html

# The VisiumV2 class

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `VisiumV2-class.Rd`

The VisiumV2 class represents spatial information from the 10X Genomics Visium HD platform - it can also accomodate data from the standard Visium platform

## Slots

`image`
A three-dimensional array with PNG image data, see [readPNG](https://rdrr.io/pkg/png/man/readPNG.html) for more details

`scale.factors`
An object of class [`scalefactors`](/seurat/reference/scalefactors); see [`scalefactors`](/seurat/reference/scalefactors) for more information
