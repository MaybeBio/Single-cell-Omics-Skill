# Add segmentation polygons to an Atera field of view, for only the cells currently present in it — LoadAteraSegmentations

> Source: https://satijalab.org/seurat/reference/LoadAteraSegmentations.html

# Add segmentation polygons to an Atera field of view, for only the cells currently present in it

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `LoadAteraSegmentations.Rd`

`LoadAtera(..., segmentations = "cell")` builds a `Polygons` object (via [sp::SpatialPolygons()](https://edzer.github.io/sp/reference/SpatialPolygons.html)) for every cell up front, which doesn't scale to bundles with many hundreds of thousands of cells – that machinery gets impractically slow, and can overflow R's protection stack, well before reaching cell counts typical of a whole-tissue Atera run. This function instead builds segmentation polygons only for the cells already present in `object[[fov]]`, so a bundle too large to load segmentations for up front (`LoadAtera(..., segmentations = NULL)`) can still get polygons for a [Crop](https://satijalab.github.io/seurat-object/reference/Crop.html)ped region-of-interest FOV, which typically has orders of magnitude fewer cells.

## Usage

```r
LoadAteraSegmentations(object, data.dir, fov, segmentations = "cell")
```

## Arguments

object
A Seurat object created by [`LoadAtera`](/seurat/reference/readatera)

data.dir
The same `data.dir` passed to the original [`LoadAtera`](/seurat/reference/readatera) call (the Atera output bundle directory)

fov
Name of the FOV (typically already cropped via [Crop](https://satijalab.github.io/seurat-object/reference/Crop.html)) to add segmentation polygons to

segmentations
One of `"cell"` or `"nucleus"`

## Value

`object`, with a `"segmentations"` boundary added to `object[[fov]]`, built only for the cells currently in that FOV
