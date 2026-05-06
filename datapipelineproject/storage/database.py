import sqlite3

DB_PATH = "db/datapipeline.db"

def save_to_database(df, table_name="cleaned_annotations"):
    conn = sqlite3.connect(DB_PATH)

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print(f"✅ Data saved to database table: {table_name}")