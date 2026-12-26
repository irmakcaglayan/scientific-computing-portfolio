# Experiment: CMS Dimuon Spectrum

> Status: Completed
>
> Date: 2026-12-26

## Video

[![Watch the video](https://i.ytimg.com/vi/yIN1eyZt0bo/maxresdefault.jpg)](https://youtu.be/yIN1eyZt0bo)

Turkish narration with English subtitles (1.5 minutes). The cover is an AI-generated illustration.


## Objective

Can invariant masses calculated from public CMS data show the known J/ψ, Υ and Z resonances and agree with the masses provided in the dataset?

This is an independent educational exercise. It is not a discovery or a precision mass measurement and it is not affiliated with or endorsed by CERN or CMS.

## Data

- Source: CERN Open Data record 700, 100,000 dimuon events from the 2010 CMS run [1]
- Data type: Experimental
- License: CC0 1.0
- Units: GeV (natural units)
- The record states that the data are not suitable for a full physics analysis.

## Method

The energies and momenta of the two muons are added and the invariant mass is calculated for each event:

M² = (E₁ + E₂)² − |p₁ + p₂|²

The J/ψ, Υ and Z are neutral, so their decays to two muons give opposite charges. Same-charge pairs are plotted separately as a background check.

## Reproduction

Tested with Python 3.12.16 on Ubuntu 24.04 (WSL2).

```bash
pip install -r requirements.txt
curl -L -o MuRun2010B.csv https://opendata.cern.ch/record/700/files/MuRun2010B.csv
python -m pytest -q
python validate.py
python plot_spectrum.py
```

## Results

The dataset has 63,946 opposite-charge and 36,054 same-charge pairs. The table compares the fullest histogram bin near each resonance with the Particle Data Group (PDG) mass [2-4].

| Particle | Fullest bin (GeV) | PDG mass (GeV) |
| --- | --- | --- |
| J/ψ | 3.08-3.10 | 3.0969 |
| Υ(1S) | 9.40-9.45 | 9.4604 |
| Z | 92-93 | 91.1879 |

A smaller peak near 3.7 GeV is consistent with the ψ(2S), which has a PDG mass of 3.6861 GeV [2].

![Dimuon mass spectrum](results/mass_spectrum.png)

## Validation

| Difference from the dataset mass | Value |
| --- | --- |
| Mean absolute error | 0.000260 GeV |
| Median absolute error | 0.000051 GeV |
| Maximum absolute error | 2.2915 GeV |
| Events above 0.01 GeV | 149 of 100,000 |

The largest error comes from an event with a 3384.43 GeV muon. The file stores six significant digits, so this energy is known only to about 0.005 GeV. The formula subtracts two values near 11.5 million GeV² to get a result between 100 and 200 GeV², which strongly amplifies the rounding error.

Two unit tests cover a case with a known answer and a real CMS event.

## Limitations

- The fullest bin is not a fitted mass. It depends on bin width, detector resolution, background and statistics.
- The Z bins between 89 and 93 GeV each hold only about 40 to 50 events, so random fluctuations decide which one is fullest.
- Event selection effects are not corrected.

## Learning outcomes

- The mass of a particle that is never seen directly can be reconstructed from the energy and momentum of its decay products.
- Comparing opposite-charge and same-charge pairs helps to separate resonances from background.
- A passing test does not prove that the code is correct. Changing a sign in the formula broke the real-event test but not the back-to-back test because its total momentum is zero.
- A correct formula can still give inaccurate results when it subtracts two large and nearly equal rounded numbers.


## References

1. T. McCauley (2014). Dimuon event information derived from the Run2010B public Mu dataset. CERN Open Data Portal. [DOI: 10.7483/OPENDATA.CMS.CB8H.MFFA](https://doi.org/10.7483/OPENDATA.CMS.CB8H.MFFA)
2. F. Takahashi et al. (Particle Data Group), Review of Particle Physics, Int. J. Mod. Phys. A 41, 2630011 (2026). [Charmonium summary table](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-c-cbar.pdf)
3. Particle Data Group (2026). [Bottomonium summary table](https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-b-bbar.pdf)
4. Particle Data Group (2026). [Gauge and Higgs boson summary table](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf)
