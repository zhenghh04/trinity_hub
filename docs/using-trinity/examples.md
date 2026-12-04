---
description: "Copy adaptable prompts for HPC status, simulations, builds, performance analysis, data movement, debugging, and paper reproduction."
---

# Example prompts

Copy a prompt, change the details in *italics*, and send it. Good prompts say
**what** you want, **which code and system**, **what inputs you have**, and
**how you'll judge success**.

!!! tip "Turn on Plan mode for anything expensive"
    Click **Plan** under the message box before sending. Trinity proposes a plan
    and waits for **Approve plan** before it runs anything.

## Check the machines

```text
Is Aurora up right now? Are there any incidents or maintenance windows this week?
```

```text
Which Polaris queue should I use for a 2-node, 30-minute test job?
```

## First job on a new system

```text
Submit a hello-world MPI job to the debug queue on Polaris using my default
allocation. Wait for it to finish and show me stdout.
```

## Electronic structure (DFT)

```text
Relax bulk 3C-SiC with Quantum ESPRESSO on Polaris (PBE, SSSP pseudopotentials).
Converge the k-point mesh and cutoff first, then report the lattice constant and
compare it with experiment.
```

```text
Compute the band structure of silicon along L–Γ–X with Quantum ESPRESSO and plot
it. Report the indirect gap.
```

## Molecular dynamics

```text
Run a 1 ns NVT LAMMPS simulation of liquid argon (Lennard-Jones, 4,000 atoms) at
*85 K* on Polaris. Plot the radial distribution function and check it looks
like a liquid.
```

```text
Estimate the melting point of copper with LAMMPS using a heating ramp. Use an
EAM potential and explain how you identified the transition.
```

## Building and porting software

```text
Build *NekRS* on Aurora from the latest release. Use the recommended modules, run
the included example to verify the build, and record the recipe.
```

```text
Port the CUDA kernels in *~/src/mycode* to SYCL for Aurora, check the results
match the CUDA version on Polaris, and compare runtimes.
```

## Performance

```text
Profile *my_app* on one Polaris node with Nsight Systems. Tell me the top three
bottlenecks and propose fixes in order of expected payoff.
```

## Data movement

```text
List the contents of */eagle/MyProject/runs* and copy the *latest* run directory
to Perlmutter scratch.
```

## Reproduce a paper

```text
Reproduce the main result of arXiv:*2106.12345* on Polaris. Tell me which
parameters you had to guess, and how close you got to the published numbers.
```

## Debugging

```text
Job *6311842* on Polaris failed. Read its logs, explain what went wrong, and fix
the script.
```

## Recurring checks

Use **Settings → Schedules** to run a prompt on a timer, for example:

```text
Summarize the status of my running HPC jobs and flag anything that has been
queued for more than 12 hours.
```

## Prompting tips

- **Give success criteria.** "Converge the total energy to 1 meV/atom" is
  better than "make it accurate".
- **Name the system and allocation** if you have more than one, or set
  defaults in **Settings → HPC & Compute → Allocation**.
- **Attach inputs.** Drag files onto the message box, or click the paperclip.
  They are saved to the current project.
- **Use projects.** Put shared context (codes, conventions, data paths) in a
  project's **Instructions** so you don't repeat it in every chat.
- **Interrupt early.** While Trinity is working you can **Stop**, or type a
  correction, click **Queue**, then **Steer** to make it act on it next.
