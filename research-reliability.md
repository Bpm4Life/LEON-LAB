# Dataset integrity and fault tolerance

Historical offline ARM investigation exercised 27 SOUND/CONFIG scenarios. Observed behavior included default selection when an active record had an invalid checksum and a valid default was ready. An absent default could defer notification. Correct CRC with an incorrect record length could be selected but rejected downstream without a second fallback. Correct size and checksum alone did not prove semantic validity.

Boundaries: emulator hooks replace external services. Application-level fallback is not proof of atomic storage commit, power-loss tolerance, independent diagnostic access, correct DSP effects or physical recovery.

Recommended research evidence: input identity, checksum and length, exact firmware version, observed callback result, dependency/hook list and explicit untested boundaries. Keep personal backups local. No destructive fault injection on a vehicle.

The included CLI reports stored/computed CRC, length and content identity without modifying any input.
