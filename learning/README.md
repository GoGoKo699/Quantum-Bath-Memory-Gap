# A small tensor can describe a large quantum memory · learning route

Use John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018). Section references follow the [author’s 2018 manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Sections 2.2.2 and 3.1.2 explain the channel-state correspondence and ensemble decoding. Move a basis measurement to the reference half of an entangled state to compare all decoders on the same state. The menu of parities supplies the additional step from binary answers to word guessing.

The first 10 steps develop the background. The remaining 20 connect the proof to the experiment. Each step uses the preceding one unless a different starting point is indicated. Read the [model and theorem](../science/results.md) before the second phase.

## Background and preliminaries

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M01 | What travels through one slot? | Match qubit inputs and outputs. | §2.2 |
| M02 | How does a reference survive a write? | Trace out the returned mixed state. | §2.1.3 |
| M03 | What does a Choi operator encode? | Recover a map by contraction. | §2.2.2 |
| M04 | How can a binary observable encode a sign? | Subtract its two effects. | §2.3 |
| M05 | What do commuting Paulis share? | Identify joint eigenvectors. | [Theorem](../science/results.md) |
| M06 | How is a word assigned? | Read generator eigenvalues as bits. | [Theorem](../science/results.md) |
| M07 | Which questions are parities? | Multiply commuting generators. | [Theorem](../science/results.md) |
| M08 | Why compare two bases? | Interpret squared overlaps as guessing probabilities. | §3.1.2 |
| M09 | What costs quantum memory? | Separate classical branches from retained systems. | [Theorem](../science/results.md) |
| M10 | How does a tensor describe time? | Track the index connecting consecutive slots. | [Theorem](../science/results.md) |

## Narrative and innovation

| ID | Question | Connection and goal | Source |
|---|---|---|---|
| M11 | What makes a question late? | Delay the address until every write is complete. | [Theorem](../science/results.md) |
| M12 | Why choose several slopes? | Exclude common nonidentity labels. | [Theorem](../science/results.md) |
| M13 | Why are eigenspaces one-dimensional? | Trace the projector expansion. | [Theorem](../science/results.md) |
| M14 | How do projectors establish unbiasedness? | Multiply the two expansions. | [Theorem](../science/results.md) |
| M15 | How many questions suffice? | Union bound over word differences. | [Theorem](../science/results.md) |
| M16 | How does a probe return the answer? | Convert phase to an X outcome. | [Theorem](../science/results.md) |
| M17 | Where does the low bond come from? | Separate the address-independent term. | [Theorem](../science/results.md) |
| M18 | Why can linear simulation cheat? | Inspect the signed product factors. | [Theorem](../science/results.md) |
| M19 | Which input tests accuracy? | Present an eigenword and ask its parity. | [Proof](../science/recovery.md) |
| M20 | What is the trace norm witness? | Evaluate bias against a bounded decoder. | [Proof](../science/recovery.md) |
| M21 | How does whitening help? | Bound sign correlations by weighted squares. | [Proof](../science/recovery.md) |
| M22 | Which distribution emerges? | Identify the pretty-good effects. | [Proof](../science/recovery.md) |
| M23 | Why guess more than one bit? | Bound the probability of a wrong word by masking. | [Proof](../science/recovery.md) |
| M24 | How do flags enter? | Decompose the measurement branch by branch. | [Proof](../science/recovery.md) |
| M25 | What removes dependence on b? | Defer remote preparation. | [Proof](../science/recovery.md) |
| M26 | Why are bases conjugated? | Transpose one half of a maximally entangled state. | [Proof](../science/recovery.md) |
| M27 | What limits test overlap? | Sum the POVMs using unbiasedness. | [Proof](../science/recovery.md) |
| M28 | How does dimension appear? | Bound the block Gram operator. | [Proof](../science/recovery.md) |
| M29 | When would classical records suffice? | Remove the basis choice. | [Proof](../science/recovery.md) |
| M30 | Why can a low-bond bath resist compression? | Compare linear prediction with causal implementation. | [Proof](../science/recovery.md) |

Compare the [literature](../references/README.md) with the [finite checks](../verification/README.md).
