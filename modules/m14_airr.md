# Module 14 — Adaptive Immune Receptor Repertoire (TCR/BCR)

## When to use

10x V(D)J, AIRR-seq, or CITE-seq + VDJ. Goal: clonotypes, chain pairing, repertoire overlap, specificity, and AIR + gene expression jointly.

## Decisions

- **Chain QC first**: `scirpy.pp.index_chains` / `ir.tl.chain_qc`; remove `multichain` (doublet-like) and decide on orphan chains.
- **Clonotype definition**: identity (identical CDR3 nucleotide/AA) is strict; distance-based (TCRdist/TCRmatch) captures similar specificity. For BCR, SHM means identity is too strict → Dandelion with `hh_s5f`.
- **Specificity**: database lookup (VDJdb/IEDB), distance clustering, or ML prediction (ERGO-II etc.). Run ≥2 and intersect; check predictor training bias.
- **Repertoire comparison**: Jaccard on clonotype sets, normalization before comparing spectratypes.
- **AIR + GEX**: start with AIR as a covariate into the GEX analysis; joint multimodal models (TESSA/CoNGA/mvTCR) are experimental.
- TCR/BCR **distance clusters share specificity, not ancestry** — do not read them as lineage.

## Python template (scirpy)

```python
import scirpy as ir
import scanpy as sc

# load V(D)J into AnnData (obs keyed by barcode)
adata = ir.read_10x_vdj("vdj/")            # or ir.pp.merge_with_ir(adata, irdata)
adata = adata[adata.obs["chain_pairing"].isin(["single pair","orphan VJ","orphan VDJ"])].copy()

# clonotypes by CDR3 identity
ir.pp.ir_dist(adata, metric="identity", sequence="aa")
ir.tl.define_clonotypes(adata, receptor_arms="all", dual_ir="primary_only")

# distance-based clusters (TCRdist-like)
ir.pp.ir_dist(adata, metric="alignment", sequence="aa", cutoff=120)
ir.tl.define_clonotype_clusters(adata, sequence="aa", metric="alignment",
                                receptor_arms="all", dual_ir="any")

# repertoire comparison
ir.tl.repertoire_overlap(adata, groupby="sample")
ir.pl.repertoire_overlap(adata, groupby="sample")
```

## R template (scRepertoire / Dandelion)

```r
library(scRepertoire); library(SingleCellExperiment)

# combine contigs from multiple samples
contig_list <- lapply(files, read.csv)
combined <- combineTCR(contig_list, samples = c("s1","s2"),
                       ID = c("donor1","donor2"), removeNA = TRUE)

sce <- as.SingleCellExperiment(obj)
sce <- combineExpression(combined, sce, cloneCall = "aa",
                         chain = "both", proportion = TRUE)
obj$clone_id <- sce$clonalProportion   # or use clonalCall

# BCR with SHM awareness: Dandelion
library(dandelion)
# dandelion::create_germlines(...); dandelion::define_clones(model = "hh_s5f")
```

## Data experience / pitfalls

- `multichain` cells are usually doublets; leaving them in inflates "public" clones.
- CDR3 nucleotide vs amino-acid grouping changes clonotype counts; pick one and document it.
- BCR SHM creates many near-identical clones; identity grouping undercounts.
- Repertoire overlap depends on sequencing depth: rarefy or normalize before comparing.
- Specificity predictors are biased toward well-studied epitopes; "no match" ≠ "no specificity".
- AIR data are sparse per cell; per-clone aggregation is often more interpretable.

## Acceptance checks

- [ ] Chain QC applied; multichain/extra chains handled explicitly.
- [ ] Clonotype metric (identity vs distance) stated with cutoff.
- [ ] BCR uses SHM-aware method where relevant.
- [ ] Overlap analysis normalized for depth.
- [ ] Specificity predictions cross-checked and marked as predictions.

## API quick reference

Python: `ir.read_10x_vdj`, `ir.tl.chain_qc`, `ir.pp.ir_dist`, `ir.tl.define_clonotypes`, `ir.tl.define_clonotype_clusters`, `ir.tl.repertoire_overlap`, `ir.pl.clonotype_network`.
R: `combineTCR`, `combineBCR`, `combineExpression`, `clonalNetwork`, `dandelion::define_clones`, `immunarch`.

## Connects to

- m06 annotation, m13 multimodal, m09 gene sets.
