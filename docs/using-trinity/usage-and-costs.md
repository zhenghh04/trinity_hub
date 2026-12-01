# Usage & cost caps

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

![Usage view](../assets/screenshots/v2/hub_usage.png)

The **Usage** view (*Your usage*) has:

- Time ranges: **today**, **7d**, **30d**, **90d**, **1y**, **all**
- Totals: tokens, cost, and error rate, plus sessions, messages, tool calls, and
  cache hit rate
- Breakdowns by **project**, **session**, **model**, and **source**

## Set spending caps

Open **Settings → Usage & limits** (titled **Cost caps**):

![Cost caps settings](../assets/screenshots/v2/settings_usage_limits.png)

| Field | Meaning |
|---|---|
| **Spent today** | Your spend across all conversations today. Resets at midnight UTC. |
| **Daily limit** | Most you can spend per UTC day. Leave blank to use the administrator's maximum. |
| **Per-conversation limit** | Most a single conversation can spend. |

Your caps can't exceed the maximum your administrator sets. Click **Save**.

When you hit a cap, Trinity stops the turn and tells you why. Raise the cap or
wait for the daily reset.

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
