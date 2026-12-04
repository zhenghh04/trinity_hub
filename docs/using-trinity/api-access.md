---
description: "Create API tokens and use Trinity's HTTP API for blocking queries, streamed events, task replay, and token revocation."
---

# API access & CLI

Most of what you do in the chat window is also available over a small HTTP API, so
you can call Trinity from a script, a notebook, another agent, or CI. This is a
Trinity-specific, **A2A-inspired** plain HTTP+JSON API: you `POST` a text query and
get either a single final answer (blocking) or a live event stream (tokens and
tool-call cards as they happen).

It borrows message-part and streaming ideas from the canonical
[A2A specification](https://a2a-protocol.org/latest/specification/), but Trinity
**does not accept standard A2A JSON-RPC** envelopes. Stock A2A clients need an
adapter that translates their requests and responses to the routes and bodies
documented here.

!!! info "Base URL"
    The hosted deployment is **`https://trinityscience.org`**. A self-hosted
    or local server is **`http://localhost:8765`**. Substitute your host in the
    examples below.

## 1. Get a token

The easiest way is in the web app:

1. Open **Settings → API Access**.
2. Choose an expiry. The UI default is **168 hours (7 days)**; the maximum is
   **720 hours (30 days)**.
3. Click **Generate token** and **copy it now**. It is not stored and won't be
   shown again.
4. The pane also shows your **Base URL** and a ready-made **Try it (curl)**
   snippet.

<figure markdown="1">
![API Access settings on an isolated local test server](../assets/screenshots/v2/settings_api_access.png)
<figcaption>This isolated test server capture uses <code>http://localhost:8700</code>. Use your deployment's Base URL instead—<code>https://trinityscience.org</code> for the hosted service, rather than the test server's port.</figcaption>
</figure>

An **API Access** token runs work **as you** ("talk to *my* Trinity"), with your
credentials and cost caps.

??? note "Mint a token from the command line instead"
    If you already have a Trinity USER session JWT, you can mint an API Access
    token with curl:

    ```bash
    curl -sX POST "https://trinityscience.org/api/agents/trinity/token" \
      -H "Authorization: Bearer $TRINITY_SESSION_JWT" \
      -H "Content-Type: application/json" \
      -d '{"ttl_hours": 168}'
    ```

    If `ttl_hours` is omitted, the API default is **24 hours**. Supplied values
    are clamped to **1–720 hours**. The response includes `access_token` (use it
    as the bearer token), `expires_in` (the lifetime in **seconds**), and a full
    `jti` identifying that token.

### Password-account session JWT

A Trinity USER session JWT is different from an API Access token. For a local
account with a username and password, obtain a session JWT through the password
login endpoint:

```bash
if TRINITY_SESSION_JWT="$(python3 -c '
import getpass
import json
import sys
from urllib.request import Request, urlopen

sys.stderr.write("Username: ")
sys.stderr.flush()
username = sys.stdin.readline().strip()
if not username:
    raise SystemExit("Username is required")
payload = json.dumps({
    "username": username,
    "password": getpass.getpass("Password: "),
}).encode()
request = Request(
    "https://trinityscience.org/auth/login",
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urlopen(request, timeout=60) as response:
    print(json.load(response)["token"])
')"; then
  export TRINITY_SESSION_JWT
else
  unset TRINITY_SESSION_JWT
  printf 'Login failed; no session JWT was set.\n' >&2
fi
```

This prompts for the password instead of exposing it in shell history or the
command's argument list. Command substitution captures the JSON response's
**`"token"`** field directly into `TRINITY_SESSION_JWT`. The Python `-c` form keeps
standard input attached to your terminal, the username prompt goes to stderr, and
only the JWT goes to captured stdout—not your terminal or shell history. A failed
login unsets the variable instead of exporting an empty token. This is only the password-account
login flow; it is not an API Access token.
There is currently no supported SSO-to-CLI token-copy procedure; do not extract a
session JWT from browser storage, URLs, or developer tools.

!!! danger "If an API Access token leaks"
    Contact a Trinity administrator **immediately**. An administrator can revoke
    that individual token with the **admin-only** endpoint below, authenticated
    with an **admin USER session JWT**:

    ```bash
    curl -sX POST "https://trinityscience.org/api/agents/trinity/token/revoke" \
      -H "Authorization: Bearer $TRINITY_ADMIN_SESSION_JWT" \
      -H "Content-Type: application/json" \
      -d '{"jti":"full-jti-from-the-original-mint-response"}'
    ```

    The request needs the full `jti` from the original token-mint response; retain
    that value with your API-token management records. The abbreviated token ID
    shown in the web UI is **not enough**, and the UI currently has no self-service
    full-ID copy or revocation control. If you cannot supply the full `jti`, open a
    [minimal, non-sensitive contact-request issue](https://github.com/zhenghh04/trinity_hub/issues/new)
    that asks an administrator to locate and revoke the token. Include the agent ID
    and approximate issuance time, but never put the leaked token itself in chat,
    an issue, or another public channel. This limitation applies particularly to
    web-minted tokens and needs a product improvement.

Treat every token and session JWT like a password. Read it into an environment
variable without echoing it or placing it in shell history. Run the following in
**Bash**, not directly in zsh (`read -p` has different behavior there):

```bash
read -s -p "API Access token: " TRINITY_TOKEN; printf '\n'; export TRINITY_TOKEN
```

## 2. Ask a question (blocking)

The default path blocks until the whole turn finishes, then returns **one JSON
envelope** with the final answer. Simplest to script, but for a long turn (an HPC
job, a build) the caller waits with no feedback.

```bash
curl -sX POST "https://trinityscience.org/api/agents/trinity/query" \
  -H "Authorization: Bearer $TRINITY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"parts":[{"kind":"text","text":"Which systems is LAMMPS built for in the catalog?"}]}'
```

Response:

```json
{
  "kind": "message",
  "status": "completed",
  "parts": [{"kind": "text", "text": "LAMMPS is supported on polaris, aurora, ..."}]
}
```

This returns only the final text — no intermediate tool calls.

## 3. Stream the response (recommended for interactive use)

Opt into **`message/stream`** to watch Trinity work in real time: token-by-token
text *and* a card for each tool call, over the same token and endpoint. No more
silent multi-minute wait.

Opt in **any** of three ways — `?stream=1` on the URL, an `Accept: text/event-stream`
header, or `"stream": true` in the body — and read with `curl -N` (unbuffered):

```bash
curl -N -X POST "https://trinityscience.org/api/agents/trinity/query?stream=1" \
  -H "Authorization: Bearer $TRINITY_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{"parts":[{"kind":"text","text":"Which systems is LAMMPS built for in the catalog?"}]}'
```

You get a [Server-Sent Events](https://developer.mozilla.org/docs/Web/API/Server-sent_events)
stream — one `data:` line per frame — ending in `[DONE]`:

```
data: {"type":"session_id","id":"api-a1b2","task_id":"tk-9f3","project_id":"api"}
data: {"type":"thinking_start"}
data: {"type":"thinking_delta","text":"check the catalog first..."}
data: {"type":"tool_complete","name":"mcp__catalog__search_software","input":{"name":"lammps"},"result":"...","is_error":false}
data: {"type":"text_delta","text":"LAMMPS is supported on "}
data: {"type":"text_delta","text":"polaris, aurora, perlmutter, frontier, and crux."}
data: {"type":"done","cost_usd":0.0123,"duration_ms":18420,"turns":1,"input_tokens":1200,"output_tokens":180,"cache_create_tokens":0,"cache_read_tokens":0,"context_tokens":1380,"model":"example-model","is_error":false,"subtype":"success","result_text":""}
data: [DONE]
```

The values in this `done` frame are illustrative. Its fields include `"cost_usd"`,
`"duration_ms"`, `"turns"`, `"input_tokens"`, `"output_tokens"`,
`"cache_create_tokens"`, `"cache_read_tokens"`, `"context_tokens"`, `"model"`,
`"is_error"`, `"subtype"`, and `"result_text"`. Assemble a successful answer from
`text_delta` frames; successful local turns normally leave `result_text` empty,
while error/detail paths may populate it. Startup errors may omit fields or return
zero-valued usage fields rather than a complete usage summary.

| Frame `type` | Meaning |
|---|---|
| `session_id` | Sent first; carries the `task_id` and session `id`. |
| `thinking_start` / `thinking_delta` | Extended-reasoning tokens (if shown). |
| `tool_complete` | One card per tool call — `name`, `input`, `result`, `is_error`. |
| `text_delta` | A chunk of the answer, streamed as it's generated. |
| `done` | The turn finished, with the usage, model, status, and result fields illustrated above. |
| `[DONE]` | Stream terminator. |

You'll also see `: keepalive` comment lines roughly every 15 s so a long tool call
isn't dropped by an intermediary.

### Reconnect without starting another turn

**Never resend the query to reconnect**: another `POST` to the query endpoint
**starts a new turn** and may repeat the work. For a **local turn in a persisted
conversation**, replay the existing task log using
the same Trinity USER session JWT that owns the conversation:

```bash
curl -N -X GET "https://trinityscience.org/api/chat/replay/tk-9f3?cursor=0" \
  -H "Authorization: Bearer $TRINITY_SESSION_JWT" \
  -H "Accept: text/event-stream"
```

Replace `tk-9f3` with the `task_id` value from the stream's first `session_id`
frame. Use `cursor=0` to replay from the beginning, or set `cursor=N` to the count
of **underlying task-log events** you already consumed—not the count of SSE data
frames or keepalive comments. The general route shape is
`GET /api/chat/replay/<task_id>?cursor=N`.

This recipe is only for users who already have a qualifying USER session JWT; as
noted above, there is no supported SSO-to-CLI token-copy flow. This replay route
does **not** support API Access-only authentication, stateless one-shot queries,
or remote wrapper turns. Those callers must retain their original stream rather
than attempt this USER-session replay.

## 4. Multi-turn conversations

Pass a **`conversation_id`** to thread follow-up turns — Trinity keeps the history
and replays it into each turn. Reuse the same id to continue; omit it for a fresh,
stateless one-shot each call.

```bash
curl -sX POST "https://trinityscience.org/api/agents/trinity/query" \
  -H "Authorization: Bearer $TRINITY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"conversation_id":"my-lammps-thread",
       "parts":[{"kind":"text","text":"And which of those use GPUs?"}]}'
```

- **No `conversation_id`** → fresh context, nothing persisted.
- **With `conversation_id`** → the turn is threaded and saved under your identity.

## Request envelope reference

The body is Trinity's A2A-inspired query object, not a standard A2A JSON-RPC
request. Only `parts` is required.

| Field | Type | Notes |
|---|---|---|
| `parts` | list | `[{"kind":"text","text":"..."}]` — your message. Required. |
| `conversation_id` | string | Thread id for multi-turn (see above). |
| `stream` | bool | `true` to stream (equivalent to `?stream=1`). |
| `intent` | object | Optional structured intent (goal, stopping criteria) merged into the prompt. |
| `budget` | object | Optional cost/time budget hint merged into the prompt. |
| `message_id` | string | Echoed back as `in_reply_to` for correlation. |

## Troubleshooting

!!! warning "`502 Bad Gateway` or an empty stream from `localhost`"
    If `curl` returns 502 (even for `/api/health`) or the stream produces nothing,
    your machine likely has a **system-wide HTTP proxy** (common on lab-managed
    Macs / VPN setups) and `curl` is routing `localhost` through it. Bypass it:

    ```bash
    curl -N --noproxy '*' -X POST "http://localhost:8765/api/agents/trinity/query?stream=1" ...
    ```

    This only affects same-host calls behind a proxy; remote HTTPS calls don't need it.

- **`401 / not authenticated`** — the token is missing, expired, or from a different
  server. Generate a fresh one (step 1). Agent tokens carry `agent:query`; a token without
  it is rejected.
- **First call is slow (~10 s pause after `session_id`)** — Trinity's MCP tool servers
  are warming up on the first request; subsequent calls start faster.
- **`404 Agent not found`** — check the agent id in the path (`trinity` is the
  general-purpose front-door agent).

## Command-line client (preview)

A `trinity` command-line client is under development. It requires an authorized
checkout of the **private Trinity implementation repository**; there is
**no public package** on PyPI or another package index. Most users should use the
web app or the HTTP API above.

!!! note
    **API Access** tokens are scoped to the query endpoint and do **not** work
    for CLI sign-in.
