#!/usr/bin/env python3
"""Stage 4: DE — per-cell markers + pseudobulk DESeq2 for condition effects.

Usage:
    python 04_de_pseudobulk.py --input work/adata.zarr --sample-key sample \
        --group-key cell_type --condition-key condition --cases stim --controls ctrl
"""
from __future__ import annotations

import argparse

import anndata as ad
import decoupler as dc
import scanpy as sc
from pydeseq2.dds import DeseqDataSet
from pydeseq2.dft import DeseqStats


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--sample-key", required=True)
    ap.add_argument("--group-key", required=True)
    ap.add_argument("--condition-key", default="condition")
    ap.add_argument("--cases", default="stim")
    ap.add_argument("--controls", default="ctrl")
    ap.add_argument("--min-cells", type=int, default=10)
    args = ap.parse_args()

    adata = ad.read_zarr(args.input) if args.input.endswith(".zarr") else ad.read_h5ad(args.input)

    # 1) per-cell markers (cell identity)
    sc.tl.rank_genes_groups(adata, args.group_key, method="wilcoxon")
    markers = sc.get.rank_genes_groups_df(adata, group=None)
    markers.to_csv("work/per_cell_markers.csv", index=False)

    # 2) pseudobulk for condition effects
    pb = dc.pp.pseudobulk(adata, sample_col=args.sample_key, groups_col=args.group_key,
                          layer="counts", mode="sum")
    pb.obs = pb.obs.join(
        adata.obs.groupby(args.sample_key, observed=True)[args.condition_key].first()
    )
    keep = pb.obs[args.condition_key].isin([args.cases, args.controls])
    pb = pb[keep].copy()
    pb = pb[:, (pb.X > 0).sum(axis=0) >= 3].copy()
    print(f"pseudobulk: {pb.shape}")

    for group in pb.obs[args.group_key].unique():
        if (pb.obs[args.group_key] == group).sum() < 4:
            continue
        sub = pb[pb.obs[args.group_key] == group].copy()
        if sub.obs[args.condition_key].nunique() < 2:
            continue
        dds = DeseqDataSet(counts=sub.X, metadata=sub.obs,
                           design=f"~{args.condition_key}")
        dds.deseq2()
        stat = DeseqStats(dds, contrast=[args.condition_key, args.cases, args.controls])
        stat.summary()
        stat.results_df.sort_values("padj").to_csv(f"work/de_{group}.csv")
        print(f"DE written: work/de_{group}.csv")


if __name__ == "__main__":
    main()
