---
description: "An ongoing matrix records heterogeneous HPC application smoke checks across nine DOE systems, with dated snapshots distinguishing outcomes from passes."
---
# Recording HPC application smoke checks

**Systems:** Aurora, Crux, Frontier, Odo, Perlmutter, Polaris, Sirius, Sophia, Sunspot · **Type:** HPC application smoke-test matrix · **Outcome:** :material-check-decagram: Ongoing coverage sweep

<figure markdown>
  ![Applications (rows) checked across systems (columns).](../../assets/campaigns/smoke-tests-system.png)
  <figcaption>Applications (rows) checked across systems (columns).</figcaption>
</figure>

## What this covers

This isn't one scientific investigation — it's a matrix of heterogeneous application smoke checks across roughly 38 HPC applications and 9 DOE systems. Recorded commands range from import, interpreter, and version checks to small science problems with application-specific output checks. Interpret each pass only against its recorded command and check; the matrix does not establish uniform physical validation for every application.

## Coverage so far

The historical playbook snapshot documented on 31 July 2026 covers 38 applications across 9 systems (181 possible application/system pairs). At that snapshot, 27 of the 181 pairs had a recorded pass/partial/fail outcome; this does not mean that all 27 outcomes were passes, and 181 remains the denominator.

A separate [4 December 2026 dashboard snapshot](../../software/index.md) says that 71 of 71 recorded application/system smoke results passed, covering 38 applications and 5 systems. This remains ongoing infrastructure verification work, not a finished dataset.

## Highlights

<figure markdown>
  ![Historical playbook snapshot documented on 31 July 2026: 27 of 181 application/system pairs had recorded outcomes.](../../assets/campaigns/smoke-tests.png)
  <figcaption>Historical playbook snapshot documented on 31 July 2026: 27 of 181 application/system pairs had recorded outcomes.</figcaption>
</figure>

- BerkeleyGW on Aurora: dielectric screening parameter (epsilon-infinity) of 16.96, matching expected physics for silicon.
- block2 (DMRG quantum chemistry) H4/STO-3G smoke checks matched exact full configuration interaction reference energies on Aurora, Frontier, and Polaris — a difference as small as 2.25×10⁻⁹ Hartree on Polaris. This H4/STO-3G result is different from the C12 N2 campaign.
- OpenMC (Monte Carlo particle transport) on Polaris: computed a criticality eigenvalue k-eff = 1.020 ± 0.016 for a benchmark reactor problem.
- PySCF (quantum chemistry) on Aurora and Crux: total energy of -74.963 Hartree for a water molecule, matching the expected reference value.
- WarpX (plasma/particle-in-cell) and Nyx (cosmological hydrodynamics) both completed basic verification runs on Polaris.

[← Back to Science campaigns](index.md)
