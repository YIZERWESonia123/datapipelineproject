import json
import os

def ingest_data(file_path):
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        return

    # JSON handling
    if file_path.endswith(".json"):
        with open(file_path, "r") as f:
            data = json.load(f)

        print("✅ JSON data loaded")
        print(f"Records: {len(data)}")

    # CSV handling
    elif file_path.endswith(".csv"):
        import pandas as pd
        data = pd.read_csv(file_path)

        print("✅ CSV data loaded")
        print(f"Rows: {len(data)}")

    else:
        print("❌ Unsupported file type")