---
title: Trinity Hub
description: "Trinity Hub documentation for using the agentic HPC workspace and extending it with agents and skills."
hide:
  - navigation
  - toc
---

<div class="tx-hero">
  <svg class="tx-hero__orbits" viewBox="0 0 96 96" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
    <g fill="none" stroke-linecap="round" stroke-width="0.7">
      <ellipse cx="48" cy="34" rx="13" ry="26" transform="rotate(0 48 48)" stroke="#38bdf8"/>
      <ellipse cx="48" cy="34" rx="13" ry="26" transform="rotate(120 48 48)" stroke="#2dd4bf"/>
      <ellipse cx="48" cy="34" rx="13" ry="26" transform="rotate(240 48 48)" stroke="#a3e635"/>
    </g>
  </svg>
  <div class="tx-hero__inner">
    <div class="tx-hero__copy">
      <p class="tx-eyebrow">Argonne Leadership Computing Facility</p>
      <h1>Ask for science.<br><em>Trinity runs the supercomputer.</em></h1>
      <p class="tx-lead">Trinity is a multi-tenant workspace where scientists and AI agents collaborate on DOE leadership computing. Describe a task in plain language — Trinity plans it, submits and monitors the HPC jobs, moves the data, and reports back, all from a chat window.</p>
      <p class="tx-hero__actions">
        <a class="md-button md-button--primary" href="https://trinityscience.org">Open Trinity</a>
        <a class="md-button" href="using-trinity/getting-started/">Getting started</a>
      </p>
    </div>
    <div class="tx-hero__demo">
      <div class="tx-terminal" role="img" aria-label="Example Trinity session: a user asks for a Quantum ESPRESSO relaxation on Polaris; Trinity plans, submits, monitors, and returns the result.">
        <div class="tx-terminal__bar">
          <span class="tx-dot"></span><span class="tx-dot"></span><span class="tx-dot"></span>
          <span class="tx-terminal__title">trinity · room: polaris-dft</span>
        </div>
        <div class="tx-terminal__body">
          <p class="tx-line tx-line--you"><span class="tx-who">you</span><span>Relax this structure with Quantum ESPRESSO on Polaris.</span></p>
          <p class="tx-line"><span class="tx-tag tx-tag--plan">plan</span><span>pw.x vc-relax input + PBS script, debug queue</span></p>
          <p class="tx-line"><span class="tx-tag tx-tag--submit">submit</span><span>job 4182931 → Polaris · 1 node · 32 ranks</span></p>
          <p class="tx-line"><span class="tx-tag tx-tag--monitor">monitor</span><span>12 min · converged in 14 SCF steps</span></p>
          <p class="tx-line"><span class="tx-tag tx-tag--result">result</span><span>forces &lt; 10⁻⁴ Ry/bohr · outputs staged to your project</span></p>
          <p class="tx-line tx-line--done"><span class="tx-who">✓</span><span>done in 14 min<span class="tx-caret"></span></span></p>
        </div>
      </div>
    </div>
  </div>
  <div class="tx-stats">
    <div class="tx-stat"><span class="tx-stat__n" data-stat="apps">64</span><span class="tx-stat__l">applications</span></div>
    <div class="tx-stat"><span class="tx-stat__n" data-stat="systems">10</span><span class="tx-stat__l">systems with software cards</span></div>
    <div class="tx-stat"><span class="tx-stat__n" data-stat="recipes">270</span><span class="tx-stat__l">software-card entries</span></div>
    <div class="tx-stat"><span class="tx-stat__n" data-stat="smoke">94/94</span><span class="tx-stat__l">smoke tests passing</span></div>
    <div class="tx-stat"><span class="tx-stat__n" data-stat="campaigns">41</span><span class="tx-stat__l">documented campaigns</span></div>
  </div>
</div>


## Trinity in one minute

Trinity is an AI research assistant for supercomputers. You describe what you
want in plain language. Trinity works out the steps, writes the input files and
job scripts, submits the jobs to DOE facilities (ALCF, NERSC, OLCF), keeps an eye
on them, and reports back with results you can check.

It is built for scientists. You don't need to know PBS, Slurm, Globus, or module
systems to get work done, but you can see and edit everything Trinity produces.

![A Trinity chat: the user asks for ALCF system status and Trinity answers with a table](assets/screenshots/v2/chat_result.png)

<div class="grid cards" markdown>

-   :material-chat-processing-outline: **Ask in plain language**

    ---

    "Relax this structure with Quantum ESPRESSO on Polaris." Trinity plans the
    run, asks for anything missing, and shows its work step by step.

-   :material-server-network: **Run on real supercomputers**

    ---

    Jobs go to Polaris, Aurora, Crux, Perlmutter, Frontier and more, using
    your own allocation and credentials. Track them all on one
    [Dashboard](using-trinity/running-jobs.md).

-   :material-account-group-outline: **Work together**

    ---

    Bring colleagues into a live session ([co-drive](collaborate/co-drive.md)),
    talk to several AI specialists at once in a [room](collaborate/rooms.md),
    or send a [read-only link](collaborate/share-links.md).

-   :material-shield-check-outline: **Check every step**

    ---

    Every tool call, file and job is recorded. Turn on **Plan** mode to approve
    a plan before anything runs, or **Review** mode to approve each file edit.

</div>

## What you can ask for

| You ask… | Trinity… |
|---|---|
| *"Is Polaris up? Which queue should I use for a quick test?"* | Checks live facility status and recommends a queue. |
| *"Relax this structure with Quantum ESPRESSO on Polaris."* | Writes the input and PBS script, submits, monitors, and summarizes the converged result. |
| *"Build NekRS on Aurora."* | Picks the right modules and compilers and iterates the build until it works. |
| *"Port this CUDA kernel to Intel GPUs and compare performance."* | Ports, builds, runs on Aurora, and reports speed-ups with evidence. |
| *"Reproduce Figure 3 of this paper."* | Reads the paper, sets up the calculation, runs it, and compares against the published numbers. |
| *"Copy these outputs to my laptop."* | Starts a Globus transfer and reports when it's done. |

More copy-and-paste prompts: **[Example prompts](using-trinity/examples.md)**.
What it has already done end to end: **[Science campaigns](campaigns/index.md)**.

## Pick your path

<div class="grid cards" markdown>

-   :material-rocket-launch: **New to Trinity?**

    ---

    Sign up, connect your facility accounts, and run your first task in about
    ten minutes.

    [:octicons-arrow-right-24: Getting started](using-trinity/getting-started.md)

-   :material-lightbulb-on-outline: **Want the big picture?**

    ---

    Sessions, projects, agents, skills, workflows, and rooms, explained in one
    page.

    [:octicons-arrow-right-24: What is Trinity?](using-trinity/what-is-trinity.md)

-   :material-account-multiple-plus: **Working with a team?**

    ---

    Add collaborators, co-drive a session, open a room with people and agents.

    [:octicons-arrow-right-24: Collaborate](collaborate/index.md)

-   :material-robot: **Building agents or skills?**

    ---

    Publish an agent that others can `@mention`, or share a reusable skill.

    [:octicons-arrow-right-24: Register an agent](register-an-agent.md)

</div>

## Supported facilities

<ul class="tx-facilities">
  <li><strong>ALCF</strong> Polaris · Aurora · Crux · Sophia</li>
  <li><strong>NERSC</strong> Perlmutter</li>
  <li><strong>OLCF</strong> Frontier</li>
</ul>

These are the general-purpose production targets. The current global configuration
also exposes **access-dependent and testbed targets**: ALCF Sirius, Sunspot, Tara,
Groq, and JLSE, plus OLCF Odo. See the [system inventory and access qualifications](using-trinity/running-jobs.md#supported-systems).

You need your own account and allocation at a facility to run jobs there.
Jobs run under the credentials of the person who owns the session (in a room,
the person who asked the agent). See the [supported-software dashboard](software/index.md) for
recipe and smoke-test coverage, which is separate from system availability.

!!! info "Getting access"
    Trinity accounts are reviewed by an administrator. Sign in with your
    institution or facility identity, fill in the short request form, and you'll
    get an email when your account is approved. See
    [Getting started](using-trinity/getting-started.md).

## Maintainer

Trinity and Trinity Hub are created and maintained by **Huihuo Zheng**
([@zhenghh04](https://github.com/zhenghh04)), Argonne Leadership Computing
Facility (ALCF) / Argonne National Laboratory. See
[GOVERNANCE.md](https://github.com/zhenghh04/trinity_hub/blob/main/GOVERNANCE.md)
for how contributions are reviewed, and
[CONTRIBUTING.md](https://github.com/zhenghh04/trinity_hub/blob/main/CONTRIBUTING.md)
to get involved.
