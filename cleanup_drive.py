from google.oauth2 import service_account
from googleapiclient.discovery import build

# Load credentials
SCOPES = ['https://www.googleapis.com/auth/drive']
credentials = service_account.Credentials.from_service_account_file(
    'functions/credentials.json', scopes=SCOPES)

# Build Drive API service
service = build('drive', 'v3', credentials=credentials)

# List ALL files including trashed
print("=== ALL FILES (including trash) ===\n")
results = service.files().list(
    q="trashed=true or trashed=false",
    pageSize=100,
    fields="files(id, name, size, trashed, mimeType)"
).execute()

files = results.get('files', [])
total_size = 0

if not files:
    print("No files found in service account's Drive!")
else:
    print(f"Found {len(files)} file(s):\n")
    for f in files:
        size = int(f.get('size', 0))
        total_size += size
        status = "[TRASHED]" if f.get('trashed') else ""
        print(f"- {f['name']} ({size/1024:.1f} KB) {status}")
        print(f"  ID: {f['id']}")
        print(f"  Type: {f['mimeType']}\n")

    print(f"\nTotal size: {total_size/1024/1024:.2f} MB")

# Empty trash
print("\n=== EMPTYING TRASH ===")
try:
    service.files().emptyTrash().execute()
    print("Trash emptied successfully!")
except Exception as e:
    print(f"Error emptying trash: {e}")

# Delete all files owned by service account
print("\n=== DELETING ALL FILES ===")
for f in files:
    try:
        service.files().delete(fileId=f['id']).execute()
        print(f"✓ Deleted: {f['name']}")
    except Exception as e:
        print(f"✗ Could not delete {f['name']}: {e}")

print("\nCleanup complete!")
