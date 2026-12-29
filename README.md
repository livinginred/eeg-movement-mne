\# EEG movement pipeline with MNE-Python



A reproducible EEG preprocessing and analysis pipeline built with

\[MNE-Python](https://mne.tools), exploring how self-directed hand

movement modulates sensorimotor EEG activity.



\## Question



How does actual left- vs right-hand movement change mu (8–13 Hz) and

beta (13–30 Hz) power over contralateral vs ipsilateral sensorimotor

cortex?



\## Data



\[PhysioNet EEG Motor Movement/Imagery Dataset](https://physionet.org/content/eegmmidb/1.0.0/),

runs 3, 7, 11 (motor execution, left vs right hand), loaded via

`mne.datasets.eegbci`. Raw data is downloaded by the code and not

stored in this repository.



\## Setup



```bash

conda env create -f environment.yml

conda activate eeg-movement-mne

python src/01\_explore\_raw.py

```



\## Pipeline (in progress)



\- \[x] Load and inspect raw EEG (subject 1: 64 channels, 160 Hz,

&#x20;     event counts T0 = 45, T1 = 23, T2 = 22)

\- \[ ] Filtering and re-referencing

\- \[ ] Bad-channel detection and ICA artifact removal

\- \[ ] Epoching around movement onset

\- \[ ] Time–frequency analysis and lateralization index



\## Background



Built as a portfolio project alongside my MSc in Biotechnology for

Neuroscience (University of Turin), where my thesis studied

movement-dependent modulation of multisensory integration with EEG.

