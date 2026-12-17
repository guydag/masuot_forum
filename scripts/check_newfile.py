"""Read-only: may the sync's account edit the new schedule file?"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import calsync as C
s = C.drive_session(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"]))
r = s.get("https://www.googleapis.com/drive/v3/files/%s" % C.FILE_ID, params={"fields": "name,modifiedTime,capabilities(canEdit,canModifyContent)", "supportsAllDrives": "true"})
print("FILE", C.FILE_ID, r.status_code, r.text.replace("\n", " "))
