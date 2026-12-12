# The SlideSeq class — SlideSeq-class

> Source: https://satijalab.org/seurat/reference/SlideSeq-class.html

# The SlideSeq class

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `SlideSeq-class.Rd`

The SlideSeq class represents spatial information from the Slide-seq platform

## Slots

`coordinates`
...

## Slots

`assay`
Name of assay to associate image data with; will give this image priority for visualization when the assay is set as the active/default assay in a `Seurat` object

`key`
A one-length character vector with the object's key; keys must be one or more alphanumeric characters followed by an underscore “`_`” (regex pattern “`^[a-zA-Z][a-zA-Z0-9]*_$`”)

`misc`
A named list of unstructured miscellaneous data
