---
description: "BerkeleyGW applies G0W0 corrections to an Si-EPM test case, reporting a gap shift from 3.30 to 5.71 eV without a model-specific validation reference."
---
# G0W0 many-body corrections in an Si-EPM test case

**System(s):** Aurora · **Code:** BerkeleyGW · **Outcome:** :material-chart-bell-curve: Partial — Si-EPM run completed; model-specific validation unavailable

<figure markdown>
  ![A band gap, before and after a many-body correction.](../../assets/campaigns/c8-berkeleygw-g0w0-system.png)
  <figcaption>A band gap, before and after a many-body correction.</figcaption>
</figure>

## The ask

*(This campaign predates verbatim prompt logging — the request below is reconstructed from the campaign's documented design, not a direct quote.)*

> "Compute the quasiparticle band gap of silicon using the GW many-body method, which corrects DFT's well-known band-gap underestimate."

## What happened

This campaign applied the GW many-body perturbation method to an Si-EPM test case, calculating the dielectric screening and self-energy corrections. The values below are campaign-summary outputs for that model, not a validation against silicon's experimental gap.

## Results

<figure markdown>
  ![Reported Γ-point gap values before and after the G0W0 correction for the Si-EPM test case.](../../assets/campaigns/c8-berkeleygw-g0w0.png)
  <figcaption>Reported Γ-point gap values before and after the G0W0 correction for the Si-EPM test case.</figcaption>
</figure>

- For the Si-EPM test case, the campaign reports a Γ-point gap changing from 3.30 eV to 5.71 eV after the G0W0 correction. A model-specific reference for assessing these values is absent.
- Dielectric screening parameter (epsilon-infinity head) computed as 16.96, a standard sanity-check quantity for this type of calculation.

[← Back to Science campaigns](index.md)
