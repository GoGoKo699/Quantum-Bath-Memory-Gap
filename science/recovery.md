# A coherent memory lower bound

Ignore the early outputs. Write a uniformly chosen basis vector $`|b,x\rangle`$, then ask for (b,j) and test the final probe with input and readout in the X basis. The ideal answer is deterministic. In a simulator the post-write state $`\sigma_x`$ for this fixed b includes every classical flag. Its later binary decision has error at most ε. With $`\chi_j(x)=(-1)^{u_j\cdot x}`$ put

```math
\rho=D^{-1}\sum_x\sigma_x,\qquad
B_j=D^{-1}\sum_x\chi_j(x)\sigma_x .
```

The decoder's signed observable has norm at most one, so $`\|B_j\|_1\ge\alpha`$. Use inverses on the support of ρ. Schatten Hölder applied to the middle factor $`\rho^{-1/4}B_j\rho^{-1/4}`$ between two copies of $`\rho^{1/4}`$ gives

```math
\alpha^2\le\mathrm{Tr}(B_j\rho^{-1/2}B_j\rho^{-1/2}).
```

## Guessing the whole word

On expansion, the right side is an average of $`\chi_j(x)\chi_j(y)`$ with nonnegative weights

```math
p_{xy}=D^{-2}\mathrm{Tr}(\sigma_x\rho^{-1/2}\sigma_y\rho^{-1/2}).
```

They sum to one. This is the joint law of the input and a pretty-good measurement guess, since $`D^{-1}\rho^{-1/2}\sigma_y\rho^{-1/2}`$ gives its effects. Average over j. Off-diagonal signs have mean at most δ. Consequently the full-word success P in every basis satisfies

```math
P\ge p_*=(\alpha^2-\delta)/(1-\delta).
```

This is a separate decoder for each basis. It answers no simultaneous list of incompatible queries. Classical flags amount to blockwise measurements. For continuous flags, use the flag law on the maximally mixed input as dominating measure and integrate the same blockwise traces. Each input density is dominated by D times the average density.

## Why classical storage cannot supply this success

Feed half of a normalized maximally entangled pair to the writer. The reference can be measured in the conjugate basis to prepare the same uniform ensemble on the input. For each classical flag the conditional joint state of the reference and memory is independent of b before that measurement. The classical distribution is also independent of b. Pad each memory to dimension d. Given a flag let $`E_x^b`$ be the full-word guessing effects, completed on unused subspaces. The success test is

```math
F_b=\sum_x |\overline{b,x}\rangle\langle\overline{b,x}|\otimes E_x^b.
```

Each is a positive contraction. For distinct bases mutual unbiasedness and the two POVM sums give $`\mathrm{Tr}(F_bF_a)=d/D`$. Thus $`\|\sqrt{F_b}\sqrt{F_a}\|_\infty\le\sqrt{d/D}`$ by Hilbert–Schmidt norm. The row operator with blocks $`\sqrt{F_b}`$ has a Gram matrix with diagonal block norms at most one and off-diagonal norms at most this bound. Bound its quadratic form on block vectors by the same scalar matrix on the vector of block lengths. Its norm, equal to that of the sum of the tests, is at most $`1+(K-1)\sqrt{d/D}`$.

Average over flags and bases. We obtain

```math
p_*\le K^{-1}+(1-K^{-1})\sqrt{d/D}.
```

The strict choice of K forces d at least a positive constant times D. A single common basis would permit measuring every write collectively in that basis before the address arrives and retaining the result classically. It is incompatibility at the cut, together with the many parity choices, that forces coherent storage.

[Model and theorem](results.md) · [Check the example](../verification/README.md) · [Overview](../README.md)
