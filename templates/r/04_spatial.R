#!/usr/bin/env Rscript
# Stage 12 (R): Visium load -> SCTransform -> cluster -> spatial plots.
# Usage: Rscript 04_spatial.R <visium_dir> <out.rds>
suppressPackageStartupMessages(library(Seurat))

args <- commandArgs(trailingOnly = TRUE)
dir <- args[1]
out <- args[2]

counts <- Read10X(file.path(dir, "filtered_feature_bc_matrix"))
img <- Read10X_Image(file.path(dir, "spatial"),
                     image.name = "tissue_lowres_image.png")
obj <- CreateSeuratObject(counts, assay = "Spatial")
obj[["slice1"]] <- img
DefaultAssay(obj[["slice1"]]) <- "Spatial"

obj <- SCTransform(obj, assay = "Spatial", verbose = FALSE)
obj <- RunPCA(obj)
obj <- FindNeighbors(obj, dims = 1:30)
obj <- FindClusters(obj, resolution = 0.5, algorithm = 4)
obj <- RunUMAP(obj, dims = 1:30)

SpatialFeaturePlot(obj, features = c("nCount_Spatial", "MS4A1"))
ggsave(file.path(dirname(out), "spatial_feature.png"), width = 10, height = 5)
SpatialDimPlot(obj, label = TRUE)
ggsave(file.path(dirname(out), "spatial_clusters.png"), width = 6, height = 5)

saveRDS(obj, out)
cat("written:", out, "\n")
