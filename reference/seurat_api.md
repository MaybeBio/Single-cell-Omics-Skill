# Seurat v6 API Quick Reference

Conventions: analyses return modified objects (`obj <- Fn(obj)`); **layers** replace slots (`counts`, `data`, `scale.data`); `Idents()` defines the grouping used by DE/plots; `DefaultAssay()` controls context.

## Object & IO

| Function | Purpose | Key args |
|---|---|---|
| `Read10X` / `Read10X_h5` | 10x input | `data.dir=`, `gene.column=2` |
| `CreateSeuratObject` | build object | `counts=`, `min.cells=3`, `min.features=200` |
| `CreateAssayObject` | add ADT/other assay | `counts=` |
| `merge` | combine samples | `x=`, `y=list(...)`, `add.cell.ids=` |
| `SplitObject` / `split(obj[["RNA"]], f=)` | per-sample layers | for integration |
| `JoinLayers` | rejoin layers | after integration |
| `saveRDS` / `readRDS` | persistence | |

## Accessors

`Cells`, `Features`, `Layers`, `Assays`, `DefaultAssay`, `VariableFeatures`, `Idents`, `Embeddings`, `Loadings`, `LayerData`, `FetchData`, `subset`, `PercentageFeatureSet`, `RenameIdents`.

## Standard workflow

```r
obj <- NormalizeData(obj)
obj <- FindVariableFeatures(obj)
obj <- ScaleData(obj)
obj <- RunPCA(obj)
obj <- FindNeighbors(obj, dims = 1:30)
obj <- FindClusters(obj, resolution = 0.5, algorithm = 4)  # 4 = Leiden
obj <- RunUMAP(obj, dims = 1:30)
```

| Function | Output | Key args |
|---|---|---|
| `NormalizeData` | `data` layer | `normalization.method="LogNormalize"`, `scale.factor=1e4` |
| `SCTransform` | `SCT` assay | `vst.flavor="v2"`, `vars.to.regress=` |
| `FindVariableFeatures` | `var.features` | `selection.method="vst"`, `nfeatures=2000` |
| `ScaleData` | `scale.data` | `features=`, `vars.to.regress=` |
| `RunPCA` | `pca` | `npcs=50` |
| `FindNeighbors` | `nn`/`snn` | `dims=1:30`, `reduction=` |
| `FindClusters` | `seurat_clusters` | `resolution=`, `algorithm=4`, `random.seed=` |
| `RunUMAP` | `umap` | `dims=`, `reduction=`, `nn.name=` |

## Integration (v5/v6)

| Function | Purpose |
|---|---|
| `IntegrateLayers(method=, orig.reduction="pca", new.reduction=)` | anchor/latent integration |
| `CCAIntegration`, `RPCAIntegration`, `HarmonyIntegration`, `JointPCAIntegration`, `scVIIntegration`, `FastMNNIntegration` | methods |
| `FindMultiModalNeighbors` | WNN graph |
| `MapQuery` / `RunAzimuth` | reference mapping |

## DE

| Function | Purpose | Key args |
|---|---|---|
| `FindMarkers` | one-vs-one/rest | `ident.1=`, `ident.2=`, `test.use=("wilcox","DESeq2")`, `logfc.threshold=0.1`, `min.pct=0.01` |
| `FindAllMarkers` | all clusters | `only.pos=TRUE`, `min.pct=0.25`, `logfc.threshold=0.25` |
| `AggregateExpression` | pseudobulk | `group.by=c("cond","sample","type")`, `return.seurat=TRUE` |

## Trajectory / RNA velocity

`RunPCA` → `RunUMAP` → `monocle3::as.cell_data_set`, `learn_graph`, `order_cells`; `SeuratWrappers::RunVelocity` for scVelo.

## Spatial & multimodal

`Read10X_Image`, `CreateSeuratObject(assay="Spatial")`, `SpatialFeaturePlot`, `SpatialDimPlot`; `CreateAssayObject`, `NormalizeData(method="CLR")`, `FindMultiModalNeighbors`, `RunUMAP(nn.name="weighted.nn")`.

## Large data

`setThreads(n)`, `BPCells::open_matrix_dir`, `SketchData(ncells=, method="LeverageScore")`, `ProjectData`.

## Plotting

`DimPlot`, `FeaturePlot`, `VlnPlot`, `RidgePlot`, `DotPlot`, `DoHeatmap`, `DimHeatmap`, `FeatureScatter`, `VariableFeaturePlot`, `ElbowPlot` + themes (`NoAxes`, `NoLegend`, `RotatedAxis`, `DarkTheme`).
