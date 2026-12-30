# A small tensor can describe a large quantum memory

A laboratory hands a device n qubits, followed by a short question about them. The device returns one answer on a final probe. How much of the original quantum information must it keep?

**For any fixed error tolerance below one half, there is a family that needs all but a constant number of the n qubits, even with unlimited classical records.** Yet a tensor network describing the entire experiment has bond dimension only linear in n.

| Resource | Cost for this family |
|---|---|
| Address delivered after the writes | O(log n) qubits |
| Exact linear tensor representation | O(n) bond dimension |
| Exact physical implementation | n retained qubits suffice |
| Physical simulation at fixed operational error | At least n−O(1) retained qubits |

The trick is to offer many possible parity questions in several incompatible bases. If a simulator could answer any chosen parity, it would also carry enough information to guess a whole basis word with appreciable probability. Classical storage fails because the basis itself arrives late.

## Read and reproduce

[Model and theorem](science/results.md) · [A coherent memory lower bound](science/recovery.md) · [Related work](references/README.md) · [30 milestones](learning/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root. It tests parity recovery with the full three-bit mask list and the overlap bound for three mutually unbiased bases. See [verification](verification/README.md) for requirements.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
