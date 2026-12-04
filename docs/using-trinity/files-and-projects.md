---
description: "Organize chats in projects with standing instructions, manage local and remote files, and preview session artifacts."
---

# Files & projects

A **project** is a folder that holds your chats and files. Projects keep related
work together and can carry standing **instructions** that Trinity reads at the
start of every chat in that project.

## Projects

Open **Projects** (**⌘2**) to see all of them. Chats that don't belong to a
project are listed under **Unfiled**.

![Projects view with a project list and the project home page](../assets/screenshots/v2/projects.png)

Each project's home page shows:

- **Sessions, Tokens, Cost:** totals for the project
- **Recent sessions**
- **Active jobs** submitted from the project
- **Files:** a browser for the project folder
- **Instructions:** standing context for the project

### Create a project

1. In **Projects**, click **New project** (or the folder icon in the chat
   sidebar).
2. Choose a **Location**: **Top level**, or inside an existing project as a
   subproject.
3. Enter a **Name**, for example `battery-materials`.
4. Optionally add **Instructions**, such as the codes you use, conventions to
   follow, and where your data lives. They are saved as the project's
   `.trinity.md` file and added to every chat in the project.
5. Click **Create**.

![New project dialog](../assets/screenshots/v2/projects_new_dialog_crop.png){ width="520" }

!!! note "Project-creation issue status"
    The project-creation UI issue
    [#11](https://github.com/zhenghh04/trinity_hub/issues/11) has a **merged**
    code fix in [agentic_workflows PR #1018](https://github.com/zhenghh04/agentic_workflows/pull/1018).
    The merge records a code change, not deployment or reporter verification of
    the fix. Creating a project from chat
    ([#12](https://github.com/zhenghh04/trinity_hub/issues/12)) remains an open
    known issue.

!!! example "Good project instructions"
    ```text
    Focus on Pt-based catalysts. Use Quantum ESPRESSO 7.3 on Polaris with
    allocation CatalysisProj. Pseudopotentials: SSSP efficiency. Store outputs
    under /eagle/CatalysisProj/runs/<date>/.
    ```

### Organize sessions

- Start a chat in a project from the project's **New chat** button.
- Move an existing session: right-click it in the sidebar, then **Move to →**
  pick a project. You can also drag it onto a project folder.
- Use the project's **⋯** menu to **Open**, start a **New chat**, **Copy path**,
  **Rename**, add a **New subproject**, or **Delete** it.

## Files

There is no separate Files page. Files are in two places:

- **In a chat:** click **Show files & terminal** in the header (or press **⌘B**)
  and open the **Files** tab. It shows the files of the session's project.
- **On a project's home page:** the **Files** card.

![Right panel Files tab next to a chat](../assets/screenshots/v2/right_panel_files.png)

What you can do:

- **New file**, **New folder**, **Upload file**, refresh, drag to move, delete.
- **Download** a file, or a folder as a zip.
- **Preview and edit**: code and text open in an editor with **Source**,
  **Preview**, and **Split** views. Markdown, images, video, PDFs, and Office
  documents preview in place. LaTeX files have **Compile this LaTeX file to PDF**.
- **Attach to chat:** drag files onto the message box, paste them, or use the
  paperclip. They are saved to the current project.

### Files on the supercomputer

The **Remote** tab browses HPC filesystems through Globus, for example
`/eagle/<project>` at ALCF. You can navigate, create folders, upload, rename, and
delete.

!!! warning "Open Remote-tab issues"
    Remote folder navigation ([#16](https://github.com/zhenghh04/trinity_hub/issues/16))
    and file preview ([#19](https://github.com/zhenghh04/trinity_hub/issues/19))
    remain open known issues. Check these reports if either operation fails.

To move large data, ask in chat:

```text
Copy /eagle/MyProject/runs/2026-11-30 to Perlmutter scratch and tell me when
it's done.
```

### Artifacts

The **Artifacts** tab collects plots, images, HTML, and PDFs this session
produced, ready to preview and download.

## Privacy

Your projects and files are private to you. Other users see them only when you
explicitly share: by inviting someone to [co-drive](../collaborate/co-drive.md)
a session (they see that session) or by creating a
[read-only link](../collaborate/share-links.md).

Next: [Agents, skills & workflows](hubs.md)
