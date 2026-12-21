"""Read-only: may the sync's account manage sign-in accounts (Firebase Auth)?"""
import json, os
import firebase_admin
from firebase_admin import credentials, auth
firebase_admin.initialize_app(credentials.Certificate(json.loads(os.environ["FIREBASE_SERVICE_ACCOUNT"])))
page = auth.list_users(max_results=5)
print("AUTH_OK", len(page.users), "users listed")
