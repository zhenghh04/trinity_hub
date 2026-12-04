---
description: "Sign in, request an account, connect DOE facilities, configure allocations, and run your first Trinity HPC job."
---

# Getting started

The hands-on steps in this guide take about ten minutes once your account is approved.
Account-request review time is separate. You need a web browser, plus an account
at any DOE facility you want to run jobs on.

## Step 1: Sign in

Open **[trinityscience.org](https://trinityscience.org)**. The sign-in page has
four identity-provider buttons, shown as logos rather than text labels:

![Trinity sign-in page with ALCF, NERSC, OLCF, and Globus identity-provider logos](../assets/screenshots/v2/login_page.png)

| Button | Use it if… |
|---|---|
| **Argonne / ALCF** | You have an ALCF account. |
| **NERSC** | You have a NERSC account. |
| **Oak Ridge / OLCF** | You have an OLCF account. |
| **globus** | Any other institutional identity that Globus supports. |

All four sign you in through Globus. The **Username / Password** form underneath
is only for local accounts that an administrator created for you.

## Step 2: Request an account (first time only)

The first time you sign in, Trinity shows a short form titled **Almost there**:

1. Fill in your **Name**, **Email**, **Organization**, **Title**, and
   **Purpose of using Trinity**.
2. Optionally add your HPC usernames at ALCF, OLCF and NERSC.
3. Read the **Data & Improvement Policy**. Tick **Do not use my data to improve
   Trinity** if you want to opt out.
4. Type your full name as an electronic signature, then click **Submit**.

An administrator reviews the request. Until then the sign-in page says *"Your
sign-up request is pending admin approval."* You'll get an email when you are
approved.

!!! note "Your first role"
    New accounts start with limited access. An administrator assigns your role
    when approving you, usually **editor**, which can run tools and submit jobs.
    See [Roles & access](roles-and-access.md).

## Step 3: Look around

After you sign in, Trinity opens the **Chat** view. Down the left is the
navigation rail, next to it is your list of sessions, and on the right is the
chat area with example tasks.

![Chat view with the navigation rail, session sidebar and example task cards](../assets/screenshots/v2/chat_welcome.png)

For a guided tour of each part of the screen, see
[Tour of the interface](index.md).

## Step 4: Try a task that needs no setup

Click the **System Status** card. It fills in the message box with a prompt (it
doesn't send it yet):

![Example prompt filled in the composer](../assets/screenshots/v2/chat_composer_prefilled.png)

Edit the text if you like, then press **Enter** or click **Send**. Trinity checks
the live facility status and replies:

![Trinity's reply with a table of ALCF system status](../assets/screenshots/v2/chat_result.png)

The line **"Worked · 1 step · 3 tool calls"** above the answer is collapsed by
default. Click it to see exactly which tools Trinity used.

## Step 5: Connect your facility accounts

Running jobs requires facility credentials. Open **Settings → HPC & Compute**:

![Settings, HPC & Compute pane, showing the facility connection buttons](../assets/screenshots/v2/settings_hpc.png)

1. Under **Facility connection**, click **Connect ALCF**, **Connect NERSC**, or
   **Connect OLCF** and complete the Globus sign-in.
2. When it works, the banner reads **Connected to HPC**. These tokens refresh
   automatically.
3. **OLCF only:** paste an **OLCF IRI token** and an **OLCF S3M token** from
   myOLCF → Projects → API Tokens. These expire and must be renewed by hand.
4. Under **Allocation**, choose a **Default system**, **Default queue**, and
   **Allocation** (your project name), and check your **HPC username**.

Details and troubleshooting: [Connecting facilities](credentials.md).

## Step 6: Run your first job

Start a new chat (**⌘N**, or the **+** above the session list) and try:

```text
Submit a hello-world MPI job to the debug queue on Polaris with my default
allocation, wait for it to finish, and show me the output.
```

Trinity writes the job script, submits it, and reports the job ID. Follow it on
the **Dashboard → HPC jobs** panel. See [Running HPC jobs](running-jobs.md).

## Step 7: Make it yours

- **Organize work:** create a **Project** so related chats and files stay
  together. Give it **Instructions** such as "use Quantum ESPRESSO on Polaris"
  ([Files & projects](files-and-projects.md)).
- **Standing preferences:** add **Custom instructions** under
  **Settings → Assistant**.
- **Spending limits:** set a daily cap under **Settings → Usage & limits**
  ([Usage & limits](usage-and-costs.md)).
- **Find collaborators:** turn on **Visible to others** under
  **Settings → Account** so colleagues can find you
  ([Collaborators](../collaborate/collaborators.md)).

## Where to next

- [Example prompts](examples.md): copy-and-paste starting points
- [Chatting with Trinity](chat.md): Plan mode, queueing, stopping, files
- [Collaborate](../collaborate/index.md): share sessions and work in rooms
- [FAQ & troubleshooting](faq.md)
