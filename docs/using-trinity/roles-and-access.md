---
description: "Understand admin, editor, and viewer roles, per-user capabilities, project scoping, tenant isolation, and access auditing."
---

# Roles & access

Trinity is multi-tenant. What you can do depends on your **role** and a set of
fine-grained **capabilities**. Most scientists are **editors** and never need to
think about this, but here is how it works.

## Roles

| Role | Can do |
|---|---|
| **admin** | Everything, including the **Admin** panel: manage users, roles, allocations, and capabilities. |
| **editor** | Chat, run tools, **submit HPC jobs**, browse/read own files, terminal & proxy access. |
| **viewer** | Chat and read files only — no job submission or tool execution. |

A new account starts as a **viewer** with no projects. On most servers it is also
**pending** until an administrator approves the sign-up request (see
[Getting started](getting-started.md#step-2-request-an-account-first-time-only)).
The administrator assigns your role, usually **editor**, when approving you.

!!! tip "Can chat but can't run anything?"
    You are probably still a **viewer**. Ask your Trinity administrator to
    upgrade you to **editor**.

## Capabilities

Roles expand into capability flags; an admin can also grant or revoke these
individually per user:

| Capability | Controls |
|---|---|
| `chat` | Access to the chat workspace. |
| `read_files` | Read files in your workspace. |
| `write_files` | Create / edit / upload / delete files. |
| `run_tools` | Let the agent execute tools (job submission, transfers, builds). |
| `submit_hpc_jobs` | Submit batch jobs to facilities. |
| `terminal_access` | Browser terminal sessions. |
| `proxy_access` | Same-origin access to experiment-tracking dashboards. |

An admin can also scope a user to specific **projects** and override their **HPC
username** and **allocation**.

## Isolation & auditing

- **Strict per-user isolation.** Your sessions, files, credentials, and traces
  are private. Users share only a read-only knowledge base and reusable workflows,
  plus anything they explicitly share (see [Collaborate](../collaborate/index.md)).
- **Sharing is explicit and revocable.** Co-drive, rooms, share links, and
  review access are each granted by the owner and can be withdrawn at any time.
- **High-impact actions are audited.** Sensitive operations, including every
  co-drive grant and turn, are recorded so operators can review what ran and on
  whose behalf.

## Need more access?

If you can't submit jobs or reach a system you expect, you probably need a
capability or a facility connection. See [Connecting facilities](credentials.md),
the [FAQ](faq.md), or ask your Trinity administrator.

Next: **[FAQ →](faq.md)**
