#!/usr/bin/env python3
"""Check live public registry links without coupling validation to the network.

Checks public maintainer GitHub profiles and public skill ``source.repo`` /
``source.url`` targets. Private sources and malformed or placeholder URLs are
reported as skips. HTTP 404/410 responses are classified as ``DEAD``; other
HTTP, content-type, and network failures are ``ERROR``. Both make the command
exit nonzero. Successful requests are ``OK``.

Requests use GET with a timeout and read at most MAX_BYTES. Initial and redirect
destinations must use HTTPS, resolve only to global addresses, and connect directly
to a validated address while retaining original-host TLS verification. Retries are
limited to timeouts, HTTP 429, and HTTP 5xx, with Retry-After honored (capped)
when provided. PtychoHub's served skill must also report a text/markdown media type.
"""
from __future__ import annotations

import argparse
import http.client
import ipaddress
import socket
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import (
    HTTPRedirectHandler,
    HTTPSHandler,
    ProxyHandler,
    Request,
    build_opener,
)

try:
    import yaml
except ImportError:
    sys.exit("Missing deps. Run:  pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 64 * 1024
DEFAULT_TIMEOUT = 10.0
DEFAULT_RETRIES = 2
MAX_RETRIES = 5
MAX_RETRY_DELAY = 30.0
MARKDOWN_SKILL_IDS = {"ptychohub-knowledge"}


@dataclass(frozen=True)
class Target:
    label: str
    url: str
    require_markdown: bool = False


@dataclass(frozen=True)
class Result:
    status: str
    detail: str


def _valid_https_url(value: object) -> bool:
    """Return whether value is a concrete public HTTPS URL, not a template."""
    if not isinstance(value, str) or not value or value.strip() != value:
        return False
    if any(char.isspace() for char in value) or any(char in value for char in "<>{}"):
        return False
    try:
        parsed = urlsplit(value)
        hostname = parsed.hostname
    except ValueError:
        return False
    return (
        parsed.scheme.lower() == "https"
        and bool(hostname)
        and parsed.username is None
        and parsed.password is None
    )


class DNSResolutionError(URLError):
    """A resolver failure, distinct from an unsafe-destination policy denial."""


def _validate_public_destination(url: str) -> tuple[str, ...]:
    """Require public HTTPS and return the exact addresses validated for this hop."""
    if not _valid_https_url(url):
        raise ValueError("destination must be a credential-free HTTPS URL")
    parsed = urlsplit(url)
    hostname = parsed.hostname
    assert hostname is not None  # Established by _valid_https_url.
    port = parsed.port or 443
    try:
        resolved = socket.getaddrinfo(hostname, port, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise DNSResolutionError(f"DNS resolution failed for {hostname}: {exc}") from exc
    addresses = tuple(dict.fromkeys(record[4][0].split("%", 1)[0] for record in resolved))
    if not addresses:
        raise ValueError(f"DNS resolution returned no addresses for {hostname}")
    for address in addresses:
        if not ipaddress.ip_address(address).is_global:
            raise ValueError(f"non-public destination address for {hostname}")
    return addresses


class _PinnedHTTPSConnection(http.client.HTTPSConnection):
    """Connect to a validated IP while retaining original-host TLS verification."""

    def __init__(self, host: str, connect_addresses: tuple[str, ...], **kwargs) -> None:
        super().__init__(host, **kwargs)
        create_connection = self._create_connection

        def pinned_connection(address, timeout, source_address):
            # Python 3.12 stdlib integration, exercised by socket/TLS regression
            # tests in CI. Try only the already-validated addresses, in order.
            last_error = None
            per_address_timeout = timeout / len(connect_addresses)
            for connect_address in connect_addresses:
                try:
                    return create_connection(
                        (connect_address, address[1]), per_address_timeout, source_address
                    )
                except OSError as exc:
                    last_error = exc
            assert last_error is not None  # Validation always returns an address.
            raise last_error

        self._create_connection = pinned_connection


class _PinnedHTTPSHandler(HTTPSHandler):
    """Use the addresses validated for this request, never a second DNS answer."""

    def https_open(self, req):
        # Python 3.12 Request objects carry this internal per-hop address tuple;
        # redirect tests exercise propagation to each subsequent request.
        addresses = getattr(req, "_public_addresses", ())
        if not addresses:
            raise ValueError("request has no validated destination addresses")

        def connection(host, **kwargs):
            return _PinnedHTTPSConnection(host, addresses, **kwargs)

        return self.do_open(connection, req, context=self._context)


class _PublicHTTPSRedirectHandler(HTTPRedirectHandler):
    """Apply the destination policy again to every redirect target."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        addresses = _validate_public_destination(newurl)
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None:
            redirected._public_addresses = addresses
        return redirected


def _open_public(request: Request, *, timeout: float):
    """Open a pinned direct request with the same policy on every redirect hop."""
    return build_opener(
        ProxyHandler({}), _PinnedHTTPSHandler, _PublicHTTPSRedirectHandler
    ).open(request, timeout=timeout)


def entry_targets(kind: str, entry: dict, label: str) -> tuple[list[Target], list[tuple[str, str]]]:
    """Collect network targets and explicit skips from one registry entry."""
    targets: list[Target] = []
    skipped: list[tuple[str, str]] = []

    for index, maintainer in enumerate(entry.get("maintainers") or []):
        if not isinstance(maintainer, dict):
            continue
        github = maintainer.get("github")
        if not github:
            continue
        target_label = f"{label} maintainers[{index}].github"
        url = f"https://github.com/{github}"
        if _valid_https_url(url):
            targets.append(Target(target_label, url))
        else:
            skipped.append((target_label, "malformed or template GitHub handle"))

    if kind != "skills":
        return targets, skipped

    source = entry.get("source") or {}
    if not isinstance(source, dict):
        return targets, skipped
    source_label = f"{label} source"
    if source.get("visibility") == "private":
        skipped.append((source_label, "private source"))
        return targets, skipped

    for field in ("repo", "url"):
        value = source.get(field)
        if not value:
            continue
        target_label = f"{source_label}.{field}"
        if not _valid_https_url(value):
            skipped.append((target_label, "malformed or template URL"))
            continue
        require_markdown = field == "url" and entry.get("id") in MARKDOWN_SKILL_IDS
        targets.append(Target(target_label, value, require_markdown))

    return targets, skipped


def collect_targets(root: Path = ROOT) -> tuple[list[Target], list[tuple[str, str]]]:
    """Load registry YAML without performing validation or network requests."""
    targets: list[Target] = []
    skipped: list[tuple[str, str]] = []
    for kind in ("agents", "skills"):
        for path in sorted((root / "registry" / kind).glob("*.yaml")):
            if path.name.startswith("_"):
                continue
            label = str(path.relative_to(root))
            try:
                entry = yaml.safe_load(path.read_text()) or {}
            except (OSError, yaml.YAMLError) as exc:
                skipped.append((label, f"unreadable YAML: {exc}"))
                continue
            if not isinstance(entry, dict):
                skipped.append((label, "not a YAML mapping"))
                continue
            entry_additions, entry_skips = entry_targets(kind, entry, label)
            targets.extend(entry_additions)
            skipped.extend(entry_skips)
    return targets, skipped


def _retry_delay(retry_after: str | None, attempt: int) -> float:
    """Compute a bounded delay; attempt zero is the first retry."""
    delay = float(min(2**attempt, MAX_RETRY_DELAY))
    if retry_after:
        try:
            delay = max(0.0, float(retry_after))
        except ValueError:
            try:
                parsed = parsedate_to_datetime(retry_after)
                if parsed.tzinfo is None:
                    parsed = parsed.replace(tzinfo=timezone.utc)
                delay = max(0.0, (parsed - datetime.now(timezone.utc)).total_seconds())
            except (TypeError, ValueError, OverflowError):
                pass
    return min(delay, MAX_RETRY_DELAY)


def check_url(
    target: Target,
    *,
    timeout: float = DEFAULT_TIMEOUT,
    retries: int = DEFAULT_RETRIES,
    sleep: Callable[[float], None] = time.sleep,
) -> Result:
    """GET one target, retrying only transient statuses and timeouts."""
    headers = {"User-Agent": "trinity-hub-registry-link-checker/1"}
    if target.require_markdown:
        headers["Accept"] = "text/markdown, text/plain;q=0.9, */*;q=0.1"

    for attempt in range(retries + 1):
        request = Request(target.url, headers=headers, method="GET")
        try:
            request._public_addresses = _validate_public_destination(target.url)
            with _open_public(request, timeout=timeout) as response:
                response.read(MAX_BYTES)
                status = response.getcode()
                content_type = response.headers.get("Content-Type", "")
                media_type = content_type.split(";", 1)[0].strip().lower()
                if target.require_markdown and media_type != "text/markdown":
                    shown_type = media_type or "missing Content-Type"
                    return Result(
                        "error",
                        f"HTTP {status}; expected text/markdown, got {shown_type}",
                    )
                suffix = f"; {media_type}" if target.require_markdown else ""
                return Result("ok", f"HTTP {status}{suffix}")
        except HTTPError as exc:
            status = exc.code
            retryable = status == 429 or 500 <= status <= 599
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            exc.close()
            if retryable and attempt < retries:
                sleep(_retry_delay(retry_after, attempt))
                continue
            if status in (404, 410):
                return Result("dead", f"HTTP {status}")
            attempts = f" after {attempt + 1} attempts" if retryable else ""
            return Result("error", f"HTTP {status}{attempts}")
        except (TimeoutError, socket.timeout) as exc:
            if attempt < retries:
                sleep(_retry_delay(None, attempt))
                continue
            return Result("error", f"timeout after {attempt + 1} attempts: {exc}")
        except URLError as exc:
            if isinstance(exc, DNSResolutionError):
                if attempt < retries:
                    sleep(_retry_delay(None, attempt))
                    continue
                return Result("error", f"{exc} after {attempt + 1} attempts")
            if isinstance(exc.reason, (TimeoutError, socket.timeout)):
                if attempt < retries:
                    sleep(_retry_delay(None, attempt))
                    continue
                return Result("error", f"timeout after {attempt + 1} attempts: {exc.reason}")
            return Result("error", f"{type(exc.reason).__name__}: {exc.reason}")
        except ValueError as exc:
            return Result("error", f"unsafe destination: {exc}")
        except (OSError, http.client.HTTPException) as exc:
            return Result("error", f"{type(exc).__name__}: {exc}")

    return Result("error", "retry loop exhausted")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument(
        "--retries",
        type=int,
        choices=range(MAX_RETRIES + 1),
        default=DEFAULT_RETRIES,
        help="retries per target after the initial GET (default: %(default)s)",
    )
    args = parser.parse_args(argv)
    if not 0 < args.timeout <= 60:
        parser.error("--timeout must be greater than 0 and at most 60 seconds")

    targets, skipped = collect_targets()
    for label, reason in skipped:
        print(f"SKIP  {label}: {reason}")

    counts = {"ok": 0, "dead": 0, "error": 0}
    for target in targets:
        result = check_url(target, timeout=args.timeout, retries=args.retries)
        counts[result.status] += 1
        print(f"{result.status.upper():5} {target.label}: {target.url} — {result.detail}")

    print(
        f"Summary: {counts['ok']} OK, {counts['dead']} DEAD, "
        f"{counts['error']} ERROR, {len(skipped)} SKIP"
    )
    return 1 if counts["dead"] or counts["error"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
