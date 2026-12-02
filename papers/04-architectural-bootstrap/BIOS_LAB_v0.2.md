# Chemical BIOS Lab v0.2 — elementary research checkpoint
2 December 2026. Paper 4 companion; no manuscript replacement.

## Focus
BIOS-01: qualitative autocatalytic startup (RAF, nonempty CAF, whole maximal RAF accessible by strict constructive closure). BIOS-02: chemical memory (dimensionless Schlögl-type cubic). No DNA, RNA, cell or heredity simulation.

## Executed results
14 species, 100 networks per density, deterministic seed 20261202. Seven densities, 700 exact Python/C++ comparisons.
| Density | RAF | CAF | Full RAF accessible |
|---:|---:|---:|---:|
|0|0|0|0|
|0.5|18|12|12|
|1|27|13|7|
|2|74|31|20|
|4|98|64|30|
|8|100|84|80|
|16|100|97|97|

Memory: dx/dt = 0.04 + 1.5 g x² − x³ − 0.54x. At g=1, stable equilibria 0.1 and 1.0, unstable 0.4. Pulse 0.5 at t=20 switches low state high. At g=0 both trajectories converge to 0.0733434561. Dimensionless externally driven illustrative model, not a fitted experimental reaction. Four unit tests and HTTP dashboard/API smoke test passed. GPU not compiled or run. CUDA mode compares identical inputs against Python and C++ rather than GPU-only accelerated sweep.

## Prior art and next gates
- Hordijk & Steel (2004), RAF detection: https://pubmed.ncbi.nlm.nih.gov/15038982/
- Mossel & Steel (2005), RAF vs CAF: https://www.sciencedirect.com/science/article/pii/S0022519304004825
- CatReNet (2024), independent validation target: https://doi.org/10.1093/bioinformatics/btae515
- Schlögl (1972), chemical bistability: https://doi.org/10.1007/BF01379769
- Vellela & Qian (2009), stochastic memory: https://pmc.ncbi.nlm.nih.gov/articles/PMC2838355/
- Chemical memory experiment (2022): https://doi.org/10.1038/s41467-022-30424-2
- Vasas et al. (2010), adverse evidence on compositional evolvability: https://doi.org/10.1073/pnas.0912628107

The local conversation attachment Chemical_BIOS_Lab_v0.2.zip contains code, 25-source annotated narrative review, dashboard, data, checksums and tests. The ZIP itself is not committed by this checkpoint. Preserve it independently. Start with python -m unittest -v then python lab.py (localhost:8765). For Maxwell GPU compile compare.cu using compatible CUDA Toolkit 12.9 and MSVC, nvcc -O3 -std=c++14 -arch=sm_52 compare.cu -o compare.exe. Next: independent RAF comparison and stochastic kinetics. No claim of new RAF theory or actual prebiotic chemistry.
