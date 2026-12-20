"""Read-only: the area bookings on the site now, compared with the one-time import list."""
import json, os
import firebase_admin
from firebase_admin import credentials, firestore
firebase_admin.initialize_app(credentials.Certificate(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])))
db = firestore.client()
imp = json.load(open(os.path.join(os.path.dirname(__file__), "bookings-import.json")))
cur = {d.id: d.to_dict() for d in db.collection("bookings").stream()}
print("SITE", len(cur), "IMPORT", len(imp))
for k in sorted(imp):
    c = cur.get(k)
    print("IMP", k, "missing" if not c else ("same" if c.get("text") == imp[k]["text"] else "changed: " + str(c.get("text"))))
for k in sorted(cur):
    if k not in imp:
        c = cur[k]
        print("SITEONLY", k, c.get("area"), "|", c.get("text"), "| imported" if c.get("imported") else "")
