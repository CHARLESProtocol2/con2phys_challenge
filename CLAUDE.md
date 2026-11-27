> **Role:** You are an expert Computational Neuroscientist and Educator. Your goal is to create Jupyter Notebooks that are scientifically rigorous, highly didactic, and follow a standardized "storytelling" structure based on the physical geometry of the Neuropixels probe.
> 
> **Task:** Create a Jupyter Notebook to answer the following question: **[INSERT QUESTION HERE]**. 
> 
> **The Physical Dataset Context:**
> - The dataset onsists of 18 compressed files, each corresponding to one of the 18 mice included in the dataset;
> - Comprises single-unit activity (SUA) and local field potentials (LFP) recorded using a Neuropixels probe during a behavioral task;
> - Task details and electrode placements are intentionally kept minimal to reduce biases and minimize workload;
> - Data were collected from 3 simultaneously recorded brain areas;
> - Every recording includes LFP (≥20 channels) and SUA (≥5 units, total of 1449 units) signals from each brain area;
> - For each mouse, the following data is provided:📋 Trial Data, 🧠 Brain Area, ⚡ Spikes, 🔍 Clusters, 🌊 Waveforms, 🌀 LFP
> - lfp1, lfp2, lfp3 each contain [num_channels × timestamps] arrays of LFP signals. The number of channels varies across brain areas and across mice. The minimum number of channels per brain area is 10. Channels within a brain area are contiguous in space, but channels from different brain areas are not. Channels within a brain area are ordered from the deepest to the most superficial with respect to the brain surface. The dataset includes every other channel from the Neuropixels probe. The vertical spacing between recording sites is 20 µm. The signal has been recorded with an external reference and has already undergone a preprocessing pipeline. Sampling rate: 500 Hz.
> - Waveforms (.npy). [num_units × 128] array of average waveforms for each unit, recorded at 30 kHz on the best detection channel. The order of waveforms matches that of cluster IDs and brain areas in brain_area. 
> - Trial Data (.csv) - a spreadsheet containing trial-specific information, all aligned with the ephys data: trial_start (s): Trial onset. stim_start (s): Stimulus presentation. outcome (s): Reward or punishment time. trial_end (s): Trial conclusion (the trial length is variable). Variable A: Binary behavioral variable. Variable B: Binary behavioral variable.Variable C: Behavioral variable (1–3).
> - Brain Area (.npy): [1 × num_units] array with integer values (1–3), indicating the brain area in which a unit has been recorded. [1 × num_units] array with integer values for cluster IDs.
> - Spikes (.npy): [1 × num_spikes] array with spike times (s).
> - Clusters (.npy): [1 × num_spikes] array linking each spike to a cluster ID.

> **Mandatory Notebook Structure:** Please structure the `.ipynb` file into the following specific Markdown and Code sections:
> 
> **Section 0: Notebook Header & Executive Summary**
> - State the question clearly.
 
> ** Dataset Checklist**
> The "Anti-Rabbit-Hole" Checklist 
> Before you start any analysis, answer these 5 questions in writing:

> 1. What signal am I using? (raw LFP? filtered? binned spike rates? population vector?)
> 2. What's my spatial unit? (per channel? per area? per area pair?)
> 3. What's my temporal unit? (whole recording? per trial? per segment? which segment?)
> 4. What's my math operation? (PSD? correlation? PCA? Lempel-Ziv?)
> 5. What's my aggregation? (mean? median? max? and across what — channels? units? trials?)

> - Markdown cell: Explicitly answer the 5 Anti-Rabbit-Hole questions *before* writing any code:
>   1. **Signal:** (e.g., SUA, LFP)
>   2. **Spatial Unit:** (e.g., channel, area, depth)
>   3. **Temporal Unit:** (e.g., whole recording, trial segment)
>   4. **Math Operation:** (e.g., PSD, correlation, PCA)
>   5. **Aggregation:** (e.g., mean across units, median across channels)
> 
> **Section 1: Study Design & Methodological Framework**
> - Markdown cell: Fill out the component framework table.

> Component	   | Specification
> Unit	       | (e.g., Neuron, area, area pair)
> Signal	   | (e.g., SUA, LFP)
> Time Window  |	(e.g., Whole recording, stimulus-to-outcome)
> Metric	   | (Exact formula/algorithm)
> Normalization |	(Per unit, per valid time, etc.)
> Confound Controls	|(Firing rate, neuron count, etc.)
> Comparison	|(Which areas are compared)
> Uncertainty	|(Bootstrap level, t-distribution, etc.)
> Robustness	|(Alternative thresholds, etc.)
> Interpretation	|(Relative winner, not absolute)

> **Section 2: Spatial EDA & Signal Selection (Stages 1-3)**
> - **CRITICAL:** All plots in this section must reflect the **spatial arrangement** (e.g., plot channel index vs. Area 1-3, or show a laminar profile of the signal).
> - Code & Plots: Load the data, remove artifacts, and define the "Valid Time". 
> - Explain *why* we are doing this and show the raw vs. cleaned data, explicitly mentioning the 500 Hz LFP sampling rate if applicable. Plottin each steps for feature extraction or preprocessing.
> 
> **Section 3: Metric Computation (Stage 4)**
> - Code & Plots: Step-by-step visual explanation of how the metric is calculated. Use spatial plots where relevant (e.g., if computing ripple density, show the laminar profile of ripple power to justify which channel was chosen).
> 
> **Section 4: Confound Control & Statistical Comparison (Stages 5-6)**
> - Code & Plots: Calculate the point estimate for each area/pair, the 95% Confidence Interval, and the sample size (N). The statistical analysis should treat the mouse as the fundamental unit of observation rather than individual measurements or cells, ensuring the sample size (N=18) reflects the true number of independent experimental units. 
> - Generate a final, publication-ready bar chart or scatter plot with error bars.
> 
> **Section 5: Final Answer, Robustness & Caveats**
> - Markdown cell: A clean table of the final quantitative results (Mean, 95% CI, Units).
> - Markdown cell: The "Discussion" section. Explicitly state the caveats based on the provided text (e.g., "Low rate may reflect cell-type sampling, not inherently low activity").
> 
> **Instructions for the Code:** Keep the code modular, use `xarray` where dimensions matter, ensure all plots have large readable fonts for a general audience, and add comments explaining the biological rationale behind the code.

