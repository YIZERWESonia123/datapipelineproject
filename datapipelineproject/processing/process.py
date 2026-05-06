import pandas as pd
from datapipelineproject.storage.database import save_to_database

def process_data(file_path):
    try:
        if file_path.endswith(".json"):
            df = pd.read_json(file_path)

        elif file_path.endswith(".csv"):
            df = pd.read_csv(file_path)

        else:
            print("❌ Unsupported file type")
            return

        print("✅ Data loaded for processing")

        # Check missing values
        missing = df.isnull().sum()

        print("\n🔍 Missing values per column:")
        print(missing)

        # Drop rows with missing values
        df_clean = df.dropna()

        # Remove rows where label is empty
        if "label" in df_clean.columns:
            df_clean = df_clean[df_clean["label"].notnull()]

        print(f"\n✅ Cleaned data: {len(df_clean)} rows remaining")

        # Validate quality values
        if "quality" in df_clean.columns:

            invalid_quality = df_clean[
                (df_clean["quality"] < 0) |
                (df_clean["quality"] > 1)
            ]

            if not invalid_quality.empty:
                print("⚠️ Found invalid quality values:")
                print(invalid_quality)

            else:
                print("✅ All quality values valid")

        # SAVE TO DATABASE ← PUT IT HERE
        save_to_database(df_clean)

        return df_clean

    except Exception as e:
        print(f"❌ Error processing data: {e}")