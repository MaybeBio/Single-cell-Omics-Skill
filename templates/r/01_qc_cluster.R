#!/usr/bin/env Rscript
# Stage 1-2 (R): 10x -> QC -> normalize -> HVG -> PCA -> cluster -> markers
# Usage: Rscript 01_qc_cluster.R <10x_dir> <out.rds>
suppressPackageStartupMessages({
  library(Seurat); library(dplyr); library(scDblFinder); library(SingleCellExperiment)
})

args <- commandArgs(trailingOnly = TRUE)
indir <- ifelse(length(args) >= 1, args[1], "filtered_feature_bc_matrix")
out <- ifelse(length(args) >= 2, args[2], "work/obj.rds")

setThreads(4)

counts <- Read10X(data.dir = indir)
obj <- CreateSeuratObject(counts, project = "sc", min.cells = 3, min.features = 200)
obj[["percent.mt"]] <- PercentageFeatureSet(obj, pattern = "^MT-")

# per-sample MAD QC (single sample here; loop per sample before merge in multi-sample)
qc <- obj$nFeature_RNA
med <- median(qc); mdev <- mad(qc)
keep <- qc > med - 5 * mdev & qc < med + 5 * mdev & obj$percent.mt < 8
obj <- subset(obj, cells = colnames(obj)[keep])

# doublets
sce <- scDblFinder(as.SingleCellExperiment(obj))
obj$scDblFinder.class <- sce$scDblFinder.class
obj <- subset(obj, subset = scDblFinder.class == "singlet")

# standard workflow
obj <- NormalizeData(obj, normalization.method = "LogNormalize", scale.factor = 1e4)
obj <- FindVariableFeatures(obj, selection.method = "vst", nfeatures = 2000)
obj <- ScaleData(obj, features = VariableFeatures(obj), vars.to.regress = "percent.mt")
obj <- RunPCA(obj, npcs = 50)
obj <- FindNeighbors(obj, dims = 1:30)
for (res in c(0.1, 0.4, 0.6, 1.0)) {
  obj <- FindClusters(obj, resolution = res, algorithm = 4, random.seed = 0)
}
obj <- RunUMAP(obj, dims = 1:30)

markers <- FindAllMarkers(obj, only.pos = TRUE, min.pct = 0.25, logfc.threshold = 0.25)
top5 <- markers %>% group_by(cluster) %>% slice_max(avg_log2FC, n = 5)
write.csv(markers, "work/markers.csv", row.names = FALSE)
write.csv(top5, "work/top5_markers.csv", row.names = FALSE)

dir.create(dirname(out), recursive = TRUE, showWarnings = FALSE)
saveRDS(obj, out)
cat("written:", out, " clusters:", length(levels(obj)), "\n")
