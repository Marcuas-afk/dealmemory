"""Isolated Hindsight wrapper: retain() and recall(). SDK first, REST fallback."""
import os
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY", "")
BASE_URL = os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.vectorize.io").rstrip("/")
BANK_ID = os.getenv("HINDSIGHT_BANK_ID", "dealmemory-demo")
_HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

_client = None


def _sdk():
    """Lazily build the Hindsight SDK client; return None if unavailable."""
    global _client
    if _client is None:
        try:
            from hindsight_client import Hindsight
            _client = Hindsight(base_url=BASE_URL, api_key=API_KEY)
        except Exception:
            _client = False
    return _client or None


def configured() -> bool:
    return bool(API_KEY)


def check_connection() -> tuple[bool, str]:
    """Cheap reachability check for the sidebar status light."""
    if not API_KEY:
        return False, "HINDSIGHT_API_KEY missing"
    try:
        r = requests.get(f"{BASE_URL}/health", timeout=5)
        return (r.status_code < 500), f"Reachable ({BASE_URL})"
    except Exception as e:
        return False, f"Unreachable: {e}"


def retain(content: str, context: str = "") -> tuple[bool, str]:
    """Store one memory in the bank. Returns (ok, message)."""
    ts = datetime.now(timezone.utc).isoformat()
    try:
        sdk = _sdk()
        if sdk:
            sdk.retain(bank_id=BANK_ID, content=content, context=context)
            return True, "retained via SDK"
    except Exception as sdk_err:
        sdk_msg = str(sdk_err)
    else:
        sdk_msg = "sdk unavailable"
    try:  # REST fallback
        r = requests.post(
            f"{BASE_URL}/v1/default/banks/{BANK_ID}/memories",
            headers=_HEADERS,
            json={"items": [{"content": content, "context": context, "timestamp": ts}]},
            timeout=60,
        )
        r.raise_for_status()
        return True, "retained via REST"
    except Exception as e:
        return False, f"SDK: {sdk_msg} | REST: {e}"


def recall(query: str, max_tokens: int = 2048) -> tuple[list[dict], str]:
    """Recall relevant memories. Returns (snippets, error). Snippet = {'text','type'}."""
    results, err = None, ""
    try:
        sdk = _sdk()
        if sdk:
            resp = sdk.recall(bank_id=BANK_ID, query=query, budget="mid", max_tokens=max_tokens)
            results = getattr(resp, "results", resp)
    except Exception as e:
        err = f"SDK: {e}"
    if results is None:
        try:
            r = requests.post(
                f"{BASE_URL}/v1/default/banks/{BANK_ID}/memories/recall",
                headers=_HEADERS,
                json={"query": query, "budget": "mid", "max_tokens": max_tokens},
                timeout=60,
            )
            r.raise_for_status()
            results = r.json().get("results", [])
            err = ""
        except Exception as e:
            return [], f"{err} | REST: {e}".strip(" |")
    out = []
    for item in results or []:
        get = (lambda k: item.get(k)) if isinstance(item, dict) else (lambda k: getattr(item, k, None))
        text = get("text")
        if text:
            out.append({"text": text, "type": get("type") or "memory"})
    return out, err
