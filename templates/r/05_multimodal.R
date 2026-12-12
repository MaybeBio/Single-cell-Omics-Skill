#!/usr/bin/env Rscript
# Stage 13 (R): CITE-seq RNA+ADT -> CLR -> WNN -> joint UMAP.
# Usage: Rscript 05_multimodal.R <rna_dir> <adt_dir_or_h5> <out.rds>
suppressPackageStartupMessages(library(Seurat))

args <- commandArgs(trailingOnly = TRUE)
rna_dir <- args[1]
adt_src <- args[2]
out <- args[3]

rna <- Read10X(rna_dir)
adt <- if (dir.exists(adt_src)) Read10X(adt_src) else Read10X_h5(adt_src)

obj <- CreateSeuratObject(counts = rna)
obj[["ADT"]] <- CreateAssayObject(counts = adt)
obj <- obj[, colnames(obj) %in% colnames(adt)]

obj <- NormalizeData(obj, assay = "RNA")
obj <- NormalizeData(obj, assay = "ADT", normalization.method = "CLR", margin = 2)
VariableFeatures(obj[["ADT"]]) <- rownames(obj[["ADT"]])

obj <- ScaleData(obj, assay = "RNA") |> RunPCA(assay = "RNA", reduction.name = "pca")
obj <- ScaleData(obj, assay = "ADT") |> RunPCA(assay = "ADT", reduction.name = "apca")
obj <- FindMultiModalNeighbors(obj,
         reduction.list = list("pca", "apca"), dims.list = list(1:30, 1:18))
obj <- RunUMAP(obj, nn.name = "weighted.nn", reduction.name = "wnn.umap")
obj <- FindClusters(obj, graph.name = "wsnn", algorithm = 4, resolution = 0.5)

DimPlot(obj, reduction = "wnn.umap", label = TRUE)
ggsave(file.path(dirname(out), "wnn_umap.png"), width = 6, height = 5)

saveRDS(obj, out)
cat("written:", out, "\n")
