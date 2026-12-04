---
description: "Three GROMACS Trp-cage simulations report RMSD at 280, 325, and 400 K, but undocumented analysis choices leave its interpretation unverified."
---
# Trp-cage mini-protein thermal stability across three temperatures

**System(s):** Polaris · **Code:** GROMACS · **Outcome:** :material-dna: Partial — runs completed; scientific interpretation unverified

<figure markdown>
  ![A folded protein structure, schematically.](../../assets/campaigns/c3-gromacs-trp-cage-system.png)
  <figcaption>A folded protein structure, schematically.</figcaption>
</figure>

## The ask

*(This campaign predates verbatim prompt logging — the request below is reconstructed from the campaign's documented design, not a direct quote.)*

> "Simulate the Trp-cage mini-protein at three temperatures and see how its structure responds to heating."

## What happened

Trinity ran three 500-picosecond simulations of the well-studied Trp-cage mini-protein (~3,000 atoms including solvent) at increasing temperatures, recording RMSD from the starting conformation. It hit and worked around a scheduler configuration trap (a compute queue that silently blocked access to needed software) before completing all three runs.

## Results

<figure markdown>
  ![Campaign-summary RMSD values at 280 K, 325 K, and 400 K.](../../assets/campaigns/c3-gromacs-trp-cage.png)
  <figcaption>Campaign-summary RMSD values at 280 K, 325 K, and 400 K.</figcaption>
</figure>

- The campaign summary reports RMSD values of 3.09 → 3.13 → 3.36 nm at 280 K → 325 K → 400 K; atom selection, fitting, reference structure, and PBC treatment are not documented, so the interpretation remains unverified.
- Performance: roughly 956 nanoseconds of simulated time per day on a single GPU.

[← Back to Science campaigns](index.md)
