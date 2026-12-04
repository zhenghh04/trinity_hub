---
description: "Choose between co-drive, rooms, read-only links, and scientist review for sharing Trinity work with colleagues."
---

# Collaborate

Science is a team sport. Trinity gives you four ways to work with other people,
each for a different situation.

| You want to… | Use | Who can join | Whose credentials run the work |
|---|---|---|---|
| Work in **one live session** together and take turns driving | **[Co-drive](co-drive.md)** | Any Trinity user you name | The **session owner's** |
| Hold a **group conversation** with several people and AI agents | **[Rooms](rooms.md)** | Your **collaborators** (contacts) | **Whoever @mentions** the agent |
| Show a result to someone, **read-only**, even without an account | **[Share link](share-links.md)** | Anyone with the link | Nobody: viewers can't run anything |
| Have a domain expert **review and comment** on a campaign report | **[Scientist review](reviews.md)** | Invited reviewers | Not applicable |

And one thing underneath:

- **[Collaborators](collaborators.md)**: your contact list. You need a contact
  connection before you can add someone to a room.

## Which should I use?

```mermaid
flowchart TD
    A{"Does the other person need to act,<br/>or only look?"} -->|"Only look"| B["Share a read-only link"]
    A -->|"Act"| C{"One session,<br/>or a group conversation with agents?"}
    C -->|"One session"| D["Co-drive: add them as Driver or Viewer"]
    C -->|"Group, several agents"| E["Room: add them as a member"]
    A -->|"Review and give feedback"| F["Scientist review: invite as reviewer"]
```

## A typical team workflow

1. **Connect.** Ada and Grace add each other under
   [Collaborators](collaborators.md).
2. **Explore together.** Ada runs a DFT screening in her own session and adds
   Grace as a **Driver**, so Grace can suggest changes directly
   ([co-drive](co-drive.md)).
3. **Bring in specialists.** For the next phase they open a **Room** with the
   DFT Agent and the Performance Agent and steer both with `@mentions`
   ([rooms](rooms.md)).
4. **Share the result.** Ada sends a **read-only link** to her group leader
   ([share links](share-links.md)).
5. **Get expert feedback.** The campaign report goes to **Review**, where a
   domain scientist comments and fills in the feedback form
   ([scientist review](reviews.md)).

## Privacy basics

- Everything is **private by default**. Nobody sees your sessions, files, or
  credentials unless you share them.
- You appear in the collaborator directory **only** if you turn on
  **Settings → Account → Visible to others**.
- In co-drive, collaborators act **with your credentials and allocation**. Only
  add people you trust, and give view-only access when that's enough.
- You can revoke access at any time: remove a co-driver, remove a room member,
  or **Revoke all links**.
