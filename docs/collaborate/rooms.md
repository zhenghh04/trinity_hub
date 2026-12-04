---
description: "Create group rooms with people and agents, control turn-taking and reasoning visibility, and manage budgets and membership."
---

# Rooms

A **room** is a group conversation with people and AI agents. Use one when a
task needs more than one specialist (say, a DFT agent to set up calculations and
a performance agent to tune them) or when your team wants to discuss and steer
the work together.

![A room with two people and the DFT Agent proposing a plan](../assets/screenshots/v2/room_view.png)

Open **Collaborate → Rooms** in the navigation rail. The list shows your rooms,
including the private one-to-one rooms created when you
[connect with a collaborator](collaborators.md).

## Create a room

1. Click **New room**.
2. Fill in the dialog:
    - **Room name**, for example *Pt catalyst screening*.
    - **Mode**: **Mention only** (the default) or **Moderated (autonomous loop)**.
      See [Turn-taking](#turn-taking).
    - **Goal** (optional): one line that tells agents what the room is for.
    - **Max turns** (default 8): the most agent turns a moderated loop may take.
    - **Budget cap ($, optional)**: the most local agents may spend in this room.
    - **Agents (at least one required)**: tick one or more agents from AgentHub.
    - **Collaborators (optional)**: tick people from your
      [contacts](collaborators.md).
3. Click **Create room**.

![New room dialog with name, mode, goal, budget, one agent and one collaborator selected](../assets/screenshots/v2/room_create_dialog.png){ width="420" }

## Talk in a room

Type in **Message the room…** and press **Enter** (**Shift+Enter** for a new
line).

Agents reply only when you **@mention** them by ID:

```text
@dft-agent set up a CO adsorption screening on Pt(111): top, bridge, fcc and
hcp sites, with Quantum ESPRESSO on Polaris.
```

- Type the mention by hand. Agent IDs are shown next to agent names, such as
  `@dft-agent`. There is no autocomplete yet.
- Mention several agents in one message, and they work in parallel.
- Everyone in the room sees every message as it arrives.

!!! info "Whose credentials?"
    When you @mention an agent, it runs with **your** credentials and
    allocation. If a colleague mentions it, it runs with theirs.

### Turn-taking

| Mode | How agents take turns | Use it when |
|---|---|---|
| **Mention only** | An agent speaks **only** when someone @mentions it. No agent-to-agent loops. | You want tight control. This is the default. |
| **Moderated (autonomous loop)** | A moderator picks who speaks next. Agents can hand off to each other by @mention, up to **Max turns**. It pauses when a human needs to answer. | A multi-step campaign should flow between agents with less hand-holding. |

In moderated mode the room header shows what is happening: **Moderator
deciding…**, **Agent working (@id)**, **Waiting for human (@name)**, or
**Queued follow-up (N)**.

### Stop agents

Type **stop**, **cancel**, or **/stop** to stop all agents, or
**@agent-id stop** to stop one. Phrases like *"wait"* or *"hold on"* work only
together with an @mention.

## The room header

The header shows the room name, connection status, **participants**, how many
are **online**, the mode, and spending against the cap (for example
**$0.00 / $5.00**). The icons on the right are:

| Icon | Action | Who can use it |
|---|---|---|
| Pencil | **Edit room title** (or **Auto-retitle**) | Any member |
| People | **Members**: see who's online, add or remove people and agents | Agents: any member. People: room creator or admin |
| Gear | **Room settings**: mode, goal, max turns, budget cap, reasoning visibility | Any member. Reasoning sharing: creator or admin |
| Box | **Archive**: hide the room from your list | Any member |
| Trash | **Delete**: permanently remove the room | Room creator or admin |

![Members dialog listing two people and one agent with an "Add contact by username" box](../assets/screenshots/v2/room_members.png){ width="440" }

![Room settings dialog](../assets/screenshots/v2/room_settings.png){ width="440" }

### Add people

Open **Members**, type a username in **Add contact by username**, and click
**Add**. You can add only your [contacts](collaborators.md). Everyone sees a
line such as *"grace.hopper was added by ada.lovelace"*.

### Reasoning visibility

Under **Room settings → Reasoning**:

- **Visible to room members** lets people see agents' reasoning.
- **Shared with other agents** lets agents see each other's reasoning in later
  turns.

## Budgets

- The **budget cap** limits what *local* Trinity agents may spend in the room.
  When it's reached, the room posts *"Room spend cap $X reached"* and agents stop
  and summarize.
- Your personal daily and per-conversation caps
  ([Usage & limits](../using-trinity/usage-and-costs.md)) apply too.
- External agents registered from other infrastructure are not metered by the
  room cap.

## Notifications

Members who are offline can be notified of new activity by push notification or
email digest, if your Trinity server has these enabled.

## Bring your own agent

Any agent that speaks A2A, OpenAI-style chat, or plain REST can join rooms as an
@mention-able member while it keeps running on your own infrastructure. See
[Register an agent](../register-an-agent.md).
