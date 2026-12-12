# Module 13 — Surface Protein (CITE-seq) & Multimodal Integration

## When to use

Paired RNA + ADT (CITE-seq/REAP), RNA + ATAC (10x Multiome), or trimodal data. Each modality needs its own QC/normalization before joint embedding.

## Decisions

- **ADT normalization**: `dsb` when raw (unfiltered) droplets + isotype controls exist; otherwise `CLR` (margin=2 across features). Never log-normalize ADT like RNA.
- **ADT QC**: filter on `n_genes_by_counts` valley and total counts upper bound; **not** on total counts alone. Remove isotype controls before downstream.
- **ADT doublets**: mutually exclusive marker pairs (CD3+CD19+, CD3+CD14+).
- **Joint embedding**:

  | Data | Python | R |
  |---|---|---|
  | RNA+ADT paired | totalVI | WNN (`FindMultiModalNeighbors`) |
  | RNA+ATAC paired | MultiVI | WNN |
  | RNA+ATAC unpaired | GLUE (needs GRN prior) | — |
  | ≥3 modalities / factor analysis | MOFA+ / Multigrate | MOFA2 |
- Feature name collisions (CD3 in RNA and ADT) **must** be resolved (`var_names_make_unique`, Seurat assay keys `rna_`/`adt_`).
- Benchmark joint embeddings with label conservation + batch mixing, not just visual mixing.

## Python template (muon + totalVI)

```python
import muon as mu, scanpy as sc

mdata = mu.read_10x_h5("citeseq.h5")        # RNA + ADT
mdata.var_names_make_unique()

# per-modality QC/normalization
sc.pp.calculate_qc_metrics(mdata["rna"], inplace=True)
mu.prot.pp.dsb(mdata, mdata_raw, isotype_controls=["IgG1", "IgG2a"])
sc.pp.normalize_total(mdata["rna"]); sc.pp.log1p(mdata["rna"])

# totalVI joint model
import scvi
scvi.model.TOTALVI.setup_anndata(mdata, protein_expression_obsm_key="prot_counts",
                                 batch_key="donor")
model = scvi.model.TOTALVI(mdata)
model.train(max_epochs=300)
mdata.obsm["X_totalVI"] = model.get_latent_representation()
# denoised RNA/protein: model.get_normalized_expression()
```

## R template (Seurat WNN)

```r
obj <- CreateSeuratObject(counts = rna)
obj[["ADT"]] <- CreateAssayObject(counts = adt)

obj <- NormalizeData(obj, assay = "RNA")
obj <- NormalizeData(obj, assay = "ADT", normalization.method = "CLR", margin = 2)
VariableFeatures(obj[["ADT"]]) <- rownames(obj[["ADT"]])

obj <- ScaleData(obj, assay = "RNA") |> RunPCA(assay = "RNA", reduction.name = "pca")
obj <- ScaleData(obj, assay = "ADT") |> RunPCA(assay = "ADT", reduction.name = "apca")

obj <- FindMultiModalNeighbors(obj,
        reduction.list = list("pca", "apca"), dims.list = list(1:30, 1:18))
obj <- RunUMAP(obj, nn.name = "weighted.nn", reduction.name = "wnn.umap")
obj <- FindClusters(obj, graph.name = "wsnn", algorithm = 4, resolution = 0.5)
```

## Data experience / pitfalls

- ADT counts are few and discrete; CLR margin matters (1 = per cell, 2 = per feature — use 2).
- Isotype controls left in the matrix create fake "markers"; remove after normalization.
- WNN modality weights are informative: inspect `obj@neighbors$weighted.nn` to see which modality dominates per cell.
- totalVI requires protein counts in `obsm`; if ADT was already normalized, it is the wrong input.
- RNA+ATAC integration needs matched features/peaks; check overlap before joint modeling.
- Multiome QC thresholds differ per modality (ATAC: TSS enrichment, nucleosome signal, FRiP).

## Acceptance checks

- [ ] ADT normalized with dsb/CLR and isotypes removed.
- [ ] ADT QC applied (detected proteins, upper count bound, marker doublets).
- [ ] Feature-name collisions resolved.
- [ ] Joint embedding compared against RNA-only clusters (labels conserved).
- [ ] Modality weights / latent space inspected for one-modality collapse.

## API quick reference

Python: `mu.read_10x_h5`, `mu.prot.pp.dsb`, `mu.prot.pp.clr`, `scvi.model.TOTALVI`, `scvi.model.MULTIVI`, `scglue`, `mu.pp.neighbors`.
R: `CreateAssayObject`, `NormalizeData(method="CLR")`, `FindMultiModalNeighbors`, `RunUMAP(nn.name="weighted.nn")`, `FindClusters(graph.name="wsnn")`, `MOFA2`.

## Connects to

- m02 QC, m03 normalization, m07 integration, m14 AIRR (AIR + GEX).
