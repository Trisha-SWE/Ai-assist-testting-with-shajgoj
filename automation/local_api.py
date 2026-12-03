"""Verify one documented VAmPI home response on the fixed loopback origin."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

ORIGIN = "http://127.0.0.1:5000"


class RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def valid_payload(payload):
    return (
        isinstance(payload, dict)
        and payload.get("message") == "VAmPI the Vulnerable API"
        and isinstance(payload.get("help"), str)
        and bool(payload["help"].strip())
        and type(payload.get("vulnerable")) in (int, bool)
        and payload["vulnerable"] in (0, 1)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="New directory for this run")
    args = parser.parse_args()
    args.archive.mkdir(parents=True, exist_ok=False)
    url = ORIGIN + "/"
    request = Request(url, headers={"Accept": "application/json"}, method="GET")
    record = {
        "method": request.method, "url": url, "expected_status": 200,
        "request_headers": dict(request.header_items()),
        "command": subprocess.list2cmdline([sys.executable, *sys.argv]),
        "start": datetime.now().astimezone().isoformat(),
    }
    started = perf_counter()
    try:
        with build_opener(ProxyHandler({}), RejectRedirect()).open(request, timeout=3) as response:
            allowed = {"content-type", "content-length", "server", "date"}
            record.update(status=response.status, content_type=response.headers.get_content_type())
            record["response_headers"] = {k: v for k, v in response.headers.items() if k.lower() in allowed}
            record["response_body"] = response.read(8192).decode("utf-8", errors="replace")
            payload = json.loads(record["response_body"])
            assertions = {
                "http_200": response.status == 200,
                "application_json": record["content_type"] == "application/json",
                "valid_json": True,
                "vampi_identity_and_fields": valid_payload(payload),
            }
            record.update(assertions=assertions, outcome="passed" if all(assertions.values()) else "failed")
    except HTTPError as error:
        record.update(outcome="failed", status=error.code, reason=str(error))
        error.close()
    except (URLError, OSError) as error:
        record.update(outcome="blocked", reason=str(error))
    except ValueError:
        record.update(outcome="failed", assertions={"valid_json": False}, reason="Response is not valid JSON")
    record["end"] = datetime.now().astimezone().isoformat()
    record["elapsed_ms"] = round((perf_counter() - started) * 1000, 3)
    record["exit_code"] = int(record["outcome"] != "passed")
    (args.archive / "result.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(f'{record["outcome"]}: {request.method} {url}, HTTP {record.get("status", "unavailable")}')
    return record["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
