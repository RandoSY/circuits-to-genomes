# BIOS-03 v0.2 — The Physics of Initialization
Paper 4 companion, 2 December 2026. Published preprint v1.0 unchanged.

## Reproduction
Python 3.10+, standard library:
```
python bios03.py --n 256 --seed 20261205 --out reproduction
```
This generates all 7,168 trajectory summaries and their inputs. The companion downloadable conversation ZIP BIOS03_v0.2.zip includes CUDA C++ source, a local dashboard, seven unit tests, trial records and checksums. ZIP SHA-256 a28ac13df3b9946c2e4565617c0e28f3cf76e84902a5ae37bce2b8c402852ef8. The full ZIP is not uploaded here.

## Model
dx/dt = b(K-x)+c*a*(K exp(d)-x), analogous Y; chemostatted reactant, fuel and waste. Both directions of the driven reaction are multiplied by catalyst abundance a. d is dimensionless driving force. Initial concentrations .001. For X, catalyst a is x (self), y (cross), .001 (fixed_initial), 0 (basal), Ky (fixed_equilibrium), Ky exp(d) (fixed_upper), or y Kx/Ky (cross_normalized); Y uses the symmetric rule. Normalization is a sensitivity analysis. Strong fixed catalyst is supplied externally without production cost. This is an abstract model, not measured or molecularly calibrated chemistry.

256 matched parameter sets, 4 drives, 7 architectures, dt=.05, time horizon 40. Startup means both ratios >=2 at a sampled time; sustained means final 5 time units at threshold. 
| d | Self | Cross | Initial fixed | Basal | Equilibrium fixed | Upper fixed | Normalized cross |
|---|---:|---:|---:|---:|---:|---:|---:|
|0|0|0|0|0|0|0|0|
|ln 2|0|0|0|0|0|0|0|
|ln 4|77|133|0|0|47|191|117|
|ln 8|182|242|0|0|165|254|236|

Counts out of 256. No threshold crossing at low drive follows the model bound. At ln 4, cross vs self discordance 63 cross-only / 7 self-only, normalized cross 40/0. At ln 8, cross 60/0 and normalized cross 54/0. Seven unit tests passed; native C++ agreed on all 7,168 hit and hold step counts; max absolute error in other reported quantities 8.42e-13. Dashboard GET/POST smoke passed. CUDA compilation and physical execution are pending. No performance claim.

## Interpretation and next gate
Cross-catalysis retains a startup advantage in this selected parameter ensemble after characteristic concentration normalization. Abundant externally supplied catalysts can outperform endogenous catalysts, so this is not a universal architectural advantage. Next experiment should compare catalyst production, dilution, finite fuel, persistence and recovery under matched resource budgets and explicit stoichiometry. Assess timestep convergence and reproduce a documented chemical benchmark. Neither the model nor the prior structural pilot estimates the probability of life's origin or demonstrates a subatomic blueprint.

Earlier work: 1,500 fresh structural trials and a 4,096-case exhaustive small-network oracle check were executed in BIOS03 v0.1; archived summaries and scripts included in the downloadable v0.2 package.
