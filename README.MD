# con2phys Challenge: one notebook per question

This repository has the analyses behind our answers to the con2phys challenge questionnaire. Each question has **its own Jupyter notebook**. Each notebook shows the steps from the raw data to the final answer, so you can see how we got there.

We did this challenge **as a learning exercise**. We kept the methods simple on purpose. Our goal was to understand the signals we were working with (spikes, waveforms, LFP) and to find the set of steps that gives a sound answer. 

---

## The dataset

- 18 mice, recorded with Neuropixels probes during a behavioral task.
- 3 brain areas recorded at the same time (labeled only as Area 1, 2 and 3).
- For each mouse we have:
  - `spikes.npy` and `clusters.npy`: spike times (s) and the cluster ID of each spike.
  - `brain_area.npy`: the area (1–3) of each unit.
  - `waveforms.npy`: the average waveform of each unit (128 samples at 30 kHz).
  - `lfp_1.npy`, `lfp_2.npy`, `lfp_3.npy`: LFP per area, as [channels × time] at 500 Hz. Channels are ordered from deepest to most superficial, with 20 µm between sites.
  - `trial_data.csv`: `trial_start`, `stim_start`, `outcome`, `trial_end` and the behavioral variables A, B and C.

The data is **not included** in this repository. To run the notebooks, put it at `data/<mouse_id>/...` (folders `1` to `18`). `update_data.py` extracts the provided `py-files.zip` into that layout.

---

## How every notebook is structured

All notebooks follow the same template. It is defined in [CLAUDE.md](CLAUDE.md), the instruction file we used with Claude (an AI assistant) to write the notebooks. We used a fixed format so the notebooks are easy to compare, and so each analysis starts with the decisions written down before any code is run.

| Section | What it contains |
|---|---|
| **1. Study design** | A table that sets the unit, signal, time window, metric, normalization, confound controls, comparison, uncertainty estimate and robustness checks. |
| **2. Spatial EDA & signal selection** | Loading the data, removing artifacts, defining the valid time. The plots follow the probe geometry (channel depth per area), so you can see what the signal looks like before and after cleaning. |
| **3. Metric computation** | The metric built step by step, with a plot for each step. |
| **4. Statistics** | The estimate per area (or area pair) with a 95 % CI. **The mouse is the unit of observation (N = 18)**, not the neuron or the channel. Includes a final summary figure. |
| **5. Answer & caveats** | A results table, robustness checks, and what the result does *not* tell us. |

---

## Questions and notebooks

| # | Question | Notebook | Signal | Core method (kept simple) |
|---|---|---|---|---|
| Q1 | Which area has the lowest firing rate? | [q1_firing_rate.ipynb](q1_firing_rate.ipynb) | Spikes | Spike count / valid recording time per unit, median per area |
| Q2 | Which area has the highest broadband LFP power (1–100 Hz)? | [q2_full_18mice.ipynb](q2_full_18mice.ipynb) | LFP | Welch PSD per channel, integrated 1–100 Hz |
| Q3 | Which area has the highest density of ripples? | [q3_ripple_density.ipynb](q3_ripple_density.ipynb) | LFP | 100–240 Hz band-pass → Hilbert envelope → threshold → events per minute |
| Q4 | Where are pairwise spike-train interactions strongest (100 ms)? | [q4_pairwise_interactions.ipynb](q4_pairwise_interactions.ipynb) | Spikes | Cross-correlograms within ±100 ms, minus a jittered baseline that removes slow co-fluctuations in rate |
| Q5 | Which area pair has the strongest undirected connectivity? | [q5_undirected_functional_connectivity.ipynb](q5_undirected_functional_connectivity.ipynb) | LFP | Magnitude-squared coherence between areas |
| Q6 | Which area pair has the strongest directed connectivity? | [q6_directed_functional_connectivity.ipynb](q6_directed_functional_connectivity.ipynb) | LFP | Granger causality (does the past of A predict B?) |
| Q7 | Which area has the most putative fast-spiking interneurons? | [q7_fast_spiking_interneurons.ipynb](q7_fast_spiking_interneurons.ipynb) | Waveforms | Trough-to-peak width < 0.45 ms → narrow-spiking unit |
| Q8 | Where are spikes most phase-locked to the local 4–10 Hz LFP? | [q8_theta_phase_locking.ipynb](q8_theta_phase_locking.ipynb) | Spikes + LFP | Hilbert phase at each spike → pairwise phase consistency (PPC) |
| Q9 | Which area has the highest E/I ratio? | [q9_excitation_inhibition_ratio.ipynb](q9_excitation_inhibition_ratio.ipynb) · [q9_EI_aperiodic_exponent.ipynb](q9_EI_aperiodic_exponent.ipynb) | Waveforms / LFP | Two approaches: broad vs. narrow spikes (unit-based) and the aperiodic 1/f exponent of the LFP spectrum (signal-based) |
| Q10 | Which area has the shortest intrinsic timescale? | [q10_intrinsic_timescale.ipynb](q10_intrinsic_timescale.ipynb) | Spikes | Autocorrelation of pre-stimulus spike counts across trials, exponential fit (Murray et al., 2014) |
| Q11 | Which area carries the most information about variable A? | [q11_variable_A_information.ipynb](q11_variable_A_information.ipynb) | Spikes | Cross-validated LDA decoding in a sliding window |
| Q12 | In which trial segment is variable C best decoded? | [q12_variable_C_segment_decoding.ipynb](q12_variable_C_segment_decoding.ipynb) | Spikes | Cross-validated LDA decoding per segment |
| Q13 | Where is the dimensionality of activity highest? | [q13_dimensionality.ipynb](q13_dimensionality.ipynb) | Spikes | PCA → participation ratio |
| Q14 | Where is modularity lowest? | [q14_modularity.ipynb](q14_modularity.ipynb) | Spikes | Correlation graph → Louvain communities → Newman modularity Q |
| Q15 | Where is the neural signal most complex? | [q15_lzc_complexity.ipynb](q15_lzc_complexity.ipynb) | LFP | Binarized LFP → normalized Lempel–Ziv complexity |

The final answer to each question is in **Section 5** of its notebook.

---

## Running the notebooks

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    |    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Developed with Python 3.11. Some notebooks write intermediate results to a `qN_cache/` folder so that later runs are faster. Deleting the folder makes the notebook compute everything again.

---

## Caveats that apply to every question

- **Anonymous areas.** We do not know which brain regions Areas 1–3 are. Differences may come from which cell types and layers the probe happened to sample, not from how the regions work.
- **Relative answers.** We only rank the three areas against each other. We do not claim that an area's value is "high" or "low" in absolute terms.
- **AI-assisted.** The notebooks were written together with Claude, following [CLAUDE.md](CLAUDE.md). We checked the methods and results ourselves.
