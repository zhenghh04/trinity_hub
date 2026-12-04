---
description: "Browse AgentHub, WorkflowHub, and SkillHub, launch reusable procedures, and inspect Trinity's knowledge and provenance."
---

# Agents, skills & workflows

Trinity doesn't improvise every step. Its agents draw on three catalogs, all of
which you can browse from the **Build** section of the navigation rail.

| Catalog | What it holds | Analogy |
|---|---|---|
| **Agents** (AgentHub) | Specialist AI agents | Colleagues with expertise |
| **Workflows** (WorkflowHub) | Multi-step HPC recipes | Lab protocols |
| **Skills** (SkillHub) | Single reusable procedures | Checklists |

You never have to open these to use Trinity. In a normal chat, Trinity picks the
right agent, skill, or workflow on its own. Browse them when you want to see
what's available, or start from a specific one.

## Agents

![AgentHub listing specialist agents](../assets/screenshots/v2/hub_agents.png)

**Agents** lists the agents you can use. They include **Trinity** (the general
assistant), domain specialists such as **DFT Agent**, **MD Agent**, **QMC
Agent**, **Performance Agent**, and **Ptycho Agent**, and any external agents
registered on your server.

- Filter by **Core**, **Registry**, **Virtual**, or **External**, or search.
- Click **View details** on a card to see what the agent does, which systems it
  targets, and its skills.
- Click **Add** to put an agent in your crew for a multi-agent campaign.
- **New agent** creates your own custom agent. Tick **Shared (visible to other
  users)** to let others use it.
- **Register external** connects an agent that runs on your own infrastructure.
  See [Register an agent](../register-an-agent.md).
- **How it works** explains campaigns in the app.

To talk to several agents at once, with or without other people, open a
[Room](../collaborate/rooms.md).

## Workflows

![WorkflowHub listing workflow cards](../assets/screenshots/v2/hub_workflows.png)

**Workflows** are multi-step recipes such as *Cross-System Benchmark Sweep*,
*Dataset Staging to HPC Filesystem*, and *HPC Software Build from Source*. Each
card shows the number of steps, the systems it supports, and its category.

- **Draft workflow** opens a chat with an editable prompt based on the workflow.
  Nothing runs until you send it.
- **New Workflow** describes a new workflow for Trinity to turn into a reusable
  card.

## Skills

![SkillHub listing skill cards](../assets/screenshots/v2/hub_skills.png)

**Skills** are focused procedures such as *Build Software*, *Compute Router*
(pick the right system and queue), or *Conda Env Setup*.

- **Use in chat** starts a chat that applies the skill.
- In any chat you can also type the skill's slash command, for example
  `/build-software`, as plain text.

## Knowledge and provenance

Two more views in the **Insights** section show what Trinity has learned and done:

- **Knowledge**: validated domain facts (K-atoms), such as convergence
  thresholds or known compiler bugs, that agents check before relying on general
  intuition. Filter by status (candidate or verified), scope (global or
  personal), and domain.
- **Provenance**: campaign traces and decision records: which tool calls ran,
  with what inputs, and why.

![Knowledge view listing K-atoms](../assets/screenshots/v2/hub_knowledge.png)

## Contribute

- [Register an agent](../register-an-agent.md) so others can `@mention` it
- [Contribute a skill](../contribute-a-skill.md)
- [Registry catalog](../registry/index.md)
