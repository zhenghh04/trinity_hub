---
description: "Configure your Trinity account, assistant, model providers, facility access, environment variables, exports, and schedules."
---

# Settings

Open **Settings** at the bottom of the navigation rail (or press **⌘,**). The
panes are listed on the left. Here is what each one is for.

![Settings with the list of panes on the left](../assets/screenshots/v2/settings_account.png)

| Pane | Use it to |
|---|---|
| [Account](#account) | Edit your profile, avatar, and password; control whether others can find you |
| [Preferences](#preferences) | Pick a theme and fonts; turn on desktop notifications |
| [Assistant](#assistant) | Set custom instructions, memory, and display options |
| [Models & Providers](#models-providers) | Choose your default model; connect model providers |
| [Usage & limits](#usage-limits) | Set daily and per-conversation spending caps |
| [HPC & Compute](#hpc-compute) | Connect facilities; set default system, queue, and allocation; connect Globus |
| [Environment](#environment) | Store personal keys, such as `GITHUB_TOKEN`, that are passed to your jobs and agents |
| [API Access](#api-access) | Create tokens for scripts and CI |
| [Data & History](#data-history) | Export or delete your conversations; data-use opt-out |
| [Schedules](#schedules) | Run prompts on a timer |
| [Shortcuts](#shortcuts) | Change keyboard shortcuts |
| About | Version information |

## Account

- **Profile:** name, institution, department, website, and **Change avatar**.
  Click **Save profile**.
- **Visibility:** **Visible to others** lists you in the
  [Collaborators](../collaborate/collaborators.md) directory. It is off by
  default.
- **Password:** set or change a local password (minimum 6 characters).

## Preferences

- **Mode:** Light, Dark, or System. **Color theme:** named palettes such as
  Nord, Dracula, GitHub Light, or High Contrast.
- **Typography:** font and size for the interface, headings, and chat messages.
- **Desktop notifications:** *Alert when a background session finishes.*

## Assistant

![Assistant pane with custom instructions, memory, and display toggles](../assets/screenshots/v2/settings_assistant.png)

- **Custom instructions:** standing context added to every chat, for example
  *"I am an HPC researcher working on molecular dynamics. Prefer Polaris."*
  For project-specific context, use project instructions instead
  ([Files & projects](files-and-projects.md)).
- **Memory:** lets Trinity remember facts across chats. Turn it off for a clean
  slate.
- **Show thinking:** show the model's reasoning blocks. The brain icon in the
  chat header toggles the same setting.
- **Show sub-sessions:** list sub-agents a chat spawns as child rows in the
  sidebar.

## Models & Providers

<figure markdown="1">
![Models &amp; Providers pane in an isolated demo](../assets/screenshots/v2/settings_models.png)
<figcaption>Isolated demo captured in a degraded or incompletely configured test state. These provider statuses are not evidence of healthy production operation.</figcaption>
</figure>

- **Default model** for new chats, or **Server default**.
- **Connections:** cards for **Anthropic**, **OpenAI**, **Argo**,
  **ALCF Inference**, **MAG**, and **Custom providers**. Each card shows a status
  (**Connected**, **Setup incomplete**, **Not connected**, or **Built in**).
  Expand a card to add a key or base URL.
- **Your chat picker:** choose which models appear in the chat model menu.

Most users can leave this pane alone. The built-in providers work without your
own keys.

## Usage & limits

Set **Daily limit** and **Per-conversation limit** caps on spending, and see
**Spent today**. See [Usage & limits](usage-and-costs.md).

## HPC & Compute

This is where Trinity gets permission to use supercomputers for you. Full guide:
[Connecting facilities](credentials.md).

![HPC & Compute pane](../assets/screenshots/v2/settings_hpc.png)

- **Facility connection:** **Connect ALCF**, **Connect OLCF**, **Connect NERSC**,
  and a status banner. **Re-authenticate ALCF (high-assurance)** renews the ALCF
  session that file access needs. **Show token details** lists each token's
  status.
- **OLCF tokens:** paste the **OLCF IRI token** and **OLCF S3M token**.
- **Allocation:** **Default system**, **Default queue**, **Allocation**, and
  **HPC username**, remembered per system.
- **Globus:** **Connect Globus** for data transfers, and choose **Transfer email
  notifications** (failures only, or all activity).

## Environment

![Environment pane with Add variable and quick presets](../assets/screenshots/v2/settings_environment.png)

Personal variables that Trinity passes to agents and jobs you run. Values are
write-only: you can replace or delete them, but not read them back.

1. Enter a **Key** (uppercase, e.g. `GITHUB_TOKEN`) and **value**.
2. Click **Add variable**.

**Quick presets** fill in common keys: ClearML access and secret keys, ClearML
host, Anthropic API key, **GitHub Token**, Materials Project key, and others. See
[Connecting GitHub](github-token.md).

## API Access

Create tokens to call Trinity from scripts, notebooks, or CI. See
[API access & CLI](api-access.md).

## Data & History

- **Improve Trinity:** opt out of having your data used to improve Trinity.
- **Export as JSON** / **Export as Markdown:** download all your conversations.
- **Delete all chats** (danger zone): permanently delete every conversation.

## Schedules

Run a prompt automatically, for example every hour, every day, or monthly. Use
schedules for routine checks such as *"Summarize my running jobs."* You can pause
or delete a schedule at any time.

## Shortcuts

View and rebind keyboard shortcuts. The defaults are listed in
[Tour of the interface](index.md#keyboard-shortcuts).
