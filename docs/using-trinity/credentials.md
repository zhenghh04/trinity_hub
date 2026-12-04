---
description: "Connect ALCF, NERSC, OLCF, and Globus, manage token renewal, and set default systems, queues, and allocations."
---

# Connecting facilities

To run jobs or move data, Trinity needs your permission at each facility. You
grant it once, in **Settings → HPC & Compute**, and Trinity keeps most tokens
fresh automatically. This page explains what to connect, what renews by itself,
and what you need to renew by hand.

![HPC & Compute pane showing "Not connected" and the Connect buttons](../assets/screenshots/v2/settings_hpc.png)

## Quick reference

Authentication is per facility. See the [available systems](running-jobs.md#supported-systems)
for the current general-purpose and access-dependent targets.

| Facility / service | How to connect | Renews automatically? |
|---|---|---|
| **ALCF** | **Connect ALCF** | Yes. The high-assurance file session occasionally needs **Re-authenticate ALCF (high-assurance)**. |
| **NERSC** | **Connect NERSC** | Yes |
| **OLCF** | **Connect OLCF**, **plus** paste the **OLCF IRI token** and **OLCF S3M token** | **No** for the pasted tokens. Renew them in myOLCF when they expire. |
| **Globus** (data transfer) | **Connect Globus** | Yes |

## Connect ALCF, NERSC, or OLCF

1. Go to **Settings → HPC & Compute**.
2. Under **Facility connection**, click **Connect ALCF**, **Connect NERSC**, or
   **Connect OLCF**.
3. Sign in through Globus with your facility identity and approve the requested
   access.
4. Back in Trinity, the banner should read **Connected to HPC**, with *"Tokens
   valid · auto-refreshing"*.

Click **Show token details** to see each token's status: **OK**, **Expiring**,
**EXPIRED**, **Not found**, or **RECONNECT**.

## OLCF project tokens (manual)

OLCF uses **project access tokens** that you create in myOLCF and paste into
Trinity. They expire and **can't be renewed automatically**.

1. Go to [my.olcf.ornl.gov](https://my.olcf.ornl.gov) → **Projects** → your
   project → **API Tokens**.
2. Create an **IRI** token, and an **S3M** token with the **compute-ace** scope.
3. In Trinity, paste them into **OLCF IRI token** and **OLCF S3M token**, and
   click **Save** for each.

When OLCF jobs start failing with authentication errors, create new tokens and
paste them again.

## Set your defaults

Under **Allocation**:

| Field | What it does |
|---|---|
| **Default system** | Used when you don't name a system |
| **Default queue** | Used when you don't name a queue, e.g. `debug` |
| **Allocation** | The project charged for jobs. Pick one Trinity discovered, or **Enter manually…** |
| **HPC username** | Your login name on that system |

Trinity remembers these per system, so you can have different allocations on
Polaris and Perlmutter.

## Connect Globus for data transfers

Under **Globus**, click **Connect Globus**, approve access in the Globus window,
then paste the code back and click **Submit code**. Choose **Transfer email
notifications**: **Failures only (default)** or **All activity**.

## Status messages and fixes

| You see | Meaning | Fix |
|---|---|---|
| **Not connected** | No facility tokens yet | Click **Connect …** |
| **Connected — expiring soon** | Tokens will refresh automatically | Nothing to do |
| **Some tokens expired** | One or more tokens lapsed | Click **Connect …** for that facility again |
| **Reconnect required** | Globus rejected the stored credential | Click **Connect …** again and approve |
| **ALCF session expired** | The ALCF high-assurance session lapsed | Click **Re-authenticate ALCF (high-assurance)** |

## Security

- Tokens are stored **per user** and are never visible to other users.
- Trinity uses your tokens only for work you (or your
  [co-drivers](../collaborate/co-drive.md)) ask for in your sessions.
- Never paste tokens or passwords into chat. Use **Settings** only.

Related: [Running HPC jobs](running-jobs.md) · [Settings](settings.md)
