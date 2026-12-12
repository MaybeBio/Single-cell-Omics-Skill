#!/usr/bin/env python3
"""Stage 1: load 10x counts -> QC -> doublets -> normalize -> HVG -> PCA.

Usage:
    python 01_qc_normalize.py --input filtered_feature_bc_matrix --out work/adata.zarr
"""
from __future__ import annotations

import argparse
from pathlib import Path

import scanpy as sc


def mad_flag(values, nmads=5.0):
    import numpy as np

    med = values.median()
    mad = (values - med).abs().median() * 1.4826
    return (values < med - nmads * mad) | (values > med + nmads * mad)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="10x mtx dir, .h5, or .h5ad")
    ap.add_argument("--out", default="work/adata.zarr")
    ap.add_argument("--sample-key", default="sample")
    ap.add_argument("--min-genes", type=int, default=200)
    ap.add_argument("--min-cells", type=int, default=3)
    ap.add_argument("--max-mito", type=float, default=8.0)
    ap.add_argument("--nmads", type=float, default=5.0)
    ap.add_argument("--n-hvg", type=int, default=2000)
    ap.add_argument("--n-pcs", type=int, default=50)
    args = ap.parse_args()

    src = Path(args.input)
    if src.is_dir():
        adata = sc.read_10x_mtx(src, var_names="gene_symbols", cache=True)
    elif src.suffix in (".h5", ".hdf5"):
        adata = sc.read_10x_h5(src)
    else:
        adata = sc.read_h5ad(src)
    adata.var_names_make_unique()

    # QC
    adata.var["mt"] = adata.var_names.str.upper().str.startswith("MT-")
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], percent_top=None,
                               log1p=True, inplace=True)

    fail = mad_flag(adata.obs["log1p_total_counts"], args.nmads) | mad_flag(
        adata.obs["log1p_n_genes_by_counts"], args.nmads
    )
    fail |= adata.obs["pct_counts_mt"] > args.max_mito
    print(f"QC: removing {int(fail.sum())}/{adata.n_obs} cells")
    adata = adata[~fail].copy()
    sc.pp.filter_cells(adata, min_genes=args.min_genes)
    sc.pp.filter_genes(adata, min_cells=args.min_cells)

    # doublets (per sample when available)
    batch_key = args.sample_key if args.sample_key in adata.obs else None
    sc.pp.scrublet(adata, batch_key=batch_key)
    adata = adata[~adata.obs["predicted_doublet"]].copy()

    # preserve counts, normalize
    adata.layers["counts"] = adata.X.copy()
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)

    # HVG + PCA
    sc.pp.highly_variable_genes(adata, n_top_genes=args.n_hvg,
                                flavor="seurat_v3", layer="counts",
                                batch_key=batch_key)
    hvg = adata[:, adata.var["highly_variable"]].copy()
    sc.pp.scale(hvg, max_value=10)
    sc.tl.pca(hvg, n_comps=args.n_pcs, svd_solver="arpack")
    adata.obsm["X_pca"] = hvg.obsm["X_pca"]
    adata.varm["PCs"] = hvg.varm["PCs"]
    adata.uns["pca"] = hvg.uns["pca"]

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    adata.write_zarr(args.out) if args.out.endswith(".zarr") else adata.write_h5ad(args.out)
    print(f"written: {args.out}  shape={adata.shape}")


if __name__ == "__main__":
    main()
