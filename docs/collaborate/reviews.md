---
description: "Publish campaign reports, invite domain reviewers, comment on passages, and integrate structured scientific feedback into Trinity."
---

# Scientist review

**Review** is where domain scientists check the results of a Trinity campaign.
A campaign report (question, method, results, caveats) is published to the
**Review** view. Invited reviewers read it, comment on specific passages, and
fill in a structured feedback form. Their feedback can then be folded back into
Trinity's knowledge, workflows, and memory, so the next campaign does better.

!!! note "Availability"
    **Review** appears in the navigation rail (under **Insights**) only when your
    administrator has enabled it for your account. Comments, the feedback form,
    and co-driver import may each be enabled separately.

## Where reports come from

When a science campaign finishes, Trinity can generate a report and feedback
form for it. Ask in chat:

```text
Generate a scientist report for this campaign.
```

Trinity runs the `/scientist-feedback --report` skill and the report appears in
**Review**. Until then the view says *"No campaign reports yet."*

## The Review view

The left column lists reports with their state:

| State | Meaning |
|---|---|
| **Awaiting review** | Published; no feedback yet |
| **In progress** | A reviewer has saved a draft |
| **Ready to integrate** | A reviewer has marked feedback ready |
| **Integrated** | Feedback has been applied; the form is now read-only |

Opening a report shows:

- **Report**: the campaign write-up
- **Campaign trace** (collapsible): the tool calls and decisions behind it
- **Access & reviewers** (collapsible): who can see and review it
- **Feedback**: the form, in a resizable panel on the right

## Invite reviewers (report owner)

In **Access & reviewers**:

1. Type a username in **invite reviewer by username…** and click **Invite**.
2. Remove a reviewer with **Remove** next to their name.

Only the report owner or an administrator can manage reviewers. A report can
have up to 100 reviewers.

### Add your co-drivers in one step

If the campaign ran in a session you [co-drove](co-drive.md) with others, use
**Add co-drivers as reviewers**: pick the session from the list (shown as
*title — user1, user2*) and click the button. Trinity reports who was added and
who was skipped, for example someone who is already a reviewer.

## Comment on a passage

1. Select text in the report or the trace.
2. Click **💬 Comment**, type in **Add a comment…**, and click **Comment**.
3. Click the **💬 N** marker to open the thread. Reply, **Edit**, **Delete**, or
   **Resolve** (and **Reopen**) comments.

## Fill in the feedback form

The form has fields for **Reviewer**, **Date**, and **Overall rating**, then
sections for:

- **Scientific accuracy**
- **Parameter choices**
- **Physical interpretation**
- **New knowledge** (becomes candidate K-atoms)
- **k_atom modifications**
- **Workflow template changes**
- **Corrections** (become memory)
- **Notes**

Click **Save draft** to keep working later, or **Save & mark ready** when you're
done.

## What happens to feedback

When a report is **Ready to integrate**, the campaign owner applies the feedback
with `/scientist-feedback --integrate <campaign-id>`. Approved changes become
knowledge atoms, workflow updates, or memory corrections, and the report moves to
**Integrated**.
