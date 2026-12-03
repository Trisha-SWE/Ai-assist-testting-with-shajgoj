"""Verify one documented VAmPI home response on the fixed loopback origin."""
from datetime import datetime
import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, build_opener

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
    url = ORIGIN + "/"
    record = {"method": "GET", "url": url, "start": datetime.now().astimezone().isoformat()}
    try:
        with build_opener(ProxyHandler({}), RejectRedirect()).open(url, timeout=3) as response:
            status = response.status
            content_type = response.headers.get_content_type()
            record.update(status=status, content_type=content_type)
            payload = json.loads(response.read(8192))
            passed = status == 200 and content_type == "application/json" and valid_payload(payload)
            record["outcome"] = "passed" if passed else "failed"
            if passed:
                record["response"] = payload
    except (URLError, OSError) as error:
        record.update(outcome="blocked", reason=str(error))
    except ValueError:
        record.update(outcome="failed", reason="Response is not valid JSON")
    record["end"] = datetime.now().astimezone().isoformat()
    output = Path("results/LOCAL-API")
    output.mkdir(parents=True, exist_ok=True)
    with (output / "result.json").open("x", encoding="utf-8") as archive:
        json.dump(record, archive, indent=2)
    return int(record["outcome"] != "passed")


if __name__ == "__main__":
    raise SystemExit(main())
