# The VisiumV1 class — VisiumV1-class

> Source: https://satijalab.org/seurat/reference/VisiumV1-class.html

# The VisiumV1 class

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `VisiumV1-class.Rd`

The VisiumV1 class represents spatial information from the 10X Genomics Visium platform

## Slots

`image`
A three-dimensional array with PNG image data, see [readPNG](https://rdrr.io/pkg/png/man/readPNG.html) for more details

`scale.factors`
An object of class [`scalefactors`](/seurat/reference/scalefactors); see [`scalefactors`](/seurat/reference/scalefactors) for more information

`coordinates`
A data frame with tissue coordinate information

`spot.radius`
Single numeric value giving the radius of the spots
