import gspread

# Initialize gspread client
gc = gspread.service_account(filename="functions/credentials.json")

# List all spreadsheets
print("Listing all spreadsheets in service account's Drive...\n")
spreadsheets = gc.openall()

if not spreadsheets:
    print("No spreadsheets found!")
else:
    print(f"Found {len(spreadsheets)} spreadsheet(s):\n")
    for i, sheet in enumerate(spreadsheets, 1):
        print(f"{i}. {sheet.title} (ID: {sheet.id})")
    
    print("\n" + "="*50)
    print("\nDeleting all spreadsheets...")
    
    for sheet in spreadsheets:
        try:
            gc.del_spreadsheet(sheet.id)
            print(f"✓ Deleted: {sheet.title}")
        except Exception as e:
            print(f"✗ Failed to delete {sheet.title}: {e}")
    print("\nCleanup complete!")
