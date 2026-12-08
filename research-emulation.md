# ARM / QNX emulation

Historical experiments used static disassembly and real stock ARM instructions in a hooked emulator, plus host Java tests with mocked interfaces. These are distinct evidence levels.

Phase 4 research reached a minimal QEMU ARM/QNX boot and stock shell/loader boundary; the stock J9 launcher stopped before JNI_CreateJavaVM. No target JVM verifier or full infotainment stack boot was demonstrated. Host Java results cannot be promoted to target compatibility.

Future reproducibility work: publish original harness adapters, synthetic fixtures, dependency versions and explicit hook boundaries, while requiring researchers to supply any proprietary inputs locally.
