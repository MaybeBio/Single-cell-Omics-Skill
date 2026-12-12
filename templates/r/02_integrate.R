#!/usr/bin/env Rscript
# Stage 7 (R): batch integration with Seurat v6 IntegrateLayers.
# Usage: Rscript 02_integrate.R <in.rds> <batch_col> <out.rds> [method]
suppressPackageStartupMessages(library(Seurat))

args <- commandArgs(trailingOnly = TRUE)
infile <- args[1]
batch <- args[2]
out <- args[3]
method_name <- ifelse(length(args) >= 4, args[4], "harmony")

obj <- readRDS(infile)
obj[["RNA"]] <- split(obj[["RNA"]], f = obj[[batch]][, 1])

obj <- NormalizeData(obj) |>
  FindVariableFeatures() |>
  ScaleData() |>
  RunPCA(npcs = 50)

method <- switch(tolower(method_name),
  harmony = HarmonyIntegration,
  cca = CCAIntegration,
  rpca = RPCAIntegration,
  stop("unknown method: ", method_name)
)
new_red <- paste0("integrated.", method_name)

obj <- IntegrateLayers(object = obj, method = method,
                       orig.reduction = "pca", new.reduction = new_red,
                       verbose = FALSE)
obj[["RNA"]] <- JoinLayers(obj[["RNA"]])

obj <- FindNeighbors(obj, reduction = new_red, dims = 1:30)
obj <- FindClusters(obj, resolution = 0.5, algorithm = 4)
obj <- RunUMAP(obj, reduction = new_red, dims = 1:30)
DimPlot(obj, group.by = batch)
ggsave(file.path(dirname(out), "umap_batch.png"), width = 6, height = 5)

saveRDS(obj, out)
cat("written:", out, " reduction:", new_red, "\n")
