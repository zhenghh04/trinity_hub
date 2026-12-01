# Co-drive a session

**Co-driving** lets other Trinity users join one of your live chat sessions. A
**Driver** can send prompts. A **Viewer** can watch. It works like sharing the
steering wheel of a running analysis: everyone sees the same transcript and
running work.

!!! warning "Co-drivers use your credentials"
    Every turn in a co-driven session runs with the **session owner's** model,
    facility credentials, and allocation, including turns a Driver starts. Give
    **Driver** access only to people you would trust with your allocation. Use
    **Viewer** when watching is enough. Every co-drive action is audited.

## Invite someone (session owner)

1. Open the session you want to share.
2. Click the **Manage collaborators** icon (two people) in the chat header. On a
   phone, it's under the **⋯** menu.
3. In the **Collaborators** dialog, type the person's Trinity **Username**.
4. Choose a role: **Viewer** (the default) or **Driver**.
5. Click **Add**.

![Collaborators dialog with a username and the Driver role selected](../assets/screenshots/v2/codrive_add_dialog_filled.png)

The person appears in the list as, for example, **grace.hopper (driver)**:

![Collaborators dialog listing grace.hopper as driver](../assets/screenshots/v2/codrive_dialog_crop.png){ width="520" }

Good to know:

- You don't need to be [contacts](collaborators.md) with someone to co-drive. You
  only need their exact username.
- Adding someone who is already listed changes their role.
- Only the session owner can manage collaborators.

## Join a shared session (collaborator)

Sessions shared with you appear in your chat sidebar under **Shared with me**,
with the owner's name:

![Sidebar section "Shared with me" listing a session owned by @ada.lovelace](../assets/screenshots/v2/codrive_shared_with_me.png)

Click the session to open it in the **co-drive pane**:

![Co-drive pane: transcript, "co-driving @ada.lovelace" label, Driver badge, and the "Drive this session…" box](../assets/screenshots/v2/codrive_pane.png)

- The header shows the session title, **co-driving @owner**, and your role
  (**Driver** or **Viewer**).
- If a turn is running, you see it stream live. Otherwise you see *"No turn is
  currently running."*
- **Drivers** type in **Drive this session…** and press **Send** (or Enter).
- **Viewers** see **View-only access** instead of a message box.

## How turns work

- One turn runs at a time. A Driver's message waits behind any running turn,
  and the message box is disabled while a turn is streaming.
- Trinity knows who is in the session and that several people are steering it.
- To **stop** a running turn, the **owner** uses **Stop** in the normal chat
  view. The co-drive pane has no Stop button.

## Remove someone or change a role

Open **Manage collaborators** and click **✕** next to the person's name. Their
access ends immediately, and the session disappears from their **Shared with
me** list. To change a role, add the same username again with the other role.

## Co-drive or room?

| | Co-drive | [Room](rooms.md) |
|---|---|---|
| Starts from | One of your existing sessions | A new group space |
| Agents | Trinity, as in your session | One or more agents you pick, called with `@mentions` |
| Credentials | Always the owner's | Whoever mentions the agent |
| Who can join | Anyone, by username | Your contacts |
| Best for | Pair-working on one analysis | Team discussions with several specialists |

## Tips

- Want a quick look, not a collaborator? Send a [read-only link](share-links.md).
- After a co-driven campaign, the owner can add all co-drivers as reviewers in
  one step from **Review → Access & reviewers → Add co-drivers as reviewers**.
  See [Scientist review](reviews.md).
