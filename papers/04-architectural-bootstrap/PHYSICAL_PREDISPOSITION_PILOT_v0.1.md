# Physical Architectural Predisposition — pilot v0.1
2 December 2026. Prospective research companion to Paper 4; existing v1.0 preprint unchanged.

Hypothesis: independently specified physical constraints may change the frequency and accessibility of life-enabling chemical organization. This is not a literal subatomic blueprint or evidence for the inevitability of life. Physical constraints may favor or obstruct organization.

## Exploratory toy-model test
30 binary polymers of lengths 1–4; food {0,1}; 136 directed ligation/cleavage entries; ignore stoichiometric multiplicities. Catalyst eligibility: contains two-symbol reaction junction motif, except monomers match its first symbol (arbitrary). Sample eligible links independently at probability k/eligible count. k is expected catalysts per reaction (different from Paper 4's density units). 1,000 triplets per k; seed Python random.Random(f'20261202/predisposition/4/{k}'). Matched controls: globally permute catalyst identities within length; independently resample catalysts per reaction within length. Both preserve per-reaction length counts and the first preserves the multiset of degrees per length. Nonempty CAF incidence is identical by construction because initial food-catalyst counts are preserved. Full RAF means a nonempty maximal RAF entirely constructively accessible.

| k | RAF motif / permuted / row-shuffle | Full RAF motif / permuted / row-shuffle | CAF any (all arms) |
|---:|---|---|---:|
|0.25|147 / 97 / 88|54 / 63 / 60|67|
|0.5|483 / 378 / 393|51 / 71 / 66|135|
|1|978 / 977 / 979|3 / 32 / 30|280|
|2|999 / 999 / 999|88 / 244 / 234|451|
|4|1000 / 1000 / 1000|488 / 656 / 654|733|

Counts per 1,000. At k=2, motif vs permutation full accessibility paired discordances: 8 motif-only, 164 control-only. At k=4: 6 motif-only, 174 control-only. 15,000 Python/native C++ classifications agreed exactly; no CUDA device execution. Existing compare.cu engine can validate exported records on compatible CUDA hardware. GPU-only production sweeps not yet implemented. The motif rule is abstract, not derived from measured affinities, quantum chemistry, stoichiometry, or thermodynamics. These exploratory results motivate a distinction between closure and accessibility, not a biological probability estimate. The downloadable conversation ZIP Physical_Predisposition_Pilot_v0.1.zip includes code, per-trial data, instructions and checksums; this checkpoint does not contain that ZIP.

## Prior art
- Hordijk et al. (2011): template matching and autocatalysis, https://pmc.ncbi.nlm.nih.gov/articles/PMC3116177/
- England (2015): driven self-assembly, https://doi.org/10.1038/nnano.2015.250
- Wołos et al. (2020): predictive prebiotic networks and experimental validation, https://pubmed.ncbi.nlm.nih.gov/32973002/
- Automated exploration review (2021), https://pmc.ncbi.nlm.nih.gov/articles/PMC8624352/
- Structural thermodynamic constraints (2024), https://www.nature.com/articles/s42005-024-01704-8
- Thermodynamic consistency of autocatalytic cycles (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12067211/

## Next gate
Replicate on held-out seeds, alternative motif rules and network sizes. Use documented chemical reaction datasets, balanced stoichiometry, thermodynamically consistent reversible rates and explicit feed/energy reservoirs. Compare calibrated models with matched nulls; measure induction time, persistence, flux and failure. No claim that matter encodes a genome-like blueprint. Universal CPU mode remains mandatory; CUDA optional for large ensembles.
