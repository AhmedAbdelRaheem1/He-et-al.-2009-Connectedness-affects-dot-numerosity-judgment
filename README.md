# Connectedness Affects Dot Numerosity Judgment (He et al., 2009 — E1)

Python/Expyriment replication of **Experiment 1** from He, Zhang, Zhou, & Chen (2009), *Connectedness affects dot numerosity judgment: Implications for configural processing* (*Psychonomic Bulletin & Review*, 16(3), 509–517). Stimuli are generated procedurally at runtime (no external stimulus files required).

## Setup
```bash
pip install expyriment matplotlib
```

## Run
- **Experiment:** `python src/main.py` *(settings in `src/config.py`; logs saved to `data/`)*
- **Plot results:** `python src/analysis/plot_results.py` *(saves plot to `results/results_plot.png`)*

## Structure
- `src/main.py`, `src/config.py` — Experiment logic and parameters
- `src/analysis/plot_results.py` — PSE curve plotting
- `data/`, `results/` — Participant logs and output figure
- `docs/` — Paper and notes
