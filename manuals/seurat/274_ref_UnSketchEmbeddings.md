# Transfer embeddings from sketched cells to the full data — UnSketchEmbeddings

> Source: https://satijalab.org/seurat/reference/UnSketchEmbeddings.html

# Transfer embeddings from sketched cells to the full data

Source: [R/integration.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration.R) `UnSketchEmbeddings.Rd`

Transfer embeddings from sketched cells to the full data

## Usage

```r
UnSketchEmbeddings(
  atom.data,
  atom.cells = NULL,
  orig.data,
  embeddings,
  sketch.matrix = NULL
)
```

## Arguments

atom.data
Atom data

atom.cells
Atom cells

orig.data
Original data

embeddings
Embeddings of atom cells

sketch.matrix
Sketch matrix
