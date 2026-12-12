#!/usr/bin/env python3
"""Stage 3: batch integration (harmony / scvi) then re-cluster.

Usage:
    python 03_integrate.py --input work/adata.zarr --batch-key sample --method harmony
"""
from __future__ import annotations

import argparse

import anndata as ad
import scanpy as sc


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--batch-key", required=True)
    ap.add_argument("--method", choices=["harmony", "scvi"], default="harmony")
    ap.add_argument("--n-latent", type=int, default=30)
    ap.add_argument("--out", default="work/adata_integrated.zarr")
    args = ap.parse_args()

    adata = ad.read_zarr(args.input) if args.input.endswith(".zarr") else ad.read_h5ad(args.input)

    if args.method == "harmony":
        sc.external.pp.harmony_integrate(adata, key=args.batch_key)
        rep = "X_pca_harmony"
    else:
        import scvi

        scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=args.batch_key)
        model = scvi.model.SCVI(adata, n_latent=args.n_latent)
        model.train(max_epochs=200)
        adata.obsm["X_scVI"] = model.get_latent_representation()
        rep = "X_scVI"

    sc.pp.neighbors(adata, use_rep=rep, n_neighbors=15)
    sc.tl.umap(adata)
    sc.tl.leiden(adata, resolution=0.5, key_added="leiden_integrated",
                 flavor="igraph", n_iterations=2, directed=False)
    sc.pl.umap(adata, color=[args.batch_key, "leiden_integrated"], ncols=2,
               save="_integrated.png")

    adata.write_zarr(args.out) if args.out.endswith(".zarr") else adata.write_h5ad(args.out)
    print(f"written: {args.out}  rep={rep}")


if __name__ == "__main__":
    main()
