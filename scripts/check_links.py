#!/usr/bin/env python3
"""Check all http(s) links in README.md. Exit 1 if any link is dead.

Status handling:
  200-299        -> ok
  401            -> ok (exists but gated/auth required)
  403/405/429    -> ok (bot-blocked but alive)
  connection err  -> dead
  everything else -> dead
"""
import re
import sys
import urllib.request

URL_RE = re.compile(r"https?://[^\s\)\]\"'<>]+")
TIMEOUT = 20

def check(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "awesome-agent-eval-link-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        try:
            req.get_method = lambda: "GET"
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.status
        except urllib.error.HTTPError as e:
            return e.code
        except Exception:
            return None

def main():
    text = open("README.md", encoding="utf-8").read()
    urls = sorted(set(URL_RE.findall(text)))
    dead = []
    for u in urls:
        code = check(u)
        status = "ok" if code and (code < 300 or code in (401, 403, 405, 429)) else "DEAD"
        if status == "DEAD":
            dead.append(u)
        print(f"{status:4} {code or '---':>3}  {u}")
    print(f"\n{len(urls)} links checked, {len(dead)} dead")
    if dead:
        print("\nDead links:")
        for d in dead:
            print(" ", d)
        sys.exit(1)

if __name__ == "__main__":
    main()
