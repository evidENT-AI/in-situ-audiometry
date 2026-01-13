# TODO - In-Situ Audiometry Analysis

Items required to complete the manuscript pilot data section and prepare for Stage 2.

## Data Preparation

### Pilot Data Entry (OneDrive)

Location: `.../ahead/data/pilot/`

- [ ] Fill in manual PTA audiograms (18 files)
  - [ ] pilot-001/manual/session-1/manual_audiogram.csv
  - [ ] pilot-001/manual/session-2/manual_audiogram.csv
  - [ ] pilot-002/manual/session-1/manual_audiogram.csv
  - [ ] pilot-002/manual/session-2/manual_audiogram.csv
  - [ ] pilot-003/manual/session-1/manual_audiogram.csv
  - [ ] pilot-003/manual/session-2/manual_audiogram.csv
  - [ ] pilot-004/manual/session-1/manual_audiogram.csv
  - [ ] pilot-004/manual/session-2/manual_audiogram.csv
  - [ ] pilot-005/manual/session-1/manual_audiogram.csv
  - [ ] pilot-005/manual/session-2/manual_audiogram.csv
  - [ ] pilot-006/manual/session-1/manual_audiogram.csv
  - [ ] pilot-006/manual/session-2/manual_audiogram.csv
  - [ ] pilot-007/manual/session-1/manual_audiogram.csv
  - [ ] pilot-007/manual/session-2/manual_audiogram.csv
  - [ ] pilot-008/manual/session-1/manual_audiogram.csv
  - [ ] pilot-008/manual/session-2/manual_audiogram.csv
  - [ ] pilot-009/manual/session-1/manual_audiogram.csv
  - [ ] pilot-009/manual/session-2/manual_audiogram.csv

- [ ] Recover lost Bayesian S2 data (2 files)
  - [ ] pilot-005/bayes/session-2/bayesian_pta_audiogram_recovered.csv
  - [ ] pilot-006/bayes/session-2/bayesian_pta_audiogram_recovered.csv

### Data Aggregation

- [ ] Create script to aggregate all pilot data into single CSVs
  - [ ] `pilot_bayes_audiograms.csv` - all Bayesian thresholds
  - [ ] `pilot_bayes_trials.csv` - all Bayesian trial counts
  - [ ] `pilot_manual_audiograms.csv` - all manual PTA thresholds
  - [ ] `pilot_metadata.csv` - participant info (anonymized)

### OSF Upload

- [ ] Create OSF project for data hosting
- [ ] Anonymize participant data (remove dates, NHS numbers)
- [ ] Upload aggregated CSV files
- [ ] Update `data/download_data.py` with OSF project ID
- [ ] Add checksums for data integrity verification

## Analysis Implementation

### Core Analysis Scripts

- [ ] Implement `analysis/phenotype_matching.py`
  - [ ] Load participant data function
  - [ ] PTA calculation
  - [ ] Psychometric slope estimation from trials
  - [ ] Phenotype matching algorithm
  - [ ] Export matched phenotypes

- [ ] Implement `analysis/h1_efficiency.py`
  - [ ] Load trial count data
  - [ ] Aggregate analysis (paired t-test)
  - [ ] Per-frequency analysis
  - [ ] Effect size calculation
  - [ ] Export results

- [ ] Implement `analysis/h2_reliability.py`
  - [ ] Load test-retest threshold data
  - [ ] Absolute difference analysis
  - [ ] ICC calculation
  - [ ] Bland-Altman analysis
  - [ ] Export results

- [ ] Implement `analysis/h3_validation.py`
  - [ ] Load simulation predictions from in-silico-audiometry
  - [ ] Per-phenotype comparison
  - [ ] Correlation analysis
  - [ ] Export results

### Comparison Scripts

- [ ] Implement `comparison/silico_vs_situ.py`
  - [ ] Load results from both repositories
  - [ ] Generate comparison figures
  - [ ] Statistical summary table

## Figures for Manuscript

### Pilot Data Figures

- [ ] Figure: Pilot participant audiograms (Bayesian vs Manual overlay)
- [ ] Figure: Trial count comparison (Bayesian vs Manual)
- [ ] Figure: Test-retest scatter plot

### Main Analysis Figures (for Stage 2)

- [ ] Figure: Efficiency comparison by phenotype
- [ ] Figure: Reliability comparison (ICC bar chart)
- [ ] Figure: Predicted vs Observed efficiency (scatter)
- [ ] Figure: Phenotype distribution of participants

## Manuscript Integration

### Pilot Data Section

- [ ] Calculate summary statistics for pilot (n=9)
  - [ ] Mean trial counts (Bayesian vs Manual)
  - [ ] Mean test-retest difference
  - [ ] Preliminary effect sizes

- [ ] Write pilot results paragraph
- [ ] Insert pilot figures into manuscript

### Methods Updates

- [ ] Confirm final analysis pipeline matches pre-registration
- [ ] Document any deviations from original plan
- [ ] Update sample size if needed based on pilot

## In-Silico Integration

### Simulation Updates (in-silico-audiometry repo)

- [ ] Run full simulation with n=2,200 listeners across 11 phenotypes
- [ ] Export simulation predictions in format for h3_validation.py
- [ ] Extract effect sizes for manuscript (X trials, Y dB)
- [ ] Generate publication-quality simulation figures

### Cross-Repository

- [ ] Ensure consistent phenotype definitions between repos
- [ ] Create shared constants file or submodule
- [ ] Test import of simulation results into in-situ analysis

## Pre-Registration

- [ ] Finalize analysis plan
- [ ] Register protocol on OSF after Stage 1 acceptance
- [ ] Link OSF registration to both GitHub repos

---

## Quick Reference: File Locations

| Item | Location |
|------|----------|
| Working pilot data | OneDrive: `.../ahead/data/pilot/` |
| Analysis scripts | GitHub: `in-situ-audiometry/analysis/` |
| Simulation code | GitHub: `in-silico-audiometry/` |
| Manuscript | OneDrive: `.../bayesian_pta/manuscript/rsos/main.tex` |
| Data (final) | OSF: [TBD] |

---

*Last updated: 13 January 2026*
