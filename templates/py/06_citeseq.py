#!/usr/bin/env python3
"""Stage 13 (Python): CITE-seq -> dsb/CLR -> WNN-style joint neighbors.

Usage: python 06_citeseq.py --input citeseq.h5 --out work/mdata.h5mu
"""
from __future__ import annotations

import argparse

import muon as mu
import scanpy as sc


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="10x h5 with Gene Expression + Antibody Capture")
    ap.add_argument("--raw-h5", help="unfiltered h5 for dsb; omit to use CLR")
    ap.add_argument("--isotypes", nargs="*", default=["IgG1", "IgG2a", "IgG2b"])
    ap.add_argument("--out", default="work/mdata.h5mu")
    args = ap.parse_args()

    mdata = mu.read_10x_h5(args.input)
    mdata.var_names_make_unique()

    sc.pp.calculate_qc_metrics(mdata["rna"], inplace=True)
    sc.pp.filter_cells(mdata["rna"], min_genes=200)
    sc.pp.normalize_total(mdata["rna"]); sc.pp.log1p(mdata["rna"])

    if args.raw_h5:
        mdata_raw = mu.read_10x_h5(args.raw_h5)
        mu.prot.pp.dsb(mdata, mdata_raw,
                       isotype_controls=[i for i in args.isotypes if i in mdata["prot"].var_names])
    else:
        mu.prot.pp.clr(mdata["prot"], axis=0)

    for mod in ("rna", "prot"):
        sc.pp.pca(mdata[mod], n_comps=30)
    mu.pp.neighbors(mdata, key_added="wnn")
    mu.tl.umap(mdata, neighbors_key="wnn")
    mu.pl.embedding(mdata, basis="X_umap", color=["rna:total_counts"])

    mdata.write(args.out)
    print(f"written: {args.out}")


if __name__ == "__main__":
    main()
