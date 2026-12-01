# FAQ & troubleshooting

## Accounts and access

??? question "I signed in, but it says my request is pending."
    New accounts are reviewed by an administrator. You'll get an email at the
    address on your request form when you are approved. If it's been a while,
    contact your Trinity administrator.

??? question "I can chat, but Trinity won't run tools or submit jobs."
    Your account is probably a **viewer**. Ask your administrator to make you an
    **editor**. See [Roles & access](roles-and-access.md).

??? question "Which sign-in button should I use?"
    The one for the facility where you have an account (ALCF, NERSC, or OLCF),
    or **globus** for any other institutional identity. All of them sign you in
    through Globus. See [Getting started](getting-started.md#step-1-sign-in).

??? question "How long does my login last?"
    About 30 days on the same browser, unless your administrator configured a
    shorter time. Click **Log out** at the bottom of the navigation rail to sign
    out.

## Facilities and jobs

??? question "Which systems can Trinity use?"
    ALCF Polaris, Aurora, Crux, Sophia, and Sirius; NERSC Perlmutter; and OLCF
    Frontier, provided you have an account and allocation there.

??? question "Trinity says it can't reach a facility."
    Open **Settings → HPC & Compute** and read the banner:

    - **Not connected** or **Some tokens expired**: click **Connect …** for that
      facility.
    - **ALCF session expired**: click **Re-authenticate ALCF (high-assurance)**.
    - **OLCF**: paste fresh **OLCF IRI** and **OLCF S3M** tokens from myOLCF.
      They don't renew automatically.

    See [Connecting facilities](credentials.md).

??? question "Where do I see my jobs?"
    **Dashboard → HPC jobs**. It lists jobs Trinity submitted from your account,
    with tabs for running, queued, completed, and failed jobs. See
    [Running HPC jobs](running-jobs.md).

??? question "A job I submitted myself, outside Trinity, isn't on the Dashboard."
    The Dashboard shows only jobs Trinity submitted and monitors. Ask in chat
    instead: *"List my jobs on Polaris."*

??? question "Which allocation gets charged?"
    The one you name in your prompt, otherwise your default under
    **Settings → HPC & Compute → Allocation**. In a co-driven session it's always
    the owner's.

??? question "Does a job keep running if I close the browser?"
    Yes. Jobs and monitoring run in the background. Come back later, and the
    session and Dashboard show the latest state.

## Chatting

??? question "How do I stop Trinity in the middle of a task?"
    Click **Stop** next to the message box. To change course without stopping,
    type a correction, click **Queue**, then **Steer** on the queued message.

??? question "Can I approve things before Trinity runs them?"
    Yes. Turn on **Plan** to approve a plan first, or **Review** to approve each
    file edit. See [Chatting with Trinity](chat.md#the-message-box).

??? question "How do I give Trinity standing instructions?"
    For everything: **Settings → Assistant → Custom instructions**. For one
    project: the project's **Instructions** ([Files & projects](files-and-projects.md)).

??? question "Where are my files?"
    Click **Show files & terminal** in the chat header (or press **⌘B**) and open
    **Files** for local project files, or **Remote** for HPC filesystems. Each
    project's home page also has a file browser.

??? question "Can I export a conversation?"
    **Settings → Data & History → Export as Markdown** (or JSON) exports all your
    conversations. To show one conversation to someone, use a
    [share link](../collaborate/share-links.md).

??? question "Where can I see what Trinity actually did?"
    Click the **"Worked · N steps · M tool calls"** line above any answer. For
    whole campaigns, see **Provenance** in the navigation rail.

## Collaboration

??? question "How do I let a colleague work in my session?"
    Click **Manage collaborators** in the chat header, enter their username,
    choose **Driver** or **Viewer**, and click **Add**. See
    [Co-drive](../collaborate/co-drive.md).

??? question "My colleague can't find me in the Collaborators directory."
    Turn on **Settings → Account → Visible to others**.

??? question "Why can't I add someone to a room?"
    You can add only your [contacts](../collaborate/collaborators.md), and only
    the room's creator (or an administrator) can change the member list.

??? question "An agent in a room isn't answering."
    In **Mention only** rooms, agents reply only when you @mention them by ID,
    for example `@dft-agent`. Also check whether the room's budget cap has been
    reached.

??? question "Is co-drive safe?"
    Co-drivers act with **your** credentials and allocation. Grant **Driver**
    only to people you trust, use **Viewer** otherwise, and remove access with
    **✕** when you're done. All co-drive actions are audited.

## Costs

??? question "How much am I spending?"
    Open **Usage** in the navigation rail, or click the token count in a chat
    header. Set caps in **Settings → Usage & limits**. See
    [Usage & cost caps](usage-and-costs.md).

??? question "Trinity stopped with a cost or budget message."
    You reached a daily, per-conversation, or room cap. Raise your cap under
    **Settings → Usage & limits** (up to the administrator's maximum), or wait for
    the daily reset at midnight UTC.

## Still stuck?

- Ask Trinity itself: *"Why did my last job fail?"* often works.
- Report a bug or request a feature in the
  [Trinity Hub repository](https://github.com/zhenghh04/trinity_hub/issues).
