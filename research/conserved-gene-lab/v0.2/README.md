# From Bacteria to Humans — Conserved Gene Lab v0.2

**Circuits-to-Genomes companion experiment · 2 December 2026**

How much recognizable protein machinery is shared between modern E. coli K-12 MG1655 and humans? This laboratory compares the same computation on ordinary single-threaded Python and NVIDIA CUDA, then independently searches for candidate homologs with BLASTP. It is a companion to Papers 1–3; no manuscripts are revised and no new biological result is claimed.

## Data and scope

Use the EMBL-EBI [Quest for Orthologs reference proteomes](https://www.ebi.ac.uk/reference_proteomes/), release 2025_04: 4,402 bacterial and 20,659 human representative proteins, or 90,940,918 potential pairs. The exact download links in common.py match the official index. Actual inputs are recorded by SHA-256 and counts. This is a protein-coding sequence investigation, not raw genome alignment. Modern E. coli is a comparator, not an ancestor of humans.

## Windows PowerShell / Python 3.10+

The CPU implementation uses the standard library only. Download the files in this directory, then:

```powershell
python common.py
python cpu.py --limit 100 --top 20 --out cpu100.csv
```

If downloading fails, use the official species links in the EBI index and save the compressed FASTAs as ecoli.fasta.gz and human.fasta.gz, or pass --ecoli and --human with local paths. Keep identical input files for both runs.

## CUDA

Install a compatible NVIDIA driver, CUDA toolkit (including NVVM) and Python environment. The Quadro M4000 is Maxwell compute capability 5.2; use compatible CUDA 12.x components and Numba versions that still support this architecture, not CUDA 13. See [Numba-CUDA installation](https://nvidia.github.io/numba-cuda/user/installation.html). Physical hardware compatibility remains untested.

```powershell
python -m pip install numpy numba numba-cuda
nvidia-smi
python -c "from numba import cuda; print(cuda.is_available()); cuda.detect()"
python gpu.py --limit 100 --top 20 --out gpu100.csv
(Get-FileHash cpu100.csv).Hash -eq (Get-FileHash gpu100.csv).Hash
```

For full runs omit --limit. Use --batch 4 or smaller if the Windows GPU watchdog interrupts execution. The JSON report measures ranking, data transfer/initial CUDA compilation where applicable, and CSV writing, excluding FASTA parsing and mask construction. Repeat and report median timings; simulator timings are not GPU speedups.

## Screening algorithm

Each protein is encoded as a set of distinct amino-acid triples (8,000 possible). Nonstandard residues break the window. Both implementations calculate floor(100000 * intersection / union), with empty union scoring zero. Each query retains top K human proteins, ties resolved by input order. The score is not percent identity, significance or proof of common ancestry. Short or low-complexity matches can be misleading, and remote homologs may be missed.

## Biological validation

Install [NCBI BLAST+](https://www.ncbi.nlm.nih.gov/books/NBK279690/) and place blastp and makeblastdb on PATH.

```powershell
python validate.py --limit 100 --candidates gpu100.csv --out validated100.csv
```

For the full dataset omit --limit and use the full candidate CSV. Independent full-database BLASTP searches are not restricted to k-mer candidates. Exploratory filters: E-value at most 1e-5, identity at least 25%, coverage at least 50% of each protein in one HSP. Report the number of bacterial accessions with hits, the detected fraction, and screening recall. A hit does not prove orthology or preserved function; absence of a hit does not imply absence of function. Publication requires reciprocal searches, phylogeny, functional/domain annotations, sensitivity analysis, controls and independent review. katE/CAT is a hypothesis-generating example, not a result of this run.

## Verification record

```powershell
python -m pip install numpy numba numba-cuda
python test_lab.py
python cpu.py --ecoli demo_ecoli.fa --human demo_human.fa --top 4 --out test_cpu.csv
$env:NUMBA_ENABLE_CUDASIM='1'
python gpu.py --ecoli demo_ecoli.fa --human demo_human.fa --top 4 --out test_gpu.csv --batch 2
Remove-Item Env:NUMBA_ENABLE_CUDASIM
(Get-FileHash test_cpu.csv).Hash -eq (Get-FileHash test_gpu.csv).Hash
```

Local audit: Python 3.13.5, NumPy 2.3.5, Numba 0.65.1. Syntax check passed. CPU and CUDA simulator produced identical CSVs for 12 synthetic pairs. Expanded regression checked 240 independent literal-set scores and top-K rankings across three batch sizes, including ties, unknown residues, zero sets and incomplete batches; passed. No physical GPU or BLAST+ was available. EBI FASTA retrieval was blocked; no real proteome results or speedup are claimed. Core computational code is unchanged from v0.1. SHA256SUMS.txt records the verified local copies of the source and synthetic inputs.

[Project Atlas research exhibit](https://randosy.github.io/project-atlas/atlas/circuits-to-genomes/) · [C2G research index](../../../README.md)
