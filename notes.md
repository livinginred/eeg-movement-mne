\# Session notes



\## Session 1 — 29 Dec 2026

* Worked: fresh conda environment; loaded subject 1 (runs 3, 7, 11),

&#x20; 64 channels at 160 Hz, event counts T0 = 45, T1 = 23, T2 = 22;

&#x20; saved raw EEG and sensor-layout figures.

* Learned: use Anaconda PowerShell for this project (conda activation

&#x20; silently fails in Windows' own terminal); set MNE's browser backend

&#x20; to matplotlib when saving raw plots to files.

* Next: filtering (1–40 Hz), average re-reference, PSD before/after.



\## Session 2 - 1 Jan 2027

* Worked: wrote my own load\_subject() function, PSD before/after; 1-40 Hz filter + average reference; switched from notepad to vs code.



* Learned: functions take parameters and return values; average reference lowers overall power by removing the common component.
* Next: bad channels + ICA (python: loops and conditionals)







