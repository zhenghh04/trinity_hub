---
description: "Send prompts, choose models, approve plans and edits, steer running turns, and manage sessions, files, and artifacts."
---

# Chatting with Trinity

Everything starts in **Chat**. This page covers sending requests, controlling
how much Trinity does on its own, following its work, and handling files.

## Start a conversation

- Click **+** above the session list, or press **⌘N**.
- On an empty chat, click an **Example tasks** card to fill in a prompt. It is
  not sent until you press **Send**.
- To start inside a project, open the project and click **New chat**, or move
  the session into the project later.

![Empty chat with example task cards](../assets/screenshots/v2/chat_welcome.png)

## The message box

![Message box with model chip, Plan and Review toggles, effort, and Send](../assets/screenshots/v2/chat_composer_prefilled.png)

| Control | What it does |
|---|---|
| **Model chip** (e.g. *Opus 5.5*) | Choose the model for this session. The list comes from the server and may have **Claude** and **OpenCode** tabs. Your choice is remembered per session. |
| **Plan** | *Plan first.* Trinity proposes a plan and waits. You click **Approve plan** or **Reject** (optionally with notes) before anything runs. |
| **Review** | *Review edits.* Trinity asks you to **Approve** or **Reject** each file edit before it is applied. |
| **Effort** | How hard the model thinks. Appears only for models that support it. |
| **Paperclip** | Attach files. You can also paste or drag files in. Attachments are saved to the current project. |
| **Send** | Or press **Enter**. **Shift+Enter** adds a new line. |

![Model picker open](../assets/screenshots/v2/model_picker.png){ width="720" }

!!! tip "When to use Plan and Review"
    Use **Plan** for anything that spends allocation hours or changes many
    files. Use **Review** when Trinity is editing code you care about.

## While Trinity is working

- The header shows a live **step** counter and elapsed time.
- The message box changes to *"Type to queue a message…"*. You have three
  options:
    - **Stop** ends the current turn.
    - **Queue** saves your message to run after the current turn.
    - **Steer**, on a queued message, interrupts the current turn and runs your
      message next. Use it to correct course: *"Use the debug queue, not prod."*
- If Trinity needs a decision, it shows a **Question** card. Answer it to
  continue.
- You can switch to another session. Work keeps running in the background, and
  the session title turns amber or blue in the sidebar. Turn on **Settings →
  Preferences → Desktop notifications** to be alerted when it finishes.

!!! warning "Stop has an open known issue"
    [Issue #15](https://github.com/zhenghh04/trinity_hub/issues/15) remains open.
    If **Stop** does not end the turn as expected, check the session's current
    state and any submitted jobs before starting more work.

## Reading the answer

When a turn finishes, its steps fold into one line, such as
**"Worked · 1 step · 3 tool calls"**, so the answer stands on its own. Click the
line to see every tool call with its input and result:

![Expanded tool-call steps above the answer](../assets/screenshots/v2/chat_steps_expanded.png)

- **Show/Hide thinking** (brain icon in the header) shows the model's reasoning.
- **Collapse/Expand all activity** folds or unfolds all steps in the session.
- Under each answer: tokens used, estimated cost, number of tools, and time.
- Files the turn created appear as **Open <file>** chips.

## Files, terminal, and artifacts

Click **Show files & terminal** in the header (or press **⌘B**) to open the
right panel:

![Right panel showing the Files tab](../assets/screenshots/v2/right_panel_files.png)

| Tab | Use it to |
|---|---|
| **Files** | Browse, create, upload, edit, and download files in this session's project. Preview code, Markdown, images, PDFs, and Office documents. Compile LaTeX to PDF. |
| **Remote** | Browse HPC filesystems through Globus (Eagle, Flare, home directories), create folders, upload, rename. |
| **Terminal** | Open a sandboxed shell in your workspace. Sessions survive reconnects. |
| **Artifacts** | Plots, images, HTML, and PDFs this session produced, ready to preview and download. |

## Managing sessions

- **Rename, Pin, Archive, Move to, Delete:** right-click the session in the
  sidebar.
- **Search:** *Search sessions…* matches titles and message text.
- **Continue in a fresh session:** when a conversation gets long, ask Trinity to
  *"continue this in a new session"*. The new session links back with a
  **from …** badge in its header.
- **Export:** **Settings → Data & History** exports all your conversations as
  JSON or Markdown.

## Good habits

- Say what "done" looks like: numbers, tolerances, plots.
- Put recurring context in project **Instructions** or
  **Settings → Assistant → Custom instructions**.
- Check the evidence in the answer (job IDs, file paths, values) before relying
  on a result.

Related: [Example prompts](examples.md) · [Running HPC jobs](running-jobs.md) ·
[Co-drive a session](../collaborate/co-drive.md)
