# Clonotype analysis

> Source: https://www.sc-best-practices.org/air-repertoire/clonotype

🧠 Key takeaways

Clonotypes group cells that descend from the same lymphocyte, and their expansion reveals which cells responded to an antigen.

The number of clonotypes depends on the number of sampled cells, so repertoires are better compared by evenness, which varies strongly between donors.

B cell clonotypes are defined by similar junctions with the same V and J genes, since somatic hypermutation changes the receptors within a clone.

⚙️ Environment setup

Stepsyml

1.  **Install conda**:

    - Before creating the environment, ensure that [conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html) is installed on your system.

2.  **Save the yml content**:

    - Copy the content from the yml tab into a file named `environment.yml`.

3.  **Create the environment**:

    - Open a terminal or command prompt.

    - Run the following command:

      ```
      conda env create -f environment.yml
      ```

4.  **Activate the environment**:

    - After the environment is created, activate it using:

      ```
      conda activate <environment_name>
      ```

    - Replace `<environment_name>` with the name specified in the `environment.yml` file. In the yml file it will look like this:

      ```
      name: <environment_name>
      ```

5.  **Verify the installation**:

    - Check that the environment was created successfully by running:

      ```
      conda env list
      ```

🗄️ Get data and notebooks

This book uses [lamindb](https://github.com/laminlabs/lamindb) to store, share, and load datasets and notebooks using the [theislab/sc-best-practices instance](https://lamin.ai/theislab/sc-best-practices). We acknowledge free hosting from [Lamin Labs](https://lamin.ai/).

1.  **Install lamindb**

    - Install the lamindb Python package:

    ```
    pip install lamindb
    ```

2.  **Optionally create a lamin account**

    - Sign up and log in following [the instructions](https://docs.lamin.ai/setup#sign-up-log-in)

3.  **Verify your setup**

    - Run the `lamin connect` command:

    ```
    import lamindb as ln

    ln.Artifact.connect("theislab/sc-best-practices").df()
    ```

    You should now see up to 100 of the stored datasets.

4.  **Accessing datasets (Artifacts)**

    - Search for the datasets on the [Artifacts page](https://lamin.ai/theislab/sc-best-practices/artifacts)

    - Load an Artifact and the corresponding object:

    ```
    import lamindb as ln

    af = ln.Artifact.connect("theislab/sc-best-practices").get(
        key="key_of_dataset", is_latest=True
    )
    obj = af.load()
    ```

    The object is now accessible in memory and is ready for analysis. Adapt the [`lamindb.Artifact.connect("theislab/sc-best-practices").get("SOMEIDXXXX")`](https://docs.lamin.ai/lamindb.artifact#lamindb.artifact.connect) suffix to get respective versions.

5.  **Accessing notebooks (Transforms)**

    - Search for the notebook on the [Transforms page](https://lamin.ai/theislab/sc-best-practices/transforms)

    - Load the notebook:

    ```
    lamin load <notebook url>
    ```

    which will download the notebook to the current working directory. Analogously to `Artifacts`, you can adapt the suffix ID to get older versions.

## Motivation[¶](#air-repertoire-clonotype-key-takeaway-1 "Link to this Section")

When a T or B cell recognizes its antigen, it proliferates into a clone of cells that share the receptor of their ancestor. Grouping cells into [clonotypes](https://www.sc-best-practices.org/glossary#term-clonotype) therefore reveals which cells expanded in an immune response, how they differentiated and how diverse a repertoire is. There is no consensus definition of a clonotype for single-cell data [Mhanna *et al.*, 2024](https://doi.org/10.1038/s43586-023-00284-1), and TCRs and BCRs need different definitions, since only BCRs mutate after activation.

```
import warnings

import anndata as ad
import lamindb as ln
import scirpy as ir

warnings.filterwarnings("ignore", category=ad.ExperimentalFeatureWarning)

ln.connect("theislab/sc-best-practices")

ln.track("vISuAyonHdGO")
```

Output

``` myst-jp-stream-output
→ connected lamindb: theislab/sc-best-practices
```

``` myst-jp-stream-output
! It looks like you are running jupyter lab but don't have jupyter-server module installed. Please install it via pip install jupyter-server
```

``` myst-jp-stream-output
→ loaded Transform('vISuAyonHdGO0000', key='clonotype.ipynb'), started new Run('JlAriU0dhHFEp8c5') at 2026-09-29 18:09:53 UTC
```

``` myst-jp-stream-output
→ notebook imports: anndata==0.13.2 lamindb-core==2.10.0 scirpy==0.25.1
```

We load the T and B cells that passed [quality control](https://www.sc-best-practices.org/air-repertoire/ir-profiling).

```
mdata_tcr = ln.Artifact.get(key="air_repertoire/stephenson2021_tcr_qc.h5mu").load()
mdata_bcr = ln.Artifact.get(key="air_repertoire/stephenson2021_bcr_qc.h5mu").load()
```

## T cell clonotypes[¶](#t-cell-clonotypes "Link to this Section")

Cells of the same T cell clone have identical receptors, so we group cells whose primary α and β chains have identical CDR3 nucleotide sequences. Cells without both chains remain unassigned, since an orphan chain cannot be told apart from a different receptor that shares it. We do not merge cells of different donors, whose identical TCRs arose independently.

```
ir.pp.ir_dist(mdata_tcr)
ir.tl.define_clonotypes(
    mdata_tcr,
    receptor_arms="all",
    dual_ir="primary_only",
    within_group="gex:patient_id",
)
ir.tl.clonal_expansion(mdata_tcr)
mdata_tcr.pull_obs()
```

`clonal_expansion` labels each cell by the size of its clonotype, which we compare between cell types.

```
_ = ir.pl.clonal_expansion(mdata_tcr, groupby="gex:cell_type", figsize=(8, 4))
```

![\<Figure size 960x480 with 1 Axes\>](https://www.sc-best-practices.org/build/292e010bb68e6a28767c1059741fa11c.png)

About 70% of terminal effector CD8+ T cells (CD8.TE) belong to clonotypes of more than two cells, followed by NKT cells and effector memory and proliferating CD8+ T cells. Naive T cells are almost never expanded, as expected for cells that have not encountered their antigen.

## Gene usage[¶](#gene-usage "Link to this Section")

V genes are not used uniformly, and their usage is shaped by selection Elhanati *et al.*, 2014. A striking example are mucosal-associated invariant T (MAIT) cells, which recognize a conserved bacterial metabolite with a semi-invariant α chain built from TRAV1-2 [Reantragoon *et al.*, 2013](https://doi.org/10.1084/jem.20130958). `airr_context` temporarily adds chain fields such as the V gene to `.obs`.

```
with ir.get.airr_context(mdata_tcr, "v_call"):
    trav1_2 = mdata_tcr.obs["VJ_1_v_call"] == "TRAV1-2"
trav1_2.groupby(mdata_tcr.obs["gex:cell_type_coarse"], observed=True).mean()
```

`gex:cell_type_coarse CD4 0.004050 CD8 0.025099 Lymph_prolif 0.036866 MAIT 0.691238 Treg 0.007282 gdT 0.018349 Name: VJ_1_v_call, dtype: float64`

About 70% of MAIT cells use TRAV1-2, compared to a few percent of the other T cells, so the TCR confirms the transcriptomic annotation of these cells.

## Diversity[¶](#air-repertoire-clonotype-key-takeaway-2 "Link to this Section")

Clonal expansion reduces the diversity of a repertoire. The number of clonotypes grows with the number of sampled cells, which differs between donors, so we instead compare how evenly the cells are distributed across clonotypes. The Shannon entropy normalized by the number of clonotypes measures this evenness and is among the indices that are least affected by subsampling [Mika *et al.*, 2025](https://doi.org/10.1186/s12915-025-02236-5). We compute it for the CD8+ T cells of each donor, which contain most expanded clonotypes.

```
cd8 = mdata_tcr[mdata_tcr.obs["gex:cell_type_coarse"] == "CD8"]
diversity = ir.tl.alpha_diversity(cd8, groupby="gex:patient_id", inplace=False)
severity = cd8.obs.groupby("gex:patient_id", observed=True)["gex:severity"].first()
diversity.columns = ["evenness"]
diversity.join(severity).groupby("gex:severity", observed=True).agg(
    ["median", "min", "max"]
).loc[["Healthy", "Asymptomatic", "Mild", "Moderate", "Severe", "Critical"]]
```

Loading...

The evenness is close to 1 for most donors, but a few donors in most groups, including healthy donors, carry strongly expanded clonotypes. These differences between donors are larger than those between severity groups, so comparing groups requires many donors and has to consider expansions against latent viruses such as cytomegalovirus, which we look at in the [specificity chapter](https://www.sc-best-practices.org/air-repertoire/specificity).

## B cell clonotypes[¶](#air-repertoire-clonotype-key-takeaway-3 "Link to this Section")

BCRs of the same clone differ by somatic hypermutation, so grouping identical sequences would split clonal families [Balashova *et al.*, 2024](https://doi.org/10.1186/s12865-024-00600-8). Instead, BCRs with the same V and J genes and junction length are clustered by the Hamming distance of their junction nucleotides, which identifies clones with high sensitivity and specificity [Gupta *et al.*, 2017](https://doi.org/10.4049/jimmunol.1601850). We use a normalized Hamming distance of at most 15% of the junction length and require both heavy and light chains to match, since the light chain separates clones that share a similar heavy chain [Jaffe *et al.*, 2022](https://doi.org/10.1038/s41586-022-05371-z).

```
ir.pp.ir_dist(mdata_bcr, metric="normalized_hamming", cutoff=15, sequence="nt")
ir.tl.define_clonotype_clusters(
    mdata_bcr,
    sequence="nt",
    metric="normalized_hamming",
    receptor_arms="all",
    dual_ir="any",
    same_v_gene=True,
    same_j_gene=True,
    within_group="gex:patient_id",
    key_added="clone_id",
)
ir.tl.clonal_expansion(mdata_bcr)
mdata_bcr.pull_obs()
```

Output

``` myst-jp-stream-output
/home/lheumos/miniforge3/envs/air-repertoire/lib/python3.13/site-packages/scirpy/ir_dist/metrics.py:751: NumbaTypeSafetyWarning: unsafe cast from uint64 to int64. Precision may be lost.
  data_rows[row_index][0] = data_row_matrix[thread_id, 0:row_end_index].copy()
```

```
_ = ir.pl.clonal_expansion(mdata_bcr, groupby="gex:cell_type", figsize=(8, 4))
```

![\<Figure size 960x480 with 1 Axes\>](https://www.sc-best-practices.org/build/5b9c626ed2f3828445a2e18b24d0e014.png)

Plasmablasts and plasma cells are most often clonally expanded, since they arise from B cells that proliferated after encountering their antigen. Naive and immature B cells are rarely expanded.

## Isotypes and somatic hypermutation[¶](#isotypes-and-somatic-hypermutation "Link to this Section")

The constant gene of the heavy chain determines the isotype of a B cell. Somatic hypermutation is measured by comparing the V gene of each BCR with its reconstructed germline, which `mutational_load` does for the whole sequence and each of its regions.

```
ir.tl.mutational_load(mdata_bcr)
with ir.get.airr_context(mdata_bcr, ["c_call", "v_mutation_freq"]):
    _ = ir.pl.group_abundance(
        mdata_bcr,
        groupby="gex:cell_type",
        target_col="VDJ_1_c_call",
        normalize=True,
        figsize=(8, 4),
    )
    mutation = mdata_bcr.obs.groupby("gex:cell_type", observed=True)[
        "VDJ_1_v_mutation_freq"
    ].median()
mutation
```

`gex:cell_type B_exhausted 0.032051 B_immature 0.0 B_naive 0.0 B_non-switched_memory 0.032051 B_switched_memory 0.059295 Plasma_cell_IgA 0.067308 Plasma_cell_IgG 0.051282 Plasma_cell_IgM 0.003205 Plasmablast 0.044872 Name: VDJ_1_v_mutation_freq, dtype: Float64`![\<Figure size 960x480 with 1 Axes\>](https://www.sc-best-practices.org/build/5a99f92b9937d59d1dbc4fe14868acf5.png)

Naive and immature B cells express IgM and IgD and carry almost no mutations. Switched memory B cells and IgA and IgG plasma cells have undergone class switching, and around 5% of the nucleotides of their V genes are mutated.

We store the clonotypes for the [specificity analysis](https://www.sc-best-practices.org/air-repertoire/specificity) and the [integration with gene expression](https://www.sc-best-practices.org/air-repertoire/multimodal-integration).

```
ln.Artifact.from_mudata(
    mdata_tcr,
    key="air_repertoire/stephenson2021_tcr_clonotypes.h5mu",
    description="T cells of the Stephenson 2021 Cambridge samples with clonotypes",
).save()
ln.Artifact.from_mudata(
    mdata_bcr,
    key="air_repertoire/stephenson2021_bcr_clonotypes.h5mu",
    description="B cells of the Stephenson 2021 Cambridge samples with clonotypes and mutational load",
).save()
```

Output

``` myst-jp-stream-output
→ returning artifact with same hash: Artifact(uid='Tfd4y2f2suUjTVPw0001', key='air_repertoire/stephenson2021_tcr_clonotypes.h5mu', description='T cells of the Stephenson 2021 Cambridge samples with clonotypes', suffix='.h5mu', kind='dataset', otype='MuData', size=759562317, hash='PmhNx3rxbtdTRTiPFqY0l0', n_files=None, n_observations=54137, extra_data=None, branch_id=1, created_on_id=1, space_id=1, storage_id=1, run_id=180, schema_id=None, created_by_id=2, created_at=2026-09-29 18:07:09 UTC, is_locked=False, version_tag=None, is_latest=True); to track this artifact as an input, use: ln.Artifact.get()
```

``` myst-jp-stream-output
→ creating new artifact version for key 'air_repertoire/stephenson2021_bcr_clonotypes.h5mu' in storage 's3://lamin-eu-central-1/VPwcjx3CDAa2'
```

``` myst-jp-stream-output
... uploading 9u5AeRoRPsXssywH0002.h5mu:  0.0%
```

``` myst-jp-stream-output
... uploading 9u5AeRoRPsXssywH0002.h5mu: 16.0%
```

``` myst-jp-stream-output
... uploading 9u5AeRoRPsXssywH0002.h5mu: 51.9%
```

``` myst-jp-stream-output
... uploading 9u5AeRoRPsXssywH0002.h5mu: 84.0%
```

``` myst-jp-stream-output
... uploading 9u5AeRoRPsXssywH0002.h5mu: 100.0%
• replacing the existing cache path /home/lheumos/.cache/lamindb/lamin-eu-central-1/VPwcjx3CDAa2/air_repertoire/stephenson2021_bcr_clonotypes.h5mu
```

`Artifact(uid='9u5AeRoRPsXssywH0002', key='air_repertoire/stephenson2021_bcr_clonotypes.h5mu', description='B cells of the Stephenson 2021 Cambridge samples with clonotypes and mutational load', suffix='.h5mu', kind='dataset', otype='MuData', size=326684601, hash='HILCJa0SSlNPU7E8S3rQfu', n_files=None, n_observations=13422, extra_data=None, branch_id=1, created_on_id=1, space_id=1, storage_id=1, run_id=183, schema_id=None, created_by_id=2, created_at=2026-09-29 18:10:09 UTC, is_locked=False, version_tag=None, is_latest=True)`

## Quiz[¶](#quiz "Link to this Section")

Loading...

## Contributors[¶](#contributors "Link to this Section")

We gratefully acknowledge the contributions of:

### Authors[¶](#authors "Link to this Section")

- Juan Henao

### Reviewers[¶](#reviewers "Link to this Section")

- Lukas Heumos

References[¶](#references "Link to References")

1.  Mhanna, V., Bashour, H., Lê Quý, K., Barennes, P., Rawat, P., Greiff, V., & Mariotti-Ferrandiz, E. (2024). Adaptive immune receptor repertoire analysis. *Nature Reviews Methods Primers*, *4*(1), 6. [10.1038/s43586-023-00284-1](https://doi.org/10.1038/s43586-023-00284-1)
2.  Elhanati, Y., Murugan, A., Callan Jr, C. G., Mora, T., & Walczak, A. M. (2014). Quantifying selection in immune receptor repertoires. *Proceedings of the National Academy of Sciences*, *111*(27), 9875–9880.
3.  Reantragoon, R., Corbett, A. J., Sakala, I. G., Gherardin, N. A., Furness, J. B., Chen, Z., Eckle, S. B. G., Uldrich, A. P., Birkinshaw, R. W., Patel, O., Kostenko, L., Meehan, B., Kedzierska, K., Liu, L., Fairlie, D. P., Hansen, T. H., Godfrey, D. I., Rossjohn, J., McCluskey, J., & Kjer-Nielsen, L. (2013). Antigen-loaded MR1 tetramers define T cell receptor heterogeneity in mucosal-associated invariant T cells. *Journal of Experimental Medicine*, *210*(11), 2305–2320. [10.1084/jem.20130958](https://doi.org/10.1084/jem.20130958)
4.  Mika, J., Polanska, A., Blenman, K. R., Pusztai, L., Polanska, J., Candéias, S., & Marczyk, M. (2025). A comprehensive evaluation of diversity measures for TCR repertoire profiling. *BMC Biology*, *23*(1), 133. [10.1186/s12915-025-02236-5](https://doi.org/10.1186/s12915-025-02236-5)
5.  Balashova, D., van Schaik, B. D. C., Stratigopoulou, M., Guikema, J. E. J., Caniels, T. G., Claireaux, M., van Gils, M. J., Musters, A., Anang, D. C., de Vries, N., Greiff, V., & van Kampen, A. H. C. (2024). Systematic evaluation of B-cell clonal family inference approaches. *BMC Immunology*, *25*(1), 13. [10.1186/s12865-024-00600-8](https://doi.org/10.1186/s12865-024-00600-8)
6.  Gupta, N. T., Adams, K. D., Briggs, A. W., Timberlake, S. C., Vigneault, F., & Kleinstein, S. H. (2017). Hierarchical Clustering Can Identify B Cell Clones with High Confidence in Ig Repertoire Sequencing Data. *The Journal of Immunology*, *198*(6), 2489–2499. [10.4049/jimmunol.1601850](https://doi.org/10.4049/jimmunol.1601850)
7.  Jaffe, D. B., Shahi, P., Adams, B. A., Chrisman, A. M., Finnegan, P. M., Raman, N., Royall, A. E., Tsai, F., Vollbrecht, T., Reyes, D. S., Hepler, N. L., & McDonnell, W. J. (2022). Functional antibodies exhibit light chain coherence. *Nature*, *611*(7935), 352–357. [10.1038/s41586-022-05371-z](https://doi.org/10.1038/s41586-022-05371-z)

[Adaptive immune receptor repertoireImmune receptor profiling](https://www.sc-best-practices.org/air-repertoire/ir-profiling)[Adaptive immune receptor repertoireSpecificity analysis](https://www.sc-best-practices.org/air-repertoire/specificity)
