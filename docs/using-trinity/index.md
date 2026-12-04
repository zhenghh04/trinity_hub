---
description: "Navigate Trinity's rail, session sidebar, chat header, and keyboard shortcuts, and understand session status colors."
---

# Tour of the interface

Trinity has three columns: the **navigation rail** on the far left, a
**list** for the current view (your sessions, rooms, or settings), and the
**main area**.

![Chat welcome view showing the navigation rail, session sidebar, and main example-task area](../assets/screenshots/v2/chat_welcome.png)

## The navigation rail

The rail is grouped into four sections. Collapse it with the arrow at the top
for more room.

### Workspace: your day-to-day work

| Item | What it's for | Guide |
|---|---|---|
| **Chat** | Talk to Trinity. Each conversation is a *session* in the sidebar. | [Chatting with Trinity](chat.md) |
| **Projects** | Folders that group sessions and files, with optional standing instructions. | [Files & projects](files-and-projects.md) |
| **Dashboard** | HPC jobs Trinity is tracking for you, environment readiness, recent sessions. | [Running HPC jobs](running-jobs.md) |

### Build: the catalogs agents draw on

| Item | What it's for | Guide |
|---|---|---|
| **Agents** | AgentHub: specialist agents, plus external agents you can register. | [Agents, skills & workflows](hubs.md) |
| **Workflows** | WorkflowHub: multi-step HPC recipes. **Draft workflow** opens an editable chat prompt. | [Agents, skills & workflows](hubs.md) |
| **Skills** | SkillHub: reusable procedures. **Use in chat** starts a chat with that skill. | [Agents, skills & workflows](hubs.md) |

### Collaborate: work with other people

| Item | What it's for | Guide |
|---|---|---|
| **Rooms** | Group conversations with people and agents. | [Rooms](../collaborate/rooms.md) |
| **Collaborators** | Find other Trinity users and manage your contacts. | [Collaborators](../collaborate/collaborators.md) |

### Insights: look back at what happened

| Item | What it's for |
|---|---|
| **Knowledge** | Validated domain facts (K-atoms) that agents consult. Filter by status, scope, and domain. |
| **Provenance** | Campaign traces and decision records. |
| **Review** | Campaign reports that scientists review and comment on. See [Scientist review](../collaborate/reviews.md). Shown only when enabled for your account. |
| **Activity** | Every agent Trinity delegated to or called across your sessions. |
| **Usage** | Your token use and cost over time. See [Usage & limits](usage-and-costs.md). |

At the bottom are **Settings** ([guide](settings.md)) and **Log out**.
Administrators also see **Admin** and **Tests**.

## The session sidebar

In **Chat**, the second column lists your sessions.

- **+** starts a new chat. The folder icon creates a project folder.
- **By Project / By Recent** switches between grouping by project and a
  timeline.
- **Search sessions…** matches titles, and message content under
  "Also mentioned".
- **Active** shows only sessions that are running or need you. **Archived**
  shows archived sessions.
- **Shared with me** lists sessions other people have invited you to
  [co-drive](../collaborate/co-drive.md).
- Right-click a session (or use its **⋯** menu) to **Rename**, **Pin**,
  **Archive**, **Move to** a project, or **Delete** it. You can also drag sessions
  onto project folders.

The color of a session's title tells you its state:

| Title style | Meaning |
|---|---|
| **Red, bold** | Needs attention: an error, or a question waiting for you |
| **Blue** | Live: a turn is running now |
| **Amber** | A background agent is still working |
| **Green** | Your turn: Trinity finished and is waiting for your reply |

## The chat header

Icons along the top of a chat, from left to right:

- **Context meter and token count**: how full the model's context window is,
  and what this session has used so far. Click the token count for a cost breakdown.
- **Manage collaborators** (people icon): invite someone to
  [co-drive](../collaborate/co-drive.md).
- **Share (read-only link)**: create a [link](../collaborate/share-links.md)
  anyone can view.
- **Show/Hide thinking** (brain icon): show the model's reasoning.
- **Collapse/Expand all activity**: fold or unfold tool-call details.
- **Show files & terminal**: open the right panel with **Files**, **Remote**,
  **Terminal**, and **Artifacts** tabs.

## Keyboard shortcuts

| Keys | Action |
|---|---|
| **Enter** / **Shift+Enter** | Send / new line |
| **⌘N** (Ctrl+N) | New chat |
| **⌘K** | Command palette: search sessions, views, and actions |
| **⌘/** | Focus the message box |
| **⌘1 / ⌘2 / ⌘3** | Chat / Projects / Dashboard |
| **⌘,** | Settings |
| **⌘B** | Toggle the right panel |

You can rebind these under **Settings → Shortcuts**.
