"""Read-only: what the site's calendar holds now (event count, last sync)."""
import json, os, sys
import firebase_admin
from firebase_admin import credentials, firestore
info = json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])
firebase_admin.initialize_app(credentials.Certificate(info))
db = firestore.client()
st = db.collection("cal").document("status").get().to_dict() or {}
hl = db.collection("public").document("health").get().to_dict() or {}
print("STATUS", {k: str(v) for k, v in st.items()})
print("HEALTH", {k: str(v) for k, v in hl.items()})
