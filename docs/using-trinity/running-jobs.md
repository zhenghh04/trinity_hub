---
description: "Submit, monitor, troubleshoot, and cancel HPC jobs through Trinity, with supported systems and Dashboard controls."
---

# Running HPC jobs

Submitting and monitoring jobs is Trinity's main job. You describe the work.
Trinity writes the batch script, submits it through the facility's API under
**your** identity and allocation, and watches it until it finishes.

## Before you start

- **Connect the facility** under **Settings → HPC & Compute → Facility
  connection**. See [Connecting facilities](credentials.md).
- **Set defaults** under **Settings → HPC & Compute → Allocation**: default
  system, queue, allocation, and HPC username. Trinity uses these for anything you
  leave out.

## Supported systems

**General-purpose production targets** in the current global Trinity configuration are:

| Facility | Systems | Scheduler |
|---|---|---|
| **ALCF** | Polaris, Aurora, Crux, Sophia | PBS Pro |
| **NERSC** | Perlmutter | Slurm |
| **OLCF** | Frontier | Slurm |

The selector also exposes these **access-dependent or testbed targets**:

| Facility | Systems | Scope |
|---|---|---|
| **ALCF** | Sirius, Sunspot, Tara, Groq, JLSE | Staging, Aurora or inference testbeds, and specialized systems; availability and backends vary. |
| **OLCF** | Odo | Training system; access depends on training events and allocations. |

The global configuration is only a starting point: your personal system overlays,
facility account, allocation, credentials, and backend health determine what you can
actually use. Presence in the selector does not imply general production availability.
The [software dashboard](../software/index.md#systems-represented-in-this-software-card-snapshot)
is a separate snapshot of recipe and smoke-test coverage.

## Submit a job

Just ask:

```text
Submit a 2-node job on Polaris in the debug queue that runs train.py for
30 minutes with my default allocation.
```

Trinity then:

1. **Writes the job script** with the right scheduler directives, modules, and
   launch command for that system, using verified recipes where they exist.
2. **Checks the details**: allocation, queue limits, and any active reservations.
3. **Stages inputs** through Globus if they are not already on the machine.
4. **Submits** through the facility API and tells you the job ID.
5. **Monitors** the job and reports when its state changes.
6. **Summarizes results** when the job finishes, with paths to the output files.

You can override anything in plain language: nodes, queue, walltime, allocation,
working directory, modules, or the exact command.

!!! tip "Approve before you spend"
    For long or large runs, turn on **Plan** in the message box. Trinity shows the
    script and resources and waits for **Approve plan** before it submits.

## Watch your jobs: Dashboard → HPC jobs

Open **Dashboard** (**⌘3**). The **HPC jobs** panel lists every job Trinity
submitted for you on every connected system:

![Dashboard HPC jobs panel with running, queued, completed and failed jobs](../assets/screenshots/v2/dashboard.png)

- **Tabs:** **All jobs**, **Running**, **Queued**, **Completed**, **Failed**, each
  with a count.
- **Columns:** status, job name and scheduler ID, system and allocation, nodes
  and walltime, queue and backend, time queued or running, last update.
- **Filters:** search by name, ID, system, queue or allocation; filter by system;
  choose how long failed jobs are kept (24 hours, 7 days, or 30 days).
- **Auto-refresh 30s** keeps the list current. **Live reconcile** asks each
  scheduler for the latest state instead of relying on Trinity's monitor.
- Click a row's arrow for details: scheduler job ID, allocation, queue, and
  requested resources.
- Warnings such as **Monitor stale**, **Progress stalled**, or **Queued too long**
  flag jobs that may need attention.

!!! note "What the panel shows"
    The panel shows only jobs **Trinity submitted from your account**, not every
    job in your allocation. To ask about other jobs, use chat: *"List my queued
    jobs on Polaris."*

Each project's home page also has an **Active Jobs** card for that project.

## Jobs keep running when you leave

Submissions and monitoring run in the background. Close the tab, and the job
keeps running and keeps being watched. When you come back, the session and the
Dashboard show the latest state. Turn on **Settings → Preferences → Desktop
notifications** to be alerted when a background session finishes.

## Get your results

- **In chat:** Trinity summarizes stdout, stderr, and key numbers when a job
  ends.
- **In the right panel:** **Files** shows the project's local files. **Remote**
  browses the HPC filesystem through Globus. See [Files & projects](files-and-projects.md).
- **Elsewhere:** ask Trinity to Globus-transfer outputs to another facility or to
  your own Globus endpoint.

## Cancel or fix a job

!!! note "Job-status and cancellation code updates"
    Direct status reads for [#22](https://github.com/zhenghh04/trinity_hub/issues/22)
    and facility-delegated, tenant-token cancellation for
    [#23](https://github.com/zhenghh04/trinity_hub/issues/23) now have merged
    implementation records in [PR #1964](https://github.com/zhenghh04/agentic_workflows/pull/1964)
    and [PR #1983](https://github.com/zhenghh04/agentic_workflows/pull/1983), respectively.
    These are code changes; deployment and reporter verification remain
    unrecorded, so this note does not claim production verification.

```text
Cancel job 6311843 on Polaris.
```

```text
Job 1190321 on Crux failed. Read the logs, explain the error, fix the script, and
resubmit.
```

## Build and port software

The same flow covers compiling code:

```text
Build NekRS on Aurora and run its smoke test.
```

Trinity picks the toolchain and modules for the target system, builds on a
compute node, and reports errors and fixes as it goes. The
[supported-software dashboard](../software/index.md) lists what is already
verified on each system.

## Troubleshooting

| Symptom | What to do |
|---|---|
| *"Not connected"* or *"Some tokens expired"* in **Settings → HPC & Compute** | Click **Connect …** for that facility again. For OLCF, paste fresh tokens from myOLCF. |
| *"ALCF session expired"* | Click **Re-authenticate ALCF (high-assurance)**. |
| Job missing from the Dashboard | It may have been submitted outside Trinity, or from another account. Try **Live reconcile**, or ask in chat. |
| Wrong allocation charged | Set **Allocation** in **Settings → HPC & Compute**, or name the allocation in your prompt. |

Next: [Files & projects](files-and-projects.md)
