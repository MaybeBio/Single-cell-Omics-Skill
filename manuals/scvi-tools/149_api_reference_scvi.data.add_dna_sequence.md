# scvi.data.add_dna_sequence

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.add_dna_sequence.html

# scvi.data.add_dna_sequence

scvi.data.add_dna_sequence(*adata*, *seq_len=1344*, *genome_name='hg38'*, *genome_dir=None*, *genome_provider=None*, *install_genome=True*, *chr_var_key='chr'*, *start_var_key='start'*, *end_var_key='end'*, *sequence_varm_key='dna_sequence'*, *code_varm_key='dna_code'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_preprocessing.py#L379-L463)
Add the DNA sequence to AnnData object.

Uses genomepy under the hood to download the genome.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object with chromatin accessibility data

**seq_len** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1344`)
Length of the DNA sequence to extract around the peak center. Defaults to value used in scBasset.

**genome_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'hg38'`)
Name of genome to use, installed with genomepy

**genome_dir** [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Directory to install genome to, if not already installed

**genome_provider** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Provider of genome, passed to genomepy

**install_genome** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Install the genome with genomepy. If False, `genome_provider` is not used, and a genome is loaded with `genomepy.Genome(genome_name, genomes_dir=genome_dir)`

**chr_var_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'chr'`)
Key in `.var` for chromosome

**start_var_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'start'`)
Key in `.var` for start position

**end_var_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'end'`)
Key in `.var` for end position

**sequence_varm_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'dna_sequence'`)
Key in `.varm` for the added DNA sequence

**code_varm_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'dna_code'`)
Key in `.varm` for the added DNA sequence, encoded as integers

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
None

Adds fields to `.varm`:
sequence_varm_key: DNA sequence code_varm_key: DNA sequence, encoded as integers
