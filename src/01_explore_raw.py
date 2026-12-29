"""Session 1: load one subject's motor-execution EEG and look at it."""
import matplotlib
matplotlib.use("Agg")  # save figures to files, no pop-up windows

from pathlib import Path

import mne
from mne.datasets import eegbci

SUBJECT = 1
RUNS = [3, 7, 11]  # motor execution: left vs right hand

Path("figures").mkdir(exist_ok=True)

raw_fnames = eegbci.load_data(SUBJECT, RUNS)
raws = [mne.io.read_raw_edf(f, preload=True) for f in raw_fnames]
raw = mne.concatenate_raws(raws)
eegbci.standardize(raw)  # clean channel names to standard 10-10 labels
raw.set_montage(mne.channels.make_standard_montage("colin27_1005"))

print(raw.info)
print("Channels:", raw.ch_names[:10], "... total", len(raw.ch_names))
print("Sampling rate:", raw.info["sfreq"], "Hz")

events, event_id = mne.events_from_annotations(raw)
print("Event counts:", {k: int((events[:, 2] == v).sum())
                         for k, v in event_id.items()})

mne.viz.set_browser_backend("matplotlib")
fig = raw.plot(duration=10, n_channels=20, show=False)
fig.savefig("figures/raw_10s_subject01.png", dpi=150)

fig = raw.plot_sensors(show_names=False, show=False)
fig.savefig("figures/sensor_layout.png", dpi=150)
print("Saved figures to figures/")