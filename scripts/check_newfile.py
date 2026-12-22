"""Read-only: the stored reports, their sizes, and whether any person appears twice."""
import json, os, collections
import firebase_admin
from firebase_admin import credentials, firestore
firebase_admin.initialize_app(credentials.Certificate(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])))
db = firestore.client()
for d in db.collection("factories").stream():
    x = d.to_dict() or {}
    ids = x.get("rowIds") or []
    dup = sum(n - 1 for n in collections.Counter(i for i in ids if i).values() if n > 1)
    print("REPORT", repr(d.id), "rows", len(ids), "dupIds", dup, "keys", sorted(k for k in x.keys() if k not in ("data",)))
