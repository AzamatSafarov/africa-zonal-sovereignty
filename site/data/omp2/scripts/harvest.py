"""Polite fetcher for omp2. 1.2s/host, robots.txt, TLS fallback, sha256 + raw save."""
from __future__ import annotations
import hashlib, re, threading, time, urllib.robotparser as rp
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/126.0 Safari/537.36 omp2-research/1.0")
_l, _r = threading.Lock(), {}

def log(msg: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    print(f"[{ts}] {msg}", flush=True)
    with (ROOT / "log.md").open("a", encoding="utf-8") as fh:
        fh.write(f"- {ts} {msg}\n")

def _polite(host: str) -> None:
    with _l: last = _r.get(host, 0.0)
    wait = 1.2 - (time.time() - last)
    if wait > 0: time.sleep(wait)
    with _l: _r[host] = time.time()

def robots_ok(url: str) -> bool:
    p = urlparse(url); origin = f"{p.scheme}://{p.netloc}"
    with _l: r = _r.get(origin)
    if r is None or not hasattr(r, "can_fetch"):
        r = rp.RobotFileParser()
        try:
            resp = requests.get(origin + "/robots.txt", headers={"User-Agent": UA}, timeout=20)
            r.parse(resp.text.splitlines() if resp.status_code < 400 else ["User-agent: *", "Disallow:"])
        except Exception:
            r.parse(["User-agent: *", "Disallow:"])
        with _l: _r[origin] = r
    try: return r.can_fetch(UA, url)
    except Exception: return True

@dataclass
class Fetch:
    url: str; final_url: str = ""; status: int = 0; ctype: str = ""; size: int = 0
    sha256: str = ""; path: str = ""; text: str = ""; error: str = ""
    tls: str = "verified"; robots: str = "allowed"
    fetched_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds"))
    @property
    def ok(self) -> bool: return self.status == 200 and not self.error

def _slug(url: str, ext: str) -> str:
    p = urlparse(url)
    base = re.sub(r"[^a-zA-Z0-9]+", "-", (p.netloc + p.path).strip("-"))[:80]
    return f"{base.strip('-')}-{hashlib.sha1(url.encode()).hexdigest()[:8]}{ext}"

_TAG = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.S | re.I)
def html_to_text(h: str) -> str:
    import html as H
    h = _TAG.sub(" ", h); h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", H.unescape(h)).strip()

def fetch(url: str, subdir: str = "pages", timeout: int = 60) -> Fetch:
    f = Fetch(url=url)
    if not robots_ok(url):
        f.robots = "blocked"; f.error = "robots.txt disallow"; log(f"ROBOTS {url}"); return f
    _polite(urlparse(url).netloc)
    hdrs = {"User-Agent": UA, "Accept": "text/html,application/pdf,application/json,*/*;q=0.8"}
    try:
        r = requests.get(url, headers=hdrs, timeout=timeout, allow_redirects=True)
    except requests.exceptions.SSLError:
        try:
            r = requests.get(url, headers=hdrs, timeout=timeout, allow_redirects=True, verify=False)
            f.tls = "unverified"
        except Exception as e:
            f.error = f"{type(e).__name__}: {e}"; log(f"FAIL {url} :: {f.error[:80]}"); return f
    except Exception as e:
        f.error = f"{type(e).__name__}: {e}"; log(f"FAIL {url} :: {f.error[:80]}"); return f
    f.status = r.status_code; f.final_url = r.url
    _record(url, r.status_code); f.ctype = r.headers.get("Content-Type", "")
    body = r.content; f.size = len(body); f.sha256 = hashlib.sha256(body).hexdigest()
    ext = ".pdf" if body[:4] == b"%PDF" else (".json" if "json" in f.ctype.lower() else ".html")
    d = RAW / subdir; d.mkdir(parents=True, exist_ok=True)
    p = d / _slug(url, ext); p.write_bytes(body); f.path = str(p.relative_to(ROOT))
    if ext == ".pdf":
        f.text = pdf_text(p)
    elif ext == ".json": f.text = body.decode("utf-8", errors="replace")[:300000]
    else: f.text = html_to_text(body.decode(r.encoding or "utf-8", errors="replace"))
    if r.status_code != 200: log(f"HTTP {r.status_code} {url}")
    return f

MANIFEST = ROOT / "fetched_urls.json"


def _record(url: str, status: int) -> None:
    import json
    try:
        have = set(json.loads(MANIFEST.read_text(encoding="utf-8"))) if MANIFEST.exists() else set()
    except Exception:
        have = set()
    if url not in have:
        have.add(url)
        MANIFEST.write_text(json.dumps(sorted(have), ensure_ascii=False, indent=1), encoding="utf-8")


def pdf_text(path: str | Path) -> str:
    try:
        from pypdf import PdfReader
        rd = PdfReader(str(path), strict=False)
        return "\n".join((pg.extract_text() or "") for pg in rd.pages)
    except Exception:
        return ""
