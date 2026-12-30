# A late question for a qubit bath

Consider a sequence of qubit inputs and outputs. The experimenter can keep references, prepare entangled inputs and adapt interventions. Error is the supremum of final trace distance (half trace norm) over such experiments. At a cut the simulator retains a quantum system of dimension at most d in each branch, together with unrestricted classical information. Fresh ancillas are allowed. Any systems entangled across time must be counted. Tensor bond dimension means the size of an internal index of a linear matrix product representation of the Choi operator, with each slot's input and output grouped together.

**Theorem.** Fix $`0\lt \varepsilon\lt 1/2`$. For all sufficiently large n there is a process of $`n+O_\varepsilon(\log n)`$ slots of bond dimension $`O_\varepsilon(n)`$. It can be implemented with n retained qubits. Every simulator within ε needs $`\log_2 d\ge n-O_\varepsilon(1)`$ immediately after the n writes. The family may depend on ε.

## A short menu of measurements

Set $`\alpha=1-2\varepsilon`$ and $`\delta=\alpha^2/2`$. Choose a constant power of two K with $`1/K\lt \alpha^2-\delta`$. Use K mutually unbiased n-qubit bases indexed by b. Each basis labels its $`D=2^n`$ vectors by n-bit words x so that each parity $`u\cdot x`$ modulo two is measured by a signed Pauli product $`P_{bu}`$, with eigenvalue $`(-1)^{u\cdot x}`$.

Here is the construction. Label Pauli shifts and signs by pairs of field elements $`(a,z)`$ in the field of order D. On labels y they shift by a and multiply by $`(-1)^{\mathrm{tr}(zy)}`$, where tr is the absolute field trace to the binary field. Choose global phases for Hermitian representatives. In binary coordinates these are tensor Paulis. The trace pairing is nondegenerate since the nonzero trace polynomial has degree below D and multiplication by any nonzero element is bijective. Commutation is governed by $`\mathrm{tr}(az'+a'z)`$. For each of K distinct slopes b use the commuting labels $`(a,ba)`$. Choose n binary-independent generators per slope and take all products. Their joint eigenprojectors are the products of n factors $`(I\pm P_i)/2`$. Only the identity term has nonzero trace, hence each projector has rank one. Distinct slopes share only the zero label, so the trace of two projectors from different bases is $`1/D`$.

Choose m masks, with m a power of two of order $`O_\varepsilon(n)`$ such that for each nonzero z

```math
\left|\frac1m\sum_{j=1}^m(-1)^{u_j\cdot z}\right|\le\delta.
```

Independent uniform masks suffice with positive probability since $`2D\exp(-m\delta^2/2)\lt 1`$ for large enough m by Hoeffding's bound and a union bound. Fix one such list. Repetition is allowed. The classical description can include all Km Pauli strings. No efficient mask search is assumed.

## The process and its linear representation

Swap n input qubits with fresh maximally mixed bath spins. Next read the binary address (b,j) one qubit per slot in the computational basis, returning a maximally mixed qubit each time. Measure $`P_{b u_j}`$ on the stored spins. On the final incoming probe apply Z for eigenvalue −1 and identity for +1. All stored registers are then discarded. This needs n coherent qubits between slots. The address may equivalently be swapped into additional bath spins to control the test unitarily before tracing them out.

Let $`\mathcal I`$ and $`\mathcal Z`$ denote the identity and Z-conjugation channels. The process is a sum of product maps. Every nonfinal slot returns a fixed mixed qubit. The first term traces every early input and applies $`(\mathcal I+\mathcal Z)/2`$ at the end. Each address contributes one more term with these factors:

* On the n writes contract each input with its single-site factor of the specified Pauli product, including any overall sign once.
* On the address slots contract each input with the projector onto the prescribed digit.
* Apply $`(\mathcal I-\mathcal Z)/2`$ to the final probe.

This expansion follows from the two spectral projectors of the requested observable. It holds as a linear identity on the full input space, including reference extensions and subsequent contraction against adaptive testers. Copying the term index along the chain gives bond dimension at most $`1+Km`$. Individual signed contractions need not be physical channels.

Continue to [A coherent memory lower bound](recovery.md). See the [sources and comparisons](../references/README.md).
