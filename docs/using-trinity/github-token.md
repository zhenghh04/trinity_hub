---
description: "Create and configure a scoped GitHub token for Trinity, verify repository access, and resolve common authentication errors."
---

# Connecting GitHub (GITHUB_TOKEN)

Set a **`GITHUB_TOKEN`** so Trinity can act on GitHub *as you* — read your private
repositories, open issues and pull requests, push branches, and leave comments.
The token is stored **per user** and is never shared with other tenants.

If you only ever ask Trinity about public repos, you don't need this. Set it as
soon as you want Trinity to touch a private repo or write anything back to GitHub.

## 1. Create the token

**Prefer a fine-grained personal access token (PAT)** with a short expiry. Limit
it to your **selected repositories**, choose the intended **resource owner**, and
grant only the permissions the work needs.

1. Go to **GitHub → Settings → Developer settings → Personal access tokens →
   Fine-grained tokens** →
   [Generate new token](https://github.com/settings/personal-access-tokens/new).
2. Give it a recognizable name (for example `trinity`) and a short expiry.
3. Select the resource owner and only the repositories Trinity should access.
4. Select the repository permissions below.
5. Generate it and **copy the value now** — GitHub shows it only once.

| Repository permission | When you need it |
|---|---|
| **Contents: read** | Read repository files and metadata without pushing changes. |
| **Contents: write** | Push branches or other repository-content changes; also grants contents read. |
| **Issues: write** | Create or update issues and comments. |
| **Pull requests: write** | Create or update pull requests and reviews. |
| **Workflows: write** | Only when Trinity must change GitHub Actions workflow files. |
| **Metadata: read** | Automatic for repository access; no action needed. |

!!! note "Organization policy and SAML are separate checks"
    An organization may require approval for fine-grained PATs or disallow them.
    If your organization uses SAML single sign-on, you may also need to authorize
    the credential for that organization. Repository permissions alone do not
    bypass either control.

Use a broad **classic** PAT only as a short-expiry fallback for a specific,
documented operation that fine-grained tokens do not actually support. Select
only the scopes required for that operation (commonly `repo`, plus `workflow`
when editing Actions workflows); do not use a classic PAT as the default.

## 2. Set it in Trinity

Open **Settings → Environment**. Under **Quick presets**, click **GitHub Token**
(or type the key **`GITHUB_TOKEN`** yourself), paste the token as the value, and
click **Add variable**. It's stored against your account (per-tenant,
never committed to a repo) and injected only when Trinity runs work on your
behalf. → [Settings](settings.md#environment)

!!! danger "Never paste the token into chat"
    Put the token **only** in Settings → Environment. Don't paste it into a chat
    message or a file — treat it like a password. To rotate it, replace the value
    in Settings → Environment (and revoke the old one on GitHub).

The `gh` CLI Trinity uses honors both `GITHUB_TOKEN` and `GH_TOKEN`; set
**`GITHUB_TOKEN`** — Trinity forwards it to `gh` automatically.

!!! warning "Co-drive uses the owner's GitHub environment"
    A Driver's turns execute with the session **owner's effective environment**,
    including `GITHUB_TOKEN` and `GH_TOKEN`. They are not copied to the Driver's
    own Settings, but Driver prompts can direct tools such as `gh` and `git` to
    use them with the owner's repository access. Invite only Drivers you trust
    with that indirect access. See [Co-drive](../collaborate/co-drive.md).

## 3. Verify it works

Ask Trinity, in a chat:

> Check my GitHub access — run `gh api user` and `gh repo view <owner>/<repo>`.

You should see your GitHub login and the repo's metadata. A good end-to-end check
is to ask Trinity to open a throwaway issue on a repo you own and then close it.

## Troubleshooting

**"not logged into any GitHub hosts" — even though the token is set.**
`gh` doesn't always pick the token up from the environment on its own. Trinity
forwards it explicitly; if you hit this in a raw shell, prefix the command:
`GH_TOKEN="$GITHUB_TOKEN" gh <command>` (or run `echo "$GITHUB_TOKEN" | gh auth
login --with-token`).

**403 / "Resource not accessible" when creating an issue or PR, or `git push`
rejected.** Check the token's selected repositories and resource owner, the
specific repository permission in the table above, organization PAT approval,
and SAML authorization. Replace an expired token or add only the missing
permission. If a specifically documented operation is unsupported by
fine-grained PATs, use a short-expiry classic PAT with only that operation's
required scopes instead.

**"Bad credentials" / 401.** The token is wrong, expired, revoked, or not
authorized for the organization. Generate or authorize the token as appropriate
and replace the value in Settings → Environment.

**Can read public repos but not your private ones.** Confirm that the resource
owner is correct, the private repository is one of the token's selected
repositories, **Contents: read** is granted, and any organization approval or
SAML authorization is complete.

Next: [API access & CLI](api-access.md)
