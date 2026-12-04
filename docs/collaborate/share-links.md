---
description: "Create expiring read-only session links, control what external viewers see, and revoke shared access when needed."
---

# Share a read-only link

A **share link** lets anyone view a session's conversation in their browser,
**without signing in to Trinity**. Use it to show a result to your PI, a
reviewer, or a colleague at another institution.

Viewers can only read. They can't send prompts, see your files, or use your
credentials.

## Create a link

1. Open the session.
2. Click **Share (read-only link)** in the chat header.
3. In the **Share** dialog, click **Generate link**.
4. Click the copy icon next to the URL and send it.

The dialog has three relevant fields or controls:

- **Share URL:** the generated read-only address. Its URL shape is
  `https://trinityscience.org/share/<token>`, where `<token>` is a placeholder for
  a newly generated value. This is a non-functional example, not a real link or
  token.
- **Expiry:** when the link stops working. By default links expire after **7
  days**. A link with no expiry shows *"No expiry — link is permanent until
  revoked."*
- **Revoke all links:** invalidates every share link for this session.

## What viewers see

- The conversation: your prompts and Trinity's answers, including tool-call
  steps.
- Not your project files, terminal, credentials, or other sessions.
- Not the sub-agents the session spawned.

!!! warning "Check before you share"
    Anyone who has the link can read the whole conversation. Make sure it
    doesn't contain unpublished data, file contents, or other information you
    aren't ready to share.

## Revoke access

Open **Share** again and click **Revoke all links**. All links for that session
stop working immediately.

## Share link or co-drive?

| | Share link | [Co-drive](co-drive.md) |
|---|---|---|
| Viewer needs an account | No | Yes |
| Can send prompts | No | Drivers can |
| Live updates | No: a snapshot when they open it | Yes: live streaming |
| Uses your credentials | Never | Yes, for Driver turns |
