#!/usr/bin/env python3
"""Stage 10 (Python): PAGA topology + DPT pseudotime (optionally RNA velocity).

Usage:
    python 08_trajectory.py --input work/adata.zarr --group-key cell_type \
        --root-cell-type HSC --out work/adata_traj.zarr
"""
from __future__ import annotations

import argparse

import anndata as ad
import numpy as np
import scanpy as sc


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--group-key", required=True)
    ap.add_argument("--root-cell-type", required=True)
    ap.add_argument("--velocity", action="store_true",
                    help="run scVelo dynamical model (requires spliced/unspliced layers)")
    ap.add_argument("--out", default="work/adata_traj.zarr")
    args = ap.parse_args()

    adata = ad.read_zarr(args.input) if args.input.endswith(".zarr") else ad.read_h5ad(args.input)

    sc.tl.paga(adata, groups=args.group_key)
    sc.pl.paga(adata, threshold=0.03, save="_paga.png")

    roots = np.flatnonzero(adata.obs[args.group_key] == args.root_cell_type)
    if roots.size:
        adata.uns["iroot"] = int(roots[0])
        sc.tl.dpt(adata)
        sc.pl.umap(adata, color=["dpt_pseudotime", args.group_key], save="_dpt.png")

    if args.velocity:
        import scvelo as scv

        scv.pp.filter_and_normalize(adata, min_shared_counts=20)
        scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
        scv.tl.recover_dynamics(adata)
        scv.tl.velocity(adata, mode="dynamical")
        scv.tl.velocity_graph(adata)
        scv.pl.velocity_embedding_stream(adata, color=args.group_key,
                                         save="_velocity.png")

    adata.write_zarr(args.out) if args.out.endswith(".zarr") else adata.write_h5ad(args.out)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()
