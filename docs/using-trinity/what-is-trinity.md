---
description: "Learn how Trinity turns plain-language requests into credentialed, auditable computational science workflows on DOE systems."
---

# What is Trinity?

Trinity is a web workspace where you and AI agents do computational science on
DOE supercomputers together. You talk to it in a chat window; it does the HPC
work, including planning, writing input files and job scripts, submitting jobs,
moving data, and summarizing results.

It is developed at the Argonne Leadership Computing Facility (ALCF) and runs at
**[trinityscience.org](https://trinityscience.org)**.

## Who it is for

- **Domain scientists** who want results from DFT, molecular dynamics, CFD,
  cosmology, or ML training without learning every scheduler and module system.
- **HPC users and developers** who want help building, porting, profiling, and
  debugging codes across systems.
- **Teams** who want to share a live session, review each other's results, or
  run a group conversation with several specialist agents.

## How a request flows

```mermaid
flowchart LR
    A["You: plain-language request"] --> B["Trinity plans the steps"]
    B --> C["Checks the catalog: recipes, workflows, known fixes"]
    C --> D["Submits jobs with your credentials"]
    D --> E["Monitors the jobs, retries known failures"]
    E --> F["Summarizes results and records provenance"]
```

1. **You ask.** For example, *"Run a 1 ns LAMMPS NVT simulation of liquid argon
   on Polaris."*
2. **Trinity plans.** It reads the request and looks up verified build recipes,
   workflow templates, and known pitfalls for that code and system. If something
   is missing (an allocation, an input file), it asks you.
3. **Trinity runs.** It writes the input files and job script, submits through
   the facility's API with *your* credentials, and watches the job.
4. **You get evidence, not just an answer.** The reply includes numbers, file
   paths, and the commands that produced them. The full list of tool calls is one
   click away.

## The building blocks

| Term | What it means for you |
|---|---|
| **Session** | One chat conversation. Each session keeps its own history, files, and running state. Find them in the left sidebar. |
| **Project** | A folder that groups sessions and files. Optional project **instructions** are added to every chat in that project. See [Files & projects](files-and-projects.md). |
| **Agent** | An AI specialist, such as Trinity itself, the DFT Agent, or the Performance Agent. Browse them under **Agents**. |
| **Skill** | A reusable procedure an agent can load, such as "submit a job" or "build software". Browse them under **Skills**. |
| **Workflow** | A multi-step HPC recipe, such as "cross-system benchmark sweep". Browse them under **Workflows**. |
| **Room** | A group conversation with several people and agents. See [Rooms](../collaborate/rooms.md). |
| **Knowledge** | Validated domain facts (K-atoms) that agents check before relying on rules of thumb. Browse them under **Knowledge**. |
| **Provenance** | The record of a campaign: traces, tool calls, and decisions. Browse it under **Provenance**. |

## What makes it different from a general chatbot

- **It acts, not just advises.** Trinity holds per-user facility credentials and
  can submit, monitor, and cancel jobs and run Globus transfers.
- **It uses vetted recipes.** Before improvising, agents check a catalog of
  verified builds and workflows for each system (see the
  [supported-software dashboard](../software/index.md)).
- **It is multi-user and isolated.** Each user's sessions, files, credentials,
  and traces are private. Users share only the read-only catalogs and knowledge
  base, plus anything they choose to share.
- **It is auditable.** Tool calls, jobs, and decisions are recorded so results
  can be checked and reproduced.

## What Trinity is not

- **Not a replacement for your allocation.** You need an account and allocation
  at each facility you want to use. Trinity submits on your behalf.
- **Not infallible.** Agents can make mistakes. Use **Plan** mode for expensive
  runs, check the evidence in each answer, and treat results as you would a
  capable junior colleague's work.

## Next steps

- [What can Trinity do?](capabilities.md): a tour of capabilities, with real examples
- [Getting started](getting-started.md): sign up and run your first task
- [Tour of the interface](index.md): what each part of the screen does
