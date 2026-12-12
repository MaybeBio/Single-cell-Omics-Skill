#!/usr/bin/env python3
"""Stage 12 (Python): Visium -> squidpy neighborhoods / SVG -> spatial plots.

Usage: python 05_spatial.py --input visium_dir --out work/spatial.zarr
"""
from __future__ import annotations

import argparse

import scanpy as sc
import squidpy as sq


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Space Ranger output dir")
    ap.add_argument("--out", default="work/spatial.zarr")
    ap.add_argument("--cluster-key", default="leiden")
    args = ap.parse_args()

    adata = sc.read_visium(args.input)
    adata.var_names_make_unique()
    sc.pp.calculate_qc_metrics(adata, inplace=True)
    sc.pp.filter_cells(adata, min_counts=500)
    sc.pp.normalize_total(adata)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, n_top_genes=2000)
    sc.tl.pca(adata)
    sc.pp.neighbors(adata)
    sc.tl.leiden(adata, resolution=0.5, flavor="igraph", key_added=args.cluster_key)
    sc.tl.umap(adata)

    sq.gr.spatial_neighbors(adata, coord_type="grid", n_neighs=6)
    sq.gr.nhood_enrichment(adata, cluster_key=args.cluster_key)
    sq.gr.spatial_autocorr(adata, mode="moran", genes=adata.var_names, n_perms=100)
    sq.pl.spatial_scatter(adata, color=[args.cluster_key, "total_counts"], shape=None,
                          save="_spatial.png")

    adata.write_zarr(args.out) if args.out.endswith(".zarr") else adata.write_h5ad(args.out)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()
