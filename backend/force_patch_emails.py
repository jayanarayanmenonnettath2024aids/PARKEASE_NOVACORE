import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
db_url = os.environ.get("DATABASE_URL")

def patch_missing_emails():
    print(f"Connecting to: {db_url}")
    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()
        
        # Check how many users have no email
        cur.execute("SELECT id, name, phone FROM \"user\" WHERE email IS NULL OR email = '';")
        users = cur.fetchall()
        print(f"Found {len(users)} users without an email address.")
        
        for u in users:
            print(f"Patching User ID {u[0]} ({u[1]})")
        
        # Update them
        cur.execute("UPDATE \"user\" SET email = 'ejayanth2006@gmail.com' WHERE email IS NULL OR email = '';")
        conn.commit()
        
        print("\nVerification:")
        cur.execute("SELECT id, name, email FROM \"user\";")
        all_users = cur.fetchall()
        for u in all_users:
            print(u)
            
        cur.close()
        conn.close()
        print("Database patch complete.")
    except Exception as e:
        print(f"Database error: {e}")

if __name__ == "__main__":
    patch_missing_emails()
