# Load Slide-seq spatial data — ReadSlideSeq

> Source: https://satijalab.org/seurat/reference/ReadSlideSeq.html

# Load Slide-seq spatial data

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `ReadSlideSeq.Rd`

Load Slide-seq spatial data

## Usage

```r
ReadSlideSeq(coord.file, assay = "Spatial")
```

## Arguments

coord.file
Path to csv file containing bead coordinate positions

assay
Name of assay to associate image to

## Value

A [`SlideSeq`](/seurat/reference/slideseq-class) object

## See also

[`SlideSeq`](/seurat/reference/slideseq-class)
