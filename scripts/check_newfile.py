"""Read-only: can the sync read the new schedule file, and how does it differ from the current one?"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import calsync as C
info = json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])
s = C.drive_session(info)
def read(fid):
    C.FILE_ID = fid
    m = C.drive_meta(s)
    b = C.Book(C.drive_download(s))
    sh, lg = C.load(b)
    ev = C.all_events(sh, lg)
    return m, [x["name"] for x in b.sheets], sh, ev, lg
for label, fid in (("OLD", "1d-pKtSX33Yp7kf3tzFxN5zddt3oRVbrJ"), ("NEW", "1Wgfo-Qd_-HZx4NY1wYm0Ssgr9SPCQsW2")):
    try:
        m, names, sh, ev, lg = read(fid)
        print(label, m.get("name"), m.get("modifiedTime"), "sheets:", names)
        print("  month sheets:", [(x.name, x.year, x.month, len(x.weeks)) for x in sh if x.month])
        print("  events:", len(ev), "legend:", len(lg))
        globals()[label] = ev
    except Exception as e:
        import traceback; traceback.print_exc(); print(label, "FAILED", e)
if "OLD" in globals() and "NEW" in globals():
    k = lambda e: (e["date"], e["end"], e["title"], e.get("time", ""), e.get("cat", ""))
    a, b = set(map(k, OLD)), set(map(k, NEW))
    print("only in OLD:", len(a - b)); [print("   -", x) for x in sorted(a - b)[:40]]
    print("only in NEW:", len(b - a)); [print("   +", x) for x in sorted(b - a)[:40]]
