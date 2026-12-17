"""Read-only: compare the events of the last full version of the old schedule file (16.12 12:58)
with the new file the sync now uses."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import calsync as C
s = C.drive_session(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"]))
OLD, REV = "1d-pKtSX33Yp7kf3tzFxN5zddt3oRVbrJ", "0B69nHonU8NTMYVRxTC9uaEhWd2dleksySGpWK3lWRkZHVGRvPQ"
r = s.get("https://www.googleapis.com/drive/v3/files/%s/revisions/%s" % (OLD, REV), params={"alt": "media"})
r.raise_for_status()
def events(raw):
    b = C.Book(raw)
    sh, lg = C.load(b)
    return [x["name"] for x in b.sheets], C.all_events(sh, lg)
on, oev = events(r.content)
nn, nev = events(C.drive_download(s))
print("OLD sheets", on, "events", len(oev))
print("NEW sheets", nn, "events", len(nev))
k = lambda e: (e["date"], e["end"], e["title"], e.get("time", ""), e.get("timeEnd", ""), e.get("cat", ""))
a, b = set(map(k, oev)), set(map(k, nev))
print("ONLY_OLD", len(a - b))
for x in sorted(a - b): print("  -", x)
print("ONLY_NEW", len(b - a))
for x in sorted(b - a): print("  +", x)
