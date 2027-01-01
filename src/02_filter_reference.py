"""Session 2: filter, re-reference, and compare PSD before/after."""


import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

import mne
from mne.datasets import eegbci

def load_subject(subject, runs):
	""" Load one subject's motor-execution runs as a single Raw object. """
	raw_fnames = eegbci.load_data(subject, runs)
	raws = [mne.io.read_raw_edf(fname,preload=True) for fname in raw_fnames]
	raw = mne.concatenate_raws(raws)
	eegbci.standardize(raw)
	montage = mne.channels.make_standard_montage('colin27_1005')
	raw.set_montage(montage)
	return raw

raw = load_subject(1, [3, 7, 11])
print(raw)
print(len(raw.ch_names), raw.info['sfreq'])

psd_before = raw.compute_psd(fmin=0.5, fmax=60)
data_before, freqs = psd_before.get_data(return_freqs=True)
print(data_before.shape, freqs[0], freqs[-1])


raw_filt = raw.copy().filter(l_freq=1, h_freq=40)
raw_filt.set_eeg_reference("average", projection=False)

psd_after = raw_filt.compute_psd(fmin=0.5, fmax=60)
data_after, freqs_after = psd_after.get_data(return_freqs=True)
print(data_after.shape, freqs_after[0], freqs_after[-1])

Path('figures').mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(8,5))
ax.plot(freqs, 10 * np.log10(data_before.mean(axis=0)), label = 'Before')
ax.plot(
	freqs_after,
	10 * np.log10(data_after.mean(axis=0)),
	label = 'After 1-40 Hz + average reference',
)

ax.axvline(1, color='gray', linestyle= "--", linewidth=1)
ax.axvline(40, color='gray', linestyle= "--", linewidth=1)
ax.set_xlabel('Frequency (Hz)')
ax.set_ylabel('Power Spectral Density (dB)')
ax.set_title('Subject 1 PSD Before and After Filtering')
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig('figures/psd_before_after_subject_1.png', dpi=150)
print("Saved figure to figures/psd_before_after_subject_1.png")