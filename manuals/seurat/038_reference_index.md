# Package index

> Source: https://satijalab.org/seurat/reference/index.html

## Object interaction

Functions for interacting with a Seurat object

<!-- -->

[`AnchorSet-class`](/seurat/reference/anchorset-class) [`AnchorSet`](/seurat/reference/anchorset-class)
The AnchorSet Class

[`BridgeReferenceSet-class`](/seurat/reference/bridgereferenceset-class) [`BridgeReferenceSet`](/seurat/reference/bridgereferenceset-class)
The BridgeReferenceSet Class The BridgeReferenceSet is an output from PrepareBridgeReference

[`Cells(`*`<SCTModel>`*`)`](/seurat/reference/cells) [`Cells(`*`<SlideSeq>`*`)`](/seurat/reference/cells) [`Cells(`*`<STARmap>`*`)`](/seurat/reference/cells) [`Cells(`*`<VisiumV1>`*`)`](/seurat/reference/cells)
Get Cell Names

[`CreateSCTAssayObject()`](/seurat/reference/createsctassayobject)
Create a SCT Assay object

[`DietSeurat()`](/seurat/reference/dietseurat)
Slim down a Seurat object

[`FilterSlideSeq()`](/seurat/reference/filterslideseq)
Filter stray beads from Slide-seq puck

[`GetAssay()`](/seurat/reference/getassay)
Get an Assay object from a given Seurat object.

[`GetImage(`*`<SlideSeq>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<STARmap>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<VisiumV1>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<VisiumV2>`*`)`](/seurat/reference/getimage)
Get Image Data

[`GetIntegrationData()`](/seurat/reference/getintegrationdata)
Get integration data

[`GetTissueCoordinates(`*`<SlideSeq>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<STARmap>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<VisiumV1>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<VisiumV2>`*`)`](/seurat/reference/gettissuecoordinates)
Get Tissue Coordinates

[`HVFInfo(`*`<SCTAssay>`*`)`](/seurat/reference/hvfinfo.sctassay)
Get Variable Feature Information

[`IntegrationAnchorSet-class`](/seurat/reference/integrationanchorset-class) [`IntegrationAnchorSet`](/seurat/reference/integrationanchorset-class)
The IntegrationAnchorSet Class

[`IntegrationData-class`](/seurat/reference/integrationdata-class) [`IntegrationData`](/seurat/reference/integrationdata-class)
The IntegrationData Class

[`ModalityWeights-class`](/seurat/reference/modalityweights-class) [`ModalityWeights`](/seurat/reference/modalityweights-class)
The ModalityWeights Class

[`Radius(`*`<SlideSeq>`*`)`](/seurat/reference/radius) [`Radius(`*`<STARmap>`*`)`](/seurat/reference/radius) [`Radius(`*`<VisiumV1>`*`)`](/seurat/reference/radius) [`Radius(`*`<VisiumV2>`*`)`](/seurat/reference/radius)
Get Spot Radius

[`RenameCells(`*`<SCTAssay>`*`)`](/seurat/reference/renamecells) [`RenameCells(`*`<SlideSeq>`*`)`](/seurat/reference/renamecells) [`RenameCells(`*`<STARmap>`*`)`](/seurat/reference/renamecells) [`RenameCells(`*`<VisiumV1>`*`)`](/seurat/reference/renamecells)
Rename Cells in an Object

[`levels(`*`<SCTAssay>`*`)`](/seurat/reference/sctassay-class) [`` `levels<-`( ``*`<SCTAssay>`*`)`](/seurat/reference/sctassay-class)
The SCTModel Class

[`SCTResults()`](/seurat/reference/sctresults) [`` `SCTResults<-`() ``](/seurat/reference/sctresults)
Get SCT results from an Assay

[`STARmap-class`](/seurat/reference/starmap-class) [`STARmap`](/seurat/reference/starmap-class)
The STARmap class

[`ScaleFactors()`](/seurat/reference/scalefactors) [`scalefactors()`](/seurat/reference/scalefactors)
Get image scale factors

[`SetIntegrationData()`](/seurat/reference/setintegrationdata)
Set integration data

[`SplitObject()`](/seurat/reference/splitobject)
Splits object into a list of subsetted objects.

[`TopCells()`](/seurat/reference/topcells)
Find cells with highest scores for a given dimensional reduction technique

[`TopFeatures()`](/seurat/reference/topfeatures)
Find features with highest scores for a given dimensional reduction technique

[`TopNeighbors()`](/seurat/reference/topneighbors)
Get nearest neighbors for given cell

[`TransferAnchorSet-class`](/seurat/reference/transferanchorset-class) [`TransferAnchorSet`](/seurat/reference/transferanchorset-class)
The TransferAnchorSet Class

[`UpdateSCTAssays()`](/seurat/reference/updatesctassays)
Update pre-V4 Assays generated with SCTransform in the Seurat to the new SCTAssay class

[`VisiumV1-class`](/seurat/reference/visiumv1-class) [`VisiumV1`](/seurat/reference/visiumv1-class)
The VisiumV1 class

[`VisiumV2-class`](/seurat/reference/visiumv2-class) [`VisiumV2`](/seurat/reference/visiumv2-class)
The VisiumV2 class

[`as.CellDataSet()`](/seurat/reference/as.celldataset)
Convert objects to CellDataSet objects

[`as.Seurat(`*`<CellDataSet>`*`)`](/seurat/reference/as.seurat) [`as.Seurat(`*`<SingleCellExperiment>`*`)`](/seurat/reference/as.seurat)
Convert objects to `Seurat` objects

[`as.SingleCellExperiment()`](/seurat/reference/as.singlecellexperiment)
Convert objects to SingleCellExperiment objects

[`as.sparse(`*`<H5Group>`*`)`](/seurat/reference/as.sparse) [`as.data.frame(`*`<Matrix>`*`)`](/seurat/reference/as.sparse)
Cast to Sparse

[`merge(`*`<SCTAssay>`*`)`](/seurat/reference/merge.sctassay)
Merge SCTAssay objects

[`subset(`*`<AnchorSet>`*`)`](/seurat/reference/subset.anchorset)
Subset an AnchorSet object

## Preprocessing

Functions for preprocessing single-cell data

<!-- -->

[`CalculateBarcodeInflections()`](/seurat/reference/calculatebarcodeinflections)
Calculate the Barcode Distribution Inflection

[`FetchResiduals()`](/seurat/reference/fetchresiduals)
Get the Pearson residuals from an sctransform-normalized dataset.

[`FindSpatiallyVariableFeatures()`](/seurat/reference/findspatiallyvariablefeatures)
Find spatially variable features

[`FindVariableFeatures()`](/seurat/reference/findvariablefeatures)
Find variable features

[`GetResidual()`](/seurat/reference/getresidual)
Calculate pearson residuals of features not in the scale.data

[`HTODemux()`](/seurat/reference/htodemux)
Demultiplex samples based on data from cell 'hashing'

[`Load10X_Spatial()`](/seurat/reference/load10x_spatial)
Load a 10x Genomics Visium Spatial Experiment into a `Seurat` object

[`LoadAteraCodewords()`](/seurat/reference/loadateracodewords)
Load per-codeword transcript breakdowns for specific genes

[`LoadAteraMolecules()`](/seurat/reference/loadateramolecules)
Fetch additional Atera transcript molecules for genes not yet loaded

[`LoadAteraSegmentations()`](/seurat/reference/loadaterasegmentations)
Add segmentation polygons to an Atera field of view, for only the cells currently present in it

[`LoadCurioSeeker()`](/seurat/reference/loadcurioseeker)
Load Curio Seeker data

[`LoadSTARmap()`](/seurat/reference/loadstarmap)
Load STARmap data

[`LogNormalize()`](/seurat/reference/lognormalize)
Normalize Raw Data

[`MULTIseqDemux()`](/seurat/reference/multiseqdemux)
Demultiplex samples based on classification method from MULTI-seq (McGinnis et al., bioRxiv 2018)

[`NormalizeData()`](/seurat/reference/normalizedata)
Normalize Data

[`Read10X()`](/seurat/reference/read10x)
Load in data from 10X

[`Read10X_Coordinates()`](/seurat/reference/read10x_coordinates)
Load 10X Genomics Visium Tissue Positions

[`Read10X_HD_GeoJson()`](/seurat/reference/read10x_hd_geojson)
Load 10X Genomics GeoJson

[`Read10X_Image()`](/seurat/reference/read10x_image)
Load a 10X Genomics Visium Image

[`Read10X_ScaleFactors()`](/seurat/reference/read10x_scalefactors)
Load 10X Genomics Visium Scale Factors

[`Read10X_Segmentations()`](/seurat/reference/read10x_segmentations)
Load 10X Genomics Visium Cell Segmentations

[`Read10X_h5()`](/seurat/reference/read10x_h5)
Read 10X hdf5 file

[`Read10X_probe_metadata()`](/seurat/reference/read10x_probe_metadata)
Read10x Probe Metadata

[`ReadAkoya()`](/seurat/reference/readakoya) [`LoadAkoya()`](/seurat/reference/readakoya)
Read and Load Akoya CODEX data

[`ReadAtera()`](/seurat/reference/readatera) [`LoadAtera()`](/seurat/reference/readatera)
Load Atera spatial data

[`ReadMtx()`](/seurat/reference/readmtx)
Load in data from remote or local mtx files

[`ReadNanostring()`](/seurat/reference/readnanostring) [`LoadNanostring()`](/seurat/reference/readnanostring)
Read and Load Nanostring SMI data

[`ReadSlideSeq()`](/seurat/reference/readslideseq)
Load Slide-seq spatial data

[`ReadVitessce()`](/seurat/reference/readvitessce) [`LoadHuBMAPCODEX()`](/seurat/reference/readvitessce)
Read Data From Vitessce

[`ReadVizgen()`](/seurat/reference/readvizgen) [`LoadVizgen()`](/seurat/reference/readvizgen)
Read and Load MERFISH Input from Vizgen

[`LoadXenium()`](/seurat/reference/readxenium) [`ReadXenium()`](/seurat/reference/readxenium)
Read and Load 10x Genomics Xenium in-situ data

[`RelativeCounts()`](/seurat/reference/relativecounts)
Normalize raw data to fractions

[`RunMarkVario()`](/seurat/reference/runmarkvario)
Run the mark variogram computation on a given position matrix and expression matrix.

[`RunMoransI()`](/seurat/reference/runmoransi)
Compute Moran's I value.

[`SCTransform()`](/seurat/reference/sctransform)
Perform sctransform-based normalization

[`SampleUMI()`](/seurat/reference/sampleumi)
Sample UMI

[`ScaleData()`](/seurat/reference/scaledata)
Scale and center the data.

[`SubsetByBarcodeInflections()`](/seurat/reference/subsetbybarcodeinflections)
Subset a Seurat Object based on the Barcode Distribution Inflection Points

## Differential expression

Functions for testing differential gene (feature) expression

<!-- -->

[`FindAllMarkers()`](/seurat/reference/findallmarkers)
Gene expression markers for all identity classes

[`FindConservedMarkers()`](/seurat/reference/findconservedmarkers)
Finds markers that are conserved between the groups

[`FindMarkers()`](/seurat/reference/findmarkers)
Gene expression markers of identity classes

[`FoldChange()`](/seurat/reference/foldchange)
Fold Change

[`PrepSCTFindMarkers()`](/seurat/reference/prepsctfindmarkers)
Prepare object to run differential expression on SCT assay with multiple models

## Dimensional reduction

Functions to reduce the dimensionality of datasets

<!-- -->

[`JackStraw()`](/seurat/reference/jackstraw)
Determine statistical significance of PCA scores.

[`L2CCA()`](/seurat/reference/l2cca)
L2-Normalize CCA

[`L2Dim()`](/seurat/reference/l2dim)
L2-normalization

[`PCASigGenes()`](/seurat/reference/pcasiggenes)
Significant genes from a PCA

[`ProjectDim()`](/seurat/reference/projectdim)
Project Dimensional reduction onto full dataset

[`ProjectUMAP()`](/seurat/reference/projectumap)
Project query into UMAP coordinates of a reference

[`RunCCA()`](/seurat/reference/runcca)
Perform Canonical Correlation Analysis

[`RunDiffusionMap()`](/seurat/reference/rundiffusionmap)
Run Diffusion Map

[`RunGraphLaplacian()`](/seurat/reference/rungraphlaplacian)
Run Graph Laplacian Eigendecomposition

[`RunICA()`](/seurat/reference/runica)
Run Independent Component Analysis on gene expression

[`RunPCA()`](/seurat/reference/runpca)
Run Principal Component Analysis

[`RunPLS()`](/seurat/reference/runpls)
Run Partial Least Squares (PLS) on Seurat Objects

[`RunSLSI()`](/seurat/reference/runslsi)
Run Supervised Latent Semantic Indexing

[`RunSPCA()`](/seurat/reference/runspca)
Run Supervised Principal Component Analysis

[`RunTSNE()`](/seurat/reference/runtsne)
Run t-distributed Stochastic Neighbor Embedding

[`RunUMAP()`](/seurat/reference/runumap)
Run UMAP

[`ScoreJackStraw()`](/seurat/reference/scorejackstraw)
Compute Jackstraw scores significance.

## Clustering

Functions to cluster single-cell data

<!-- -->

[`BuildNicheAssay()`](/seurat/reference/buildnicheassay)
Construct an assay for spatial niche analysis

[`FindClusters()`](/seurat/reference/findclusters)
Cluster Determination

[`FindMultiModalNeighbors()`](/seurat/reference/findmultimodalneighbors)
Construct weighted nearest neighbor graph

[`FindNeighbors()`](/seurat/reference/findneighbors)
(Shared) Nearest-neighbor graph construction

[`FindSubCluster()`](/seurat/reference/findsubcluster)
Find subclusters under one cluster

[`RunLeiden()`](/seurat/reference/runleiden)
Run Leiden clustering algorithm

## Integration

Functions related to the Seurat v3 integration and label transfer algorithms

<!-- -->

[`AnnotateAnchors()`](/seurat/reference/annotateanchors)
Add info to anchor matrix

[`BridgeCellsRepresentation()`](/seurat/reference/bridgecellsrepresentation)
Construct a dictionary representation for each unimodal dataset

[`CCAIntegration()`](/seurat/reference/ccaintegration)
Seurat-CCA Integration

[`FastRPCAIntegration()`](/seurat/reference/fastrpcaintegration)
Perform integration on the joint PCA cell embeddings.

[`FindBridgeIntegrationAnchors()`](/seurat/reference/findbridgeintegrationanchors)
Find integration bridge anchors between query and extended bridge-reference

[`FindBridgeTransferAnchors()`](/seurat/reference/findbridgetransferanchors)
Find bridge anchors between query and extended bridge-reference

[`FindIntegrationAnchors()`](/seurat/reference/findintegrationanchors)
Find integration anchors

[`FindTransferAnchors()`](/seurat/reference/findtransferanchors)
Find transfer anchors

[`GetTransferPredictions()`](/seurat/reference/gettransferpredictions)
Get the predicted identity

[`HarmonyIntegration()`](/seurat/reference/harmonyintegration)
Harmony Integration

[`IntegrateData()`](/seurat/reference/integratedata)
Integrate data

[`IntegrateEmbeddings()`](/seurat/reference/integrateembeddings)
Integrate low dimensional embeddings

[`IntegrateLayers()`](/seurat/reference/integratelayers)
Integrate Layers

[`JointPCAIntegration()`](/seurat/reference/jointpcaintegration)
Seurat-Joint PCA Integration

[`LocalStruct()`](/seurat/reference/localstruct)
Calculate the local structure preservation metric

[`MapQuery()`](/seurat/reference/mapquery)
Map query cells to a reference

[`MappingScore()`](/seurat/reference/mappingscore)
Metric for evaluating mapping success

[`MixingMetric()`](/seurat/reference/mixingmetric)
Calculates a mixing metric

[`NNtoGraph()`](/seurat/reference/nntograph)
Convert Neighbor class to an asymmetrical Graph class

[`PredictAssay()`](/seurat/reference/predictassay)
Predict value from nearest neighbors

[`PrepSCTIntegration()`](/seurat/reference/prepsctintegration)
Prepare an object list normalized with sctransform for integration.

[`PrepareBridgeReference()`](/seurat/reference/preparebridgereference)
Prepare the bridge and reference datasets

[`ProjectDimReduc()`](/seurat/reference/projectdimreduc)
Project query data to reference dimensional reduction

[`ProjectIntegration()`](/seurat/reference/projectintegration)
Integrate embeddings from the integrated sketched.assay

[`SelectIntegrationFeatures()`](/seurat/reference/selectintegrationfeatures)
Select integration features

[`SelectIntegrationFeatures5()`](/seurat/reference/selectintegrationfeatures5)
Select integration features

[`SelectSCTIntegrationFeatures()`](/seurat/reference/selectsctintegrationfeatures)
Select SCT integration features

[`TransferData()`](/seurat/reference/transferdata)
Transfer data

[`UnSketchEmbeddings()`](/seurat/reference/unsketchembeddings)
Transfer embeddings from sketched cells to the full data

## Spatial

Functions related to the analysis of spatially-resolved single-cell data

<!-- -->

[`Cells(`*`<SCTModel>`*`)`](/seurat/reference/cells) [`Cells(`*`<SlideSeq>`*`)`](/seurat/reference/cells) [`Cells(`*`<STARmap>`*`)`](/seurat/reference/cells) [`Cells(`*`<VisiumV1>`*`)`](/seurat/reference/cells)
Get Cell Names

[`FilterSlideSeq()`](/seurat/reference/filterslideseq)
Filter stray beads from Slide-seq puck

[`FindSpatiallyVariableFeatures()`](/seurat/reference/findspatiallyvariablefeatures)
Find spatially variable features

[`GetImage(`*`<SlideSeq>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<STARmap>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<VisiumV1>`*`)`](/seurat/reference/getimage) [`GetImage(`*`<VisiumV2>`*`)`](/seurat/reference/getimage)
Get Image Data

[`GetTissueCoordinates(`*`<SlideSeq>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<STARmap>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<VisiumV1>`*`)`](/seurat/reference/gettissuecoordinates) [`GetTissueCoordinates(`*`<VisiumV2>`*`)`](/seurat/reference/gettissuecoordinates)
Get Tissue Coordinates

[`ISpatialDimPlot()`](/seurat/reference/ispatialdimplot)
Visualize clusters spatially and interactively

[`ISpatialFeaturePlot()`](/seurat/reference/ispatialfeatureplot)
Visualize features spatially and interactively

[`ImageDimPlot()`](/seurat/reference/imagedimplot)
Spatial Cluster Plots

[`ImageFeaturePlot()`](/seurat/reference/imagefeatureplot)
Spatial Feature Plots

[`InteractiveSpatialPlot()`](/seurat/reference/interactivespatialplot)
Interactive Spatial Cell Selection Tool

[`LinkedDimPlot()`](/seurat/reference/linkedplots) [`LinkedFeaturePlot()`](/seurat/reference/linkedplots)
Visualize spatial and clustering (dimensional reduction) data in a linked, interactive framework

[`LoadAteraCodewords()`](/seurat/reference/loadateracodewords)
Load per-codeword transcript breakdowns for specific genes

[`LoadAteraMolecules()`](/seurat/reference/loadateramolecules)
Fetch additional Atera transcript molecules for genes not yet loaded

[`LoadAteraSegmentations()`](/seurat/reference/loadaterasegmentations)
Add segmentation polygons to an Atera field of view, for only the cells currently present in it

[`PolyFeaturePlot()`](/seurat/reference/polyfeatureplot)
Polygon FeaturePlot

[`Radius(`*`<SlideSeq>`*`)`](/seurat/reference/radius) [`Radius(`*`<STARmap>`*`)`](/seurat/reference/radius) [`Radius(`*`<VisiumV1>`*`)`](/seurat/reference/radius) [`Radius(`*`<VisiumV2>`*`)`](/seurat/reference/radius)
Get Spot Radius

[`STARmap-class`](/seurat/reference/starmap-class) [`STARmap`](/seurat/reference/starmap-class)
The STARmap class

[`ScaleFactors()`](/seurat/reference/scalefactors) [`scalefactors()`](/seurat/reference/scalefactors)
Get image scale factors

[`SlideSeq-class`](/seurat/reference/slideseq-class) [`SlideSeq`](/seurat/reference/slideseq-class)
The SlideSeq class

[`SpatialPlot()`](/seurat/reference/spatialplot) [`SpatialDimPlot()`](/seurat/reference/spatialplot) [`SpatialFeaturePlot()`](/seurat/reference/spatialplot)
Visualize spatial clustering and expression data.

[`VisiumV1-class`](/seurat/reference/visiumv1-class) [`VisiumV1`](/seurat/reference/visiumv1-class)
The VisiumV1 class

[`VisiumV2-class`](/seurat/reference/visiumv2-class) [`VisiumV2`](/seurat/reference/visiumv2-class)
The VisiumV2 class

## Sketching

Functions for flexible analysis of massively scalable datasets

<!-- -->

[`LeverageScore()`](/seurat/reference/leveragescore)
Leverage Score Calculation

[`ProjectData()`](/seurat/reference/projectdata)
Project full data to the sketch assay

[`SketchData()`](/seurat/reference/sketchdata)
Sketch Data

[`SketchDataByGroup()`](/seurat/reference/sketchdatabygroup)
Sketch Data by Group

[`TransferSketchLabels()`](/seurat/reference/transfersketchlabels)
Transfer data from sketch data to full data

## Mixscape

Functions related to the mixscape algorithm

<!-- -->

[`CalcPerturbSig()`](/seurat/reference/calcperturbsig)
Calculate a perturbation Signature

[`DEenrichRPlot()`](/seurat/reference/deenrichrplot)
DE and EnrichR pathway visualization barplot

[`MixscapeHeatmap()`](/seurat/reference/mixscapeheatmap)
Differential expression heatmap for mixscape

[`MixscapeLDA()`](/seurat/reference/mixscapelda)
Linear discriminant analysis on pooled CRISPR screen data.

[`PlotPerturbScore()`](/seurat/reference/plotperturbscore)
Function to plot perturbation score distributions.

[`PrepLDA()`](/seurat/reference/preplda)
Function to prepare data for Linear Discriminant Analysis.

[`RunLDA()`](/seurat/reference/runlda)
Run Linear Discriminant Analysis

[`RunMixscape()`](/seurat/reference/runmixscape)
Run Mixscape

## Sample-level analysis

Functions for sample-level analysis with scSLIDE

<!-- -->

[`FindmmNN()`](/seurat/reference/findmmnn)
Find Multi-Modal Nearest Neighbors

[`FindsmNN()`](/seurat/reference/findsmnn)
Find Single-Modality Nearest Neighbors

[`GenerateSampleObject()`](/seurat/reference/generatesampleobject)
Generate a sample-level count matrix based on landmark assay and its weighted.nn object

[`NormalizeChiSquared()`](/seurat/reference/normalizechisquared)
Apply Chi-squared normalization to a Seurat object

[`PlotAnnotatedHeatmap()`](/seurat/reference/plotannotatedheatmap)
Plot an annotated expression heatmap of features across cells

[`PrepareSampleObject()`](/seurat/reference/preparesampleobject)
Perform preprocessing procedures for a Seurat object to prepare for the sample-level analysis

[`QuickCorTest()`](/seurat/reference/quickcortest)
Perform cor.test between each gene and a response variable given a Seurat object

[`TrajDETest()`](/seurat/reference/trajdetest)
Trajectory Differential Expression Test

## Visualization

Functions for plotting data and adjusting

<!-- -->

[`AugmentPlot()`](/seurat/reference/augmentplot)
Augments ggplot2-based plot with a PNG image.

[`AutoPointSize()`](/seurat/reference/autopointsize)
Automagically calculate a point size for ggplot2-based scatter plots

[`BGTextColor()`](/seurat/reference/bgtextcolor)
Determine text color based on background color

[`BarcodeInflectionsPlot()`](/seurat/reference/barcodeinflectionsplot)
Plot the Barcode Distribution and Calculated Inflection Points

[`CellScatter()`](/seurat/reference/cellscatter)
Cell-cell scatter plot

[`CellSelector()`](/seurat/reference/cellselector) [`FeatureLocator()`](/seurat/reference/cellselector)
Cell Selector

[`CollapseEmbeddingOutliers()`](/seurat/reference/collapseembeddingoutliers)
Move outliers towards center on dimension reduction plot

[`ColorDimSplit()`](/seurat/reference/colordimsplit)
Color dimensional reduction plot by tree split

[`CombinePlots()`](/seurat/reference/combineplots)
Combine ggplot2-based plots into a single plot

[`BlackAndWhite()`](/seurat/reference/custompalette) [`BlueAndRed()`](/seurat/reference/custompalette) [`CustomPalette()`](/seurat/reference/custompalette) [`PurpleAndYellow()`](/seurat/reference/custompalette)
Create a custom color palette

[`DimHeatmap()`](/seurat/reference/dimheatmap) [`PCHeatmap()`](/seurat/reference/dimheatmap)
Dimensional reduction heatmap

[`DimPlot()`](/seurat/reference/dimplot) [`PCAPlot()`](/seurat/reference/dimplot) [`TSNEPlot()`](/seurat/reference/dimplot) [`UMAPPlot()`](/seurat/reference/dimplot)
Dimensional reduction plot

[`DiscretePalette()`](/seurat/reference/discretepalette)
Discrete colour palettes from pals

[`DoHeatmap()`](/seurat/reference/doheatmap)
Feature expression heatmap

[`DotPlot()`](/seurat/reference/dotplot)
Dot plot visualization

[`ElbowPlot()`](/seurat/reference/elbowplot)
Quickly Pick Relevant Dimensions

[`FeaturePlot()`](/seurat/reference/featureplot)
Visualize 'features' on a dimensional reduction plot

[`FeatureScatter()`](/seurat/reference/featurescatter)
Scatter plot of single cell data

[`GroupCorrelationPlot()`](/seurat/reference/groupcorrelationplot)
Boxplot of correlation of a variable (e.g. number of UMIs) with expression data

[`HTOHeatmap()`](/seurat/reference/htoheatmap)
Hashtag oligo heatmap

[`HoverLocator()`](/seurat/reference/hoverlocator)
Hover Locator

[`IFeaturePlot()`](/seurat/reference/ifeatureplot)
Visualize features in dimensional reduction space interactively

[`ISpatialDimPlot()`](/seurat/reference/ispatialdimplot)
Visualize clusters spatially and interactively

[`ISpatialFeaturePlot()`](/seurat/reference/ispatialfeatureplot)
Visualize features spatially and interactively

[`ImageDimPlot()`](/seurat/reference/imagedimplot)
Spatial Cluster Plots

[`ImageFeaturePlot()`](/seurat/reference/imagefeatureplot)
Spatial Feature Plots

[`InteractiveSpatialPlot()`](/seurat/reference/interactivespatialplot)
Interactive Spatial Cell Selection Tool

[`JackStrawPlot()`](/seurat/reference/jackstrawplot)
JackStraw Plot

[`LabelClusters()`](/seurat/reference/labelclusters)
Label clusters on a ggplot2-based scatter plot

[`LabelPoints()`](/seurat/reference/labelpoints)
Add text labels to a ggplot2 plot

[`LinkedDimPlot()`](/seurat/reference/linkedplots) [`LinkedFeaturePlot()`](/seurat/reference/linkedplots)
Visualize spatial and clustering (dimensional reduction) data in a linked, interactive framework

[`NNPlot()`](/seurat/reference/nnplot)
Highlight Neighbors in DimPlot

[`PlotClusterTree()`](/seurat/reference/plotclustertree)
Plot clusters as a tree

[`PolyDimPlot()`](/seurat/reference/polydimplot)
Polygon DimPlot

[`PolyFeaturePlot()`](/seurat/reference/polyfeatureplot)
Polygon FeaturePlot

[`RidgePlot()`](/seurat/reference/ridgeplot)
Single cell ridge plot

[`SeuratTheme()`](/seurat/reference/seurattheme) [`CenterTitle()`](/seurat/reference/seurattheme) [`DarkTheme()`](/seurat/reference/seurattheme) [`FontSize()`](/seurat/reference/seurattheme) [`NoAxes()`](/seurat/reference/seurattheme) [`NoLegend()`](/seurat/reference/seurattheme) [`NoGrid()`](/seurat/reference/seurattheme) [`SeuratAxes()`](/seurat/reference/seurattheme) [`SpatialTheme()`](/seurat/reference/seurattheme) [`RestoreLegend()`](/seurat/reference/seurattheme) [`RotatedAxis()`](/seurat/reference/seurattheme) [`BoldTitle()`](/seurat/reference/seurattheme) [`WhiteBackground()`](/seurat/reference/seurattheme)
Seurat Themes

[`SpatialPlot()`](/seurat/reference/spatialplot) [`SpatialDimPlot()`](/seurat/reference/spatialplot) [`SpatialFeaturePlot()`](/seurat/reference/spatialplot)
Visualize spatial clustering and expression data.

[`VariableFeaturePlot()`](/seurat/reference/variablefeatureplot)
View variable features

[`VizDimLoadings()`](/seurat/reference/vizdimloadings)
Visualize Dimensional Reduction genes

[`VlnPlot()`](/seurat/reference/vlnplot)
Single cell violin plot

[`Intensity()`](/seurat/reference/contrast-theory) [`Luminance()`](/seurat/reference/contrast-theory)
Get the intensity and/or luminance of a color

## Tree-related functions

Function related to tree-based analysis of identity classes

<!-- -->

[`BuildClusterTree()`](/seurat/reference/buildclustertree)
Phylogenetic Analysis of Identity Classes

## Utility functions

Useful functions to help with a variety of tasks

<!-- -->

[`AddAzimuthResults()`](/seurat/reference/addazimuthresults)
Add Azimuth Results

[`AddModuleScore()`](/seurat/reference/addmodulescore)
Calculate module scores for feature expression programs in single cells

[`AggregateExpression()`](/seurat/reference/aggregateexpression)
Aggregated feature expression by identity class

[`AverageExpression()`](/seurat/reference/averageexpression)
Averaged feature expression by identity class

[`CaseMatch()`](/seurat/reference/casematch)
Match the case of character vectors

[`CellCycleScoring()`](/seurat/reference/cellcyclescoring)
Score cell cycle phases

[`CollapseSpeciesExpressionMatrix()`](/seurat/reference/collapsespeciesexpressionmatrix)
Slim down a multi-species expression matrix, when only one species is primarily of interenst.

[`CreateCategoryMatrix()`](/seurat/reference/createcategorymatrix)
Create one hot matrix for a given label

[`CustomDistance()`](/seurat/reference/customdistance)
Run a custom distance function on an input data matrix

[`ExpMean()`](/seurat/reference/expmean)
Calculate the mean of logged values

[`ExpSD()`](/seurat/reference/expsd)
Calculate the standard deviation of logged values

[`ExpVar()`](/seurat/reference/expvar)
Calculate the variance of logged values

[`FastRowScale()`](/seurat/reference/fastrowscale)
Scale and/or center matrix rowwise

[`GroupCorrelation()`](/seurat/reference/groupcorrelation)
Compute the correlation of features broken down by groups with another covariate

[`LoadAnnoyIndex()`](/seurat/reference/loadannoyindex)
Load the Annoy index file

[`LogVMR()`](/seurat/reference/logvmr)
Calculate the variance to mean ratio of logged values

[`MetaFeature()`](/seurat/reference/metafeature)
Aggregate expression of multiple features into a single feature

[`MinMax()`](/seurat/reference/minmax)
Apply a ceiling and floor to all values in a matrix

[`PercentAbove()`](/seurat/reference/percentabove)
Calculate the percentage of a vector above some threshold

[`PercentageFeatureSet()`](/seurat/reference/percentagefeatureset)
Calculate the percentage of all counts that belong to a given set of features

[`PseudobulkExpression()`](/seurat/reference/pseudobulkexpression)
Pseudobulk Expression

[`RPCAIntegration()`](/seurat/reference/rpcaintegration)
Seurat-RPCA Integration

[`RegroupIdents()`](/seurat/reference/regroupidents)
Regroup idents based on meta.data info

[`SaveAnnoyIndex()`](/seurat/reference/saveannoyindex)
Save the Annoy index

[`SetQuantile()`](/seurat/reference/setquantile)
Find the Quantile of Data

[`GeneSymbolThesarus()`](/seurat/reference/updatesymbollist) [`UpdateSymbolList()`](/seurat/reference/updatesymbollist)
Get updated synonyms for gene symbols

[`as.sparse(`*`<H5Group>`*`)`](/seurat/reference/as.sparse) [`as.data.frame(`*`<Matrix>`*`)`](/seurat/reference/as.sparse)
Cast to Sparse

[`getThreads()`](/seurat/reference/getthreads)
Get the number of threads being used for parallel processing in Seurat

[`setThreads()`](/seurat/reference/setthreads)
Set the number of threads to use for parallel processing in Seurat

## Data

Descriptions of data included with Seurat

<!-- -->

[`cc.genes`](/seurat/reference/cc.genes)
Cell cycle genes

[`cc.genes.updated.2019`](/seurat/reference/cc.genes.updated.2019)
Cell cycle genes: 2019 update

## Convenience functions

Functions included for user convenience and to keep maintain backwards compatability

<!-- -->

[`DimHeatmap()`](/seurat/reference/dimheatmap) [`PCHeatmap()`](/seurat/reference/dimheatmap)
Dimensional reduction heatmap

[`DimPlot()`](/seurat/reference/dimplot) [`PCAPlot()`](/seurat/reference/dimplot) [`TSNEPlot()`](/seurat/reference/dimplot) [`UMAPPlot()`](/seurat/reference/dimplot)
Dimensional reduction plot

[`ReadParseBio()`](/seurat/reference/readparsebio)
Read output from Parse Biosciences

[`ReadSTARsolo()`](/seurat/reference/readstarsolo)
Read output from STARsolo

[`SpatialPlot()`](/seurat/reference/spatialplot) [`SpatialDimPlot()`](/seurat/reference/spatialplot) [`SpatialFeaturePlot()`](/seurat/reference/spatialplot)
Visualize spatial clustering and expression data.

## Sketching

Functions for flexible analysis of massively scalable datasets

<!-- -->

[`LeverageScore()`](/seurat/reference/leveragescore)
Leverage Score Calculation

[`ProjectData()`](/seurat/reference/projectdata)
Project full data to the sketch assay

[`SketchData()`](/seurat/reference/sketchdata)
Sketch Data

[`SketchDataByGroup()`](/seurat/reference/sketchdatabygroup)
Sketch Data by Group

[`TransferSketchLabels()`](/seurat/reference/transfersketchlabels)
Transfer data from sketch data to full data

## Re-exports

Functions re-exported from other packages

<!-- -->

[`components()`](/seurat/reference/reexports) [`` `%||%` ``](/seurat/reference/reexports) [`` `%iff%` ``](/seurat/reference/reexports)
Objects exported from other packages

[`Seurat-class`](/seurat/reference/seurat-class)
The Seurat Class

[`Assay-class`](/seurat/reference/assay-class)
The Assay Class

[`DimReduc-class`](/seurat/reference/dimreduc-class)
The DimReduc Class

[`Neighbor-class`](/seurat/reference/neighbor-class)
The Neighbor Class

[`Graph-class`](/seurat/reference/graph-class)
The Graph Class

[`SpatialImage-class`](/seurat/reference/spatialimage-class)
The SpatialImage Class

[`JackStrawData-class`](/seurat/reference/jackstrawdata-class)
The JackStrawData Class

[`SeuratCommand-class`](/seurat/reference/seuratcommand-class)
The SeuratCommand Class

[`Seurat`](/seurat/reference/seurat-package) [`Seurat-package`](/seurat/reference/seurat-package)
Seurat: Tools for Single Cell Genomics
