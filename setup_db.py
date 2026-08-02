import MySQLdb
import os

def setup_database():
    try:
        # Connect to MySQL (no database specified)
        db = MySQLdb.connect(host="localhost", user="root", passwd="")
        cursor = db.cursor()

        # Create database
        print("Creating database mlm3...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS mlm3")
        db.select_db("mlm3")

        # Read SQL file
        sql_file_path = "mlm (1).sql"
        print(f"Reading {sql_file_path}...")
        with open(sql_file_path, "r", encoding="utf-8") as f:
            sql_content = f.read()

        # Split SQL into individual statements
        # This is a naive split but often works for simple SQL dumps
        statements = sql_content.split(";")
        
        print("Importing SQL statements...")
        for statement in statements:
            if statement.strip():
                try:
                    cursor.execute(statement)
                except Exception as e:
                    # Some statements might fail if they are partial or complex,
                    # but we'll try to process as many as possible.
                    print(f"Warning: Failed to execute statement: {e}")
        
        db.commit()
        print("Database setup completed successfully.")
        db.close()
    except Exception as e:
        print(f"Error during database setup: {e}")

if __name__ == "__main__":
    setup_database()
