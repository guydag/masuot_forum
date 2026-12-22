"""One-off: the report "טיול טיול שכבות" is now called "טיול אביב" (same data, new name)."""
import json, os
import firebase_admin
from firebase_admin import credentials, firestore
firebase_admin.initialize_app(credentials.Certificate(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])))
db = firestore.client()
old, new = db.collection("factories").document("טיול טיול שכבות"), db.collection("factories").document("טיול אביב")
o = old.get()
if not o.exists:
    print("NO_OLD")
elif new.get().exists:
    print("NEW_EXISTS – left both as they are")
else:
    x = o.to_dict()
    print("OLD name/fileName:", x.get("name"), "|", x.get("fileName"))
    x["name"] = "טיול אביב"
    if isinstance(x.get("fileName"), str):
        x["fileName"] = x["fileName"].replace("טיול טיול שכבות", "טיול אביב")
    new.set(x)
    old.delete()
    print("MOVED to טיול אביב:", x.get("name"), "|", x.get("fileName"))
