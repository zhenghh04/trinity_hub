---
description: "Explore documented Trinity runs for simulations, software builds, optimization, paper reproduction, debugging, and teamwork."
---

# What can Trinity do?

This page lists what Trinity does today. Each capability links to a documented
run with the original request, what happened, and the result, so you can judge
it yourself.

!!! tip "Rule of thumb"
    If you could hand the task to a capable colleague who has an account on the
    machine, you can probably hand it to Trinity. Say which code, which system,
    what inputs you have, and what result you want.

## Run simulations

Set up, submit, monitor, and analyze production codes on DOE systems.

| Domain | Typical request | See it done |
|---|---|---|
| Electronic structure (DFT) | "Relax 3C-SiC with Quantum ESPRESSO and report the lattice constant." | [SiC ground state](../campaigns/trinity-runs/sic-dft.md), [Silicon bands](../campaigns/science-campaigns/c2-silicon-bands.md), [Graphene convergence](../campaigns/trinity-runs/dft-graphene.md) |
| Many-body methods | "Run a GW many-body calculation with BerkeleyGW for a test system." | [BerkeleyGW G0W0](../campaigns/science-campaigns/c8-berkeleygw-g0w0.md), [Water dimer: DFT vs QMC](../campaigns/science-campaigns/c4-water-dimer.md), [N2 dissociation](../campaigns/science-campaigns/c12-block2-n2.md) |
| Molecular dynamics | "Find argon's melting point with LAMMPS." | [Argon melting](../campaigns/science-campaigns/c1-argon-melting.md), [Copper melting](../campaigns/science-campaigns/t3-1-cu-melting.md), [Trp-cage stability](../campaigns/science-campaigns/c3-gromacs-trp-cage.md) |
| CFD | "Run a turbulent pipe-flow case with NekRS on Polaris and Aurora." | [NekRS cross-facility](../campaigns/science-campaigns/c5-nekrs-turbulent-pipe.md) |
| Spectroscopy / ML models | "Predict Ti K-edge XANES for the TiO2 polymorphs." | [TiO2 XANES](../campaigns/trinity-runs/xanes-tio2.md) |

## Build and port software

Pick modules and compilers, build from source, and work through errors.

- **Build from source:** [PyTorch for Intel GPUs](../campaigns/engineering/aurora-pytorch-build.md), [HACC on Polaris](../campaigns/engineering/hacc-build.md)
- **Port across GPU vendors:** [MATEY: AMD → NVIDIA](../campaigns/engineering/matey-port.md), [OpenFold → Intel XPU](../campaigns/engineering/openfold-xpu.md), [MOOSE + libCEED](../campaigns/engineering/moose-libceed.md)
- **Check what is ready:** the [supported-software dashboard](../software/index.md) lists verified builds per system.

## Make code faster

Profile, find bottlenecks, and verify each speed-up.

- [BEM_2D CUDA port: 1,041×](../campaigns/engineering/bem2d-cuda-port.md)
- [GeoSeries on Intel GPUs: 7,638×](../campaigns/engineering/geoseries-pvc.md)
- [Storage benchmark: DAOS vs Lustre](../campaigns/trinity-runs/mlperf-vectordb-aurora.md)

## Reproduce and check published work

Read a paper, rebuild the calculation, and compare against the published numbers.

- [VO2 metal–insulator transition](../campaigns/papers/vo2-mit.md)
- [DFT cross-code Δ-factor](../campaigns/papers/delta-factor-dft.md)
- [PtyRAD ptychography](../campaigns/papers/ptyrad.md)

## Debug HPC problems

- [The same GPU bug on two supercomputers](../campaigns/science-campaigns/c6-hacc-gpu-bug.md)
- [OpenFold silently falling back to CPU](../campaigns/trinity-runs/openfold-cuda-rebuild.md)
- [First job on Perlmutter, and the infrastructure bugs it found](../campaigns/trinity-runs/iri-smoketest-perlmutter.md)

## Everyday HPC chores

| Ask | Trinity |
|---|---|
| "Is Aurora up? Any maintenance today?" | Checks live facility status and incidents. |
| "What's in my project directory on Eagle?" | Lists remote files through Globus. |
| "Copy `results/` from Polaris to Perlmutter." | Starts and tracks a Globus transfer. |
| "Why did job 6311842 fail?" | Reads the job's logs and explains the error. |
| "Cancel my queued jobs on Crux." | Cancels jobs you own. |
| "Every Monday, check my allocation balance." | Set up a recurring prompt under **Settings → Schedules**. |

## Work with other people and agents

- Share a live session with a colleague: **[Co-drive](../collaborate/co-drive.md)**
- Ask several specialist agents in one conversation: **[Rooms](../collaborate/rooms.md)**
- Send a result to someone without an account: **[Read-only links](../collaborate/share-links.md)**
- Have a domain expert review a campaign: **[Scientist review](../collaborate/reviews.md)**

## Current limits

- You need your own facility account and allocation. Trinity can't give you
  compute time.
- OLCF tokens expire and must be pasted in again by hand. See
  [Connecting facilities](credentials.md).
- Long campaigns cost model tokens. Set daily and per-conversation caps under
  [Usage & limits](usage-and-costs.md).
- Agents can be wrong. Expensive runs deserve **Plan** mode and a look at the
  evidence before you trust a number.
