from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/drive']
credentials = service_account.Credentials.from_service_account_file(
    'functions/credentials.json', scopes=SCOPES)

service = build('drive', 'v3', credentials=credentials)

# Get storage quota
about = service.about().get(fields="storageQuota, user").execute()

print("=== SERVICE ACCOUNT INFO ===")
print(f"Email: {about.get('user', {}).get('emailAddress', 'N/A')}")

quota = about.get('storageQuota', {})
print(f"\n=== STORAGE QUOTA ===")
print(f"Limit: {int(quota.get('limit', 0))/1024/1024/1024:.2f} GB")
print(f"Used: {int(quota.get('usage', 0))/1024/1024:.2f} MB")
print(f"Used in Drive: {int(quota.get('usageInDrive', 0))/1024/1024:.2f} MB")
print(f"Used in Trash: {int(quota.get('usageInDriveTrash', 0))/1024/1024:.2f} MB")
