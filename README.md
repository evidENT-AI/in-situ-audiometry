# in-situ-audiometry

Analysis scripts for human validation of Bayesian pure-tone audiometry. Companion to in-silico-audiometry. Data available on OSF.

## Overview

This repository contains analysis scripts for validating Bayesian adaptive audiometry against modified Hughson-Westlake (mHW) in human participants. This is the **in-situ** companion to [in-silico-audiometry](https://github.com/evidENT-AI/in-silico-audiometry), which contains the simulation framework.

## Study Design

- **n = 60** participants (target)
- **Within-subjects** comparison: Bayesian vs mHW
- **Test-retest**: 2 sessions per participant
- **Ethics**: UCL Research Ethics Committee, Ref: 0213 (May 2025)

## Hypotheses

- **H1 (Efficiency)**: Bayesian procedure requires fewer trials than mHW
- **H2 (Reliability)**: Bayesian procedure shows superior test-retest reliability
- **H3 (Validation)**: Predicted efficiency gains from simulations match observed gains within phenotype

## Repository Structure

```
in-situ-audiometry/
├── data/
│   ├── .gitkeep
│   └── download_data.py    # Downloads anonymized data from OSF
├── analysis/
│   ├── phenotype_matching.py   # Match participants to simulated phenotypes
│   ├── h1_efficiency.py        # Trial count comparisons
│   ├── h2_reliability.py       # Test-retest analysis
│   └── h3_validation.py        # In-silico vs in-situ comparison
├── comparison/
│   └── silico_vs_situ.py       # Cross-repository analysis
├── figures/                    # Generated figures for manuscript
├── environment.yml
└── CLAUDE.md
```

## Data Access

Raw data is hosted on OSF for reproducibility and GDPR compliance. To download:

```bash
python data/download_data.py
```

**OSF Project**: [TODO: Add OSF link after upload]

## Setup

```bash
conda env create -f environment.yml
conda activate in_situ_pta
```

## Related Repositories

- [in-silico-audiometry](https://github.com/evidENT-AI/in-silico-audiometry): Simulation framework for Bayesian audiometry

## License

MIT License - see LICENSE file.
