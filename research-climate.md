# Climatronic and BAP compatibility

Reference J255: 5F0 907 044 H, SW 0911. In the reference retrofit, temperature and AUTO remain visible but manual fan and distribution controls are absent.

Disablement of an unavailable BAP slave removed one missing-message diagnostic on the reference setup, but did not restore the controls. This is not a fix. Static inspection identified independent capability gates for interface visibility and separate fan/distribution events. Active runtime capability values and the native controller mapping remain unverified.

The prior conclusion that controller replacement was definitely necessary has been withdrawn. Capture read-only runtime capability evidence before diagnosing compatibility. This repository contains no climate coding or flashing instructions.
