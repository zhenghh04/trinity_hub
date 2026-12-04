---
description: "Block2 DMRG maps N2 dissociation and matches exact equilibrium references within 1.8×10⁻⁹ Hartree on Aurora, Crux, and Frontier."
---
# Breaking a nitrogen molecule apart, three ways, across three supercomputers

**System(s):** Aurora, Crux & Frontier · **Code:** block2 (DMRG) · **Outcome:** :material-molecule: Success

<figure markdown>
  ![A nitrogen molecule's triple bond, bound and dissociated.](../../assets/campaigns/c12-block2-n2-system.png)
  <figcaption>A nitrogen molecule's triple bond, bound and dissociated.</figcaption>
</figure>

## The ask

*(This campaign predates verbatim prompt logging — the request below is reconstructed from the campaign's documented design, not a direct quote.)*

> "Compute the N2 triple-bond dissociation curve using the density matrix renormalization group (DMRG) method, and verify it matches exact full configuration interaction at the equilibrium bond length."

## What happened

Breaking a nitrogen molecule's very strong triple bond is a classic hard test for quantum chemistry methods — simpler methods qualitatively fail as the bond stretches. Trinity ran the more sophisticated DMRG method across a range of bond lengths and cross-validated it against a numerically exact reference method at the equilibrium geometry, then ran the same calculation on three different supercomputers to confirm consistency.

## Results

<figure markdown>
  ![DMRG stays exact at dissociation where a simpler mean-field method breaks down by ~9 orders of magnitude.](../../assets/campaigns/c12-block2-n2.png)
  <figcaption>DMRG stays exact at dissociation where a simpler mean-field method breaks down by ~9 orders of magnitude.</figcaption>
</figure>

- At the equilibrium bond length, DMRG's differences from the numerically exact reference were 1.8×10⁻⁹ Hartree on Aurora, 1.1×10⁻⁹ Hartree on Crux, and 1.5×10⁻⁹ Hartree on Frontier.
- A simpler mean-field method (Hartree-Fock) was shown to fail by 0.6–0.8 Hartree at full dissociation, the expected qualitative breakdown this study set out to demonstrate.
- Successfully run and cross-checked on three different systems (Aurora, Crux, Frontier), confirming portability of the method across facilities.

[← Back to Science campaigns](index.md)
