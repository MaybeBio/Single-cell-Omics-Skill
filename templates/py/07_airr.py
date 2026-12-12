#!/usr/bin/env python3
"""Stage 14 (Python): TCR/BCR -> chain QC -> clonotypes -> repertoire overlap.

Usage: python 07_airr.py --vdj vdj_dir --gex work/adata.zarr --out work/adata_airr.h5ad
"""
from __future__ import annotations

import argparse

import anndata as ad
import scanpy as sc
import scirpy as ir


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--vdj", required=True, help="10x filtered_contig_annotations.csv dir")
    ap.add_argument("--gex", help="optional GEX AnnData to attach AIR to")
    ap.add_argument("--sample-key", default="sample")
    ap.add_argument("--out", default="work/adata_airr.h5ad")
    args = ap.parse_args()

    adata = ir.read_10x_vdj(args.vdj)
    if args.gex:
        gex = ad.read_zarr(args.gex) if args.gex.endswith(".zarr") else ad.read_h5ad(args.gex)
        adata = ir.pp.merge_with_ir(gex, adata)

    ir.tl.chain_qc(adata)
    good = adata.obs["chain_pairing"].isin(
        ["single pair", "orphan VJ", "orphan VDJ", "extra VJ", "extra VDJ"]
    )
    print(adata.obs["chain_pairing"].value_counts())
    adata = adata[good].copy()

    ir.pp.ir_dist(adata, metric="identity", sequence="aa")
    ir.tl.define_clonotypes(adata, receptor_arms="all", dual_ir="primary_only")
    ir.pp.ir_dist(adata, metric="alignment", sequence="aa", cutoff=120)
    ir.tl.define_clonotype_clusters(adata, sequence="aa", metric="alignment",
                                    receptor_arms="all", dual_ir="any")
    if args.sample_key in adata.obs:
        ir.tl.repertoire_overlap(adata, groupby=args.sample_key)

    adata.write(args.out)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()
