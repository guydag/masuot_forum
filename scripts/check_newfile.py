"""One-off: a מרכז צעיר's equipment needs no approval, so approve the requests of מרכזים צעירים still waiting."""
import json, os, time
import firebase_admin
from firebase_admin import credentials, firestore
firebase_admin.initialize_app(credentials.Certificate(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])))
db = firestore.client()
n = 0
for d in db.collection("gear").where("status", "==", "pending").stream():
    g = d.to_dict() or {}
    if g.get("role") == "מרכז צעיר":
        d.reference.set({"status": "approved", "approvers": [], "notifyTo": [], "push": "", "ownerSeen": True,
                         "review": {"by": g.get("uid", ""), "byName": g.get("byName", ""), "note": "אישור אוטומטי – מרכז צעיר", "at": int(time.time() * 1000), "auto": True},
                         "updatedAt": firestore.SERVER_TIMESTAMP}, merge=True)
        n += 1
        print("APPROVED", d.id, g.get("date"))
print("DONE", n)
