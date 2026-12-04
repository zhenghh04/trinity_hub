---
description: "Track model tokens and costs, set personal spending limits, understand room budgets, and see who pays for shared work."
---

# Usage & limits

Trinity's AI models cost money per token. This is separate from your HPC
allocation hours. This page shows where to see what you've used and how to
cap it.

## See your usage

- **In a chat:** the token count in the header shows the session's total. Click
  it for **Input**, **Output**, **Cache write**, **Cache read**, **Total**, and
  **Est. cost**. Each answer also shows its own tokens and cost.
- **For a project:** the project's home page shows **Sessions**, **Tokens**, and
  **Cost**.
- **Across everything:** open **Usage** in the navigation rail.

<figure markdown="1">
![Usage totals and charts for a new demo account](../assets/screenshots/v2/hub_usage.png)
<figcaption>Isolated demo of a new account's <strong>empty 30-day state</strong>: zero sessions, tokens, and cost are expected before any activity, not a snapshot of production usage.</figcaption>
</figure>

The **Usage** view (*Your usage*) has:

- Time ranges: **today**, **7d**, **30d**, **90d**, **1y**, **all**
- Totals: tokens, cost, and error rate, plus sessions, messages, tool calls, and
  cache hit rate
- Breakdowns by **project**, **session**, **model**, and **source**

## Set spending caps

Open **Settings → Usage & limits**:

<figure markdown="1">
![Usage &amp; limits settings for daily and per-conversation spending](../assets/screenshots/v2/settings_usage_limits.png)
<figcaption>Isolated demo settings. A displayed administrator maximum of <strong>$0.00</strong> means <strong>No administrator cap</strong> (unlimited at that layer), not a zero-dollar spending limit.</figcaption>
</figure>

| Field | Meaning |
|---|---|
| **Spent today** | Your spend across all conversations today. Resets at midnight UTC. |
| **Daily limit** | Most you can spend per UTC day. Leave blank to use any applicable administrator maximum. |
| **Per-conversation limit** | Most a single conversation can spend. |

A **$0.00** administrator maximum means **No administrator cap** (unlimited), but
any positive personal daily or per-conversation cap still applies. When an
administrator sets a positive maximum, your personal caps cannot exceed it. Click
**Save** after changing your limits.

When you hit an applicable personal, administrator, or room cap, Trinity stops
the turn and tells you why. Raise a personal cap within any positive
administrator maximum, ask the administrator about their cap, or wait for the
daily reset where applicable.

## Room budgets

Rooms can have their own **Budget cap** on top of your personal caps. See
[Rooms → Budgets](../collaborate/rooms.md#budgets).

## Who pays in shared work

| Situation | Model cost and HPC hours charged to |
|---|---|
| Your own session | You |
| A [co-driven](../collaborate/co-drive.md) session, any participant's turn | The **session owner** |
| A [room](../collaborate/rooms.md) | Whoever @mentioned the agent |

## Tips to keep costs down

- Use a smaller model (for example a Sonnet or Haiku model) for simple questions.
- Lower the **Effort** setting for routine tasks.
- Start a fresh session for a new topic instead of continuing a very long one.
  Long context costs more on every turn.
- Use **Plan** mode so expensive work runs only after you approve it.
