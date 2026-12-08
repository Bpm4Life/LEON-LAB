# CarPlay guidance on analog MFA

Target: monochrome instrument cluster 5F0920863A, P4708/MU1409. OEM navigation arrows and distance are observed on the reference cluster; phone guidance is not yet demonstrated on it.

Historical host experiments used a serialized event loop, connection/subscription epochs, bounded maneuver cache and an optional phone snapshot provider that yields to OEM navigation. Tested cases included disconnect, stale messages, recalculation, OEM takeover and provider failure. A host run reported 1,500,000 synthetic RGI frames, 20 h 50 min virtual time, a 24 MiB JVM heap limit and cache bound of 64 entries. These are historical host results, not live vehicle performance.

Remaining: target ASL lifecycle, real QNX/J9 verifier, native iAP2 session behavior, actual cluster rendering and independently verified recovery. Direct USB and wireless adapter paths need separate evidence. No deployable patch is included in this release.

Related projects (credit and comparison, not proof of compatibility):
- https://github.com/brisoleg/e-golf-mib2
- https://github.com/MacsInSpace/mib-cluster-map
- https://github.com/chefranov/mhi2-au37x-carplay
