---
description: "Thirteen autonomous physics, chemistry, and engineering campaigns plus an ongoing application smoke-test matrix, emphasizing self-correction and scientific validation."
---
# Autonomous science campaigns

A systematic study running real physics, chemistry, and engineering campaigns end-to-end across ALCF, NERSC, and OLCF systems — not to produce a single result, but to examine how well an autonomous agent handles failure, self-corrects, and knows when a result is trustworthy, not just whether a job finished.

The campaign intervention summary covers **C1–C7a/b and the Frontier GPU build**,
not every C1–C12 or T3 write-up on this site. It tabulates **65 iterations** and
**49 self-corrections**, with zero reported human interventions; it does not mean all
65 iterations were failures. The source table is reproduced here so readers can check
its scope and denominator without access to a private implementation repository.

| Campaign | System | Iterations | Human interventions | Self-corrections |
|---|---|---:|---:|---:|
| C1 LAMMPS | Polaris | 2 | 0 | 1 |
| C2 QE bands | Polaris | 4 | 0 | 3 |
| C3 GROMACS Trp-cage | Polaris | 10 | 0 | 9 |
| C4 QE+QMCPack | Polaris | 4 | 0 | 2 |
| C5a NekRS | Polaris | 1 | 0 | 0 |
| C5b NekRS | Aurora | 5 | 0 | 3 |
| C6a HACC | Polaris | 8 | 0 | 5 (code bug not fixable) |
| C6b HACC | Perlmutter | 9 | 0 | 6 (code bug not fixable) |
| C7a GROMACS | Polaris | 9 | 0 | 8 |
| C7b GROMACS | Frontier | 4 | 0 | 4 |
| Frontier GPU build | Frontier | 9 | 0 | 8 |
| **Total** | | **65** | **0** | **49** |

<div class="grid cards" markdown>

-   :material-snowflake-thermometer: **Finding argon's melting point via molecular dynamics**

    ---

    A 7-temperature LAMMPS sweep locates the solid-to-liquid transition within 4% of the literature value.

    [:octicons-arrow-right-24: Read the full campaign](c1-argon-melting.md)

-   :material-atom: **Silicon's electronic band structure from first principles**

    ---

    A four-step Quantum ESPRESSO DFT workflow computes silicon's band gap in 24 seconds on one GPU node.

    [:octicons-arrow-right-24: Read the full campaign](c2-silicon-bands.md)

-   :material-dna: **Trp-cage mini-protein thermal stability across three temperatures**

    ---

    The campaign summary reports RMSD values across three GROMACS temperatures; key analysis details are not documented, so interpretation remains unverified.

    [:octicons-arrow-right-24: Read the full campaign](c3-gromacs-trp-cage.md)

-   :material-alert-decagram-outline: **Water dimer binding energy — DFT vs. quantum Monte Carlo**

    ---

    A clean DFT result, plus an honestly reported handoff failure when refining it with quantum Monte Carlo.

    [:octicons-arrow-right-24: Read the full campaign](c4-water-dimer.md)

-   :material-sync: **Turbulent pipe flow across two facilities: Polaris vs. Aurora**

    ---

    The same CFD simulation on NVIDIA and Intel GPUs, five build iterations apart, within 13% throughput of each other.

    [:octicons-arrow-right-24: Read the full campaign](c5-nekrs-turbulent-pipe.md)

-   :material-bug-outline: **Reproducing the same GPU bug on two different supercomputers**

    ---

    A cosmology code's GPU crash reproduced identically on Polaris and Perlmutter, confirming a real code defect.

    [:octicons-arrow-right-24: Read the full campaign](c6-hacc-gpu-bug.md)

-   :material-sync: **GROMACS water box: GPU (Polaris) vs. CPU-only (Frontier)**

    ---

    A cross-facility performance baseline that later fed a follow-on GPU-porting effort on Frontier.

    [:octicons-arrow-right-24: Read the full campaign](c7-gromacs-multi-facility.md)

-   :material-chart-bell-curve: **G0W0 many-body corrections in an Si-EPM test case**

    ---

    The reported Γ-point gap changes from 3.30 to 5.71 eV in an Si-EPM test case; a model-specific reference is absent.

    [:octicons-arrow-right-24: Read the full campaign](c8-berkeleygw-g0w0.md)

-   :material-molecule: **Breaking a nitrogen molecule apart, three ways, across three supercomputers**

    ---

    DMRG agrees with exact full configuration interaction to about 10⁻⁹ Hartree at equilibrium on three systems; Hartree–Fock fails by 0.6–0.8 Hartree at dissociation.

    [:octicons-arrow-right-24: Read the full campaign](c12-block2-n2.md)

-   :material-thermometer: **Copper's melting point via a heating-ramp simulation**

    ---

    A continuous heating ramp finds copper's melting discontinuity, showing the expected superheating artifact.

    [:octicons-arrow-right-24: Read the full campaign](t3-1-cu-melting.md)

-   :material-speedometer: **Pushing turbulent pipe flow to a higher Reynolds number**

    ---

    The same spectral-element method holds stable and performant at nearly 4x the turbulence intensity.

    [:octicons-arrow-right-24: Read the full campaign](t3-2-nekrs-high-re.md)

-   :material-cube-outline: **Running four molecular dynamics replicas at once**

    ---

    Four independent GROMACS replicas in one job, each on its own GPU, with negligible parallel overhead.

    [:octicons-arrow-right-24: Read the full campaign](t3-3-gromacs-ensemble.md)

-   :material-waveform: **Silicon carbide's vibrational spectrum from first principles**

    ---

    DFPT zone-center phonon frequency lands about 1.1% below experiment, with symmetry checks passing cleanly.

    [:octicons-arrow-right-24: Read the full campaign](t3-4-sic-phonons.md)

-   :material-check-decagram: **Recording HPC application smoke checks**

    ---

    The historical 31 July 2026 playbook snapshot recorded outcomes for 27 of 181 application/system pairs; the application smoke-test matrix is ongoing.

    [:octicons-arrow-right-24: Read the full campaign](smoke-tests.md)

</div>

[← Back to Science Campaigns](../index.md)
