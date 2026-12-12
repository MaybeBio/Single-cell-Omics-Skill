#!/usr/bin/env python3
"""Stage 2: neighbors -> UMAP -> Leiden resolution sweep -> markers.

Usage:
    python 02_cluster_annotate.py --input work/adata.zarr --out work/adata_clustered.zarr
"""
from __future__ import annotations

import argparse
from pathlib import Path

import anndata as ad
import scanpy as sc


MARKERS = {
    "T": ["CD3D", "CD3E", "TRBC2"],
    "CD4_T": ["CD4", "IL7R"],
    "CD8_T": ["CD8A", "CD8B"],
    "B": ["MS4A1", "CD79A"],
    "NK": ["GNLY", "NKG7"],
    "Mono": ["LYZ", "CD14", "FCGR3A"],
    "DC": ["FCER1A", "CST3"],
    "Plasma": ["MZB1", "JCHAIN"],
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", default="work/adata_clustered.zarr")
    ap.add_argument("--use-rep", default="X_pca")
    ap.add_argument("--n-neighbors", type=int, default=15)
    ap.add_argument("--n-pcs", type=int, default=30)
    ap.add_argument("--resolutions", default="0.1,0.4,0.6,1.0")
    args = ap.parse_args()

    adata = ad.read_zarr(args.input) if args.input.endswith(".zarr") else ad.read_h5ad(args.input)
    sc.pp.neighbors(adata, use_rep=args.use_rep, n_neighbors=args.n_neighbors,
                    n_pcs=args.n_pcs)
    sc.tl.umap(adata)

    res_list = [float(x) for x in args.resolutions.split(",")]
    for res in res_list:
        sc.tl.leiden(adata, resolution=res, key_added=f"leiden_{res}",
                     flavor="igraph", n_iterations=2, directed=False)

    # annotate at the middle resolution by default
    key = f"leiden_{res_list[len(res_list) // 2]}"
    sc.tl.rank_genes_groups(adata, key, method="wilcoxon")
    present = {k: [g for g in v if g in adata.var_names] for k, v in MARKERS.items()}
    sc.pl.dotplot(adata, present, groupby=key, standard_scale="var", save="_markers.png")

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    adata.write_zarr(args.out) if args.out.endswith(".zarr") else adata.write_h5ad(args.out)
    print(f"written: {args.out}  clusters={adata.obs[key].nunique()}")


if __name__ == "__main__":
    main()
