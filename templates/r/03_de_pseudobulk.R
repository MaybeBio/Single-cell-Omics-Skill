#!/usr/bin/env Rscript
# Stage 8 (R): pseudobulk DE with DESeq2.
# Usage: Rscript 03_de_pseudobulk.R <in.rds> <sample_col> <celltype_col> <condition_col> <case> <control> <outdir>
suppressPackageStartupMessages({
  library(Seurat); library(DESeq2); library(dplyr)
})

args <- commandArgs(trailingOnly = TRUE)
obj <- readRDS(args[1])
sample_col <- args[2]; ct_col <- args[3]; cond_col <- args[4]
case <- args[5]; ctrl <- args[6]; outdir <- args[7]
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

# per-cell markers (identity)
markers <- FindAllMarkers(obj, only.pos = TRUE, min.pct = 0.25, logfc.threshold = 0.25)
write.csv(markers, file.path(outdir, "per_cell_markers.csv"), row.names = FALSE)

# pseudobulk: one profile per sample x cell type
pseudo <- AggregateExpression(obj, assays = "RNA", return.seurat = TRUE,
                              group.by = c(cond_col, sample_col, ct_col))
pseudo$sample <- sub("_.*$", "", colnames(pseudo))   # adapt to your naming

for (ct in unique(obj[[ct_col]][, 1])) {
  sel <- grep(paste0("_", ct, "$"), colnames(pseudo), value = TRUE)
  if (length(sel) < 4) next
  sub <- subset(pseudo, cells = sel)
  md <- data.frame(condition = sub[[cond_col]][, 1], row.names = colnames(sub))
  sub[[cond_col]] <- factor(sub[[cond_col]][, 1], levels = c(ctrl, case))
  dds <- DESeqDataSetFromMatrix(counts = LayerData(sub, layer = "counts"),
                                colData = sub[[]], design = ~ condition)
  dds <- DESeq(dds)
  res <- results(dds, contrast = c("condition", case, ctrl))
  write.csv(as.data.frame(res) %>% arrange(padj),
            file.path(outdir, paste0("de_", gsub("[^A-Za-z0-9]", "_", ct), ".csv")))
}
cat("DE results written to", outdir, "\n")
