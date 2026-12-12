# The ModalityWeights Class — ModalityWeights-class

> Source: https://satijalab.org/seurat/reference/ModalityWeights-class.html

# The ModalityWeights Class

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `ModalityWeights-class.Rd`

The ModalityWeights class is an intermediate data storage class that stores the modality weight and other related information needed for performing downstream analyses - namely data integration (`FindModalityWeights`) and data transfer ([`FindMultiModalNeighbors`](/seurat/reference/findmultimodalneighbors)).

## Slots

`modality.weight.list`
A list of modality weights value from all modalities

`modality.assay`
Names of assays for the list of dimensional reductions

`params`
A list of parameters used in the FindModalityWeights

`score.matrix`
a list of score matrices representing cross and within-modality prediction score, and kernel value

`command`
Store log of parameters that were used
